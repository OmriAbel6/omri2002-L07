"""Build nobel.xlsx from English Wikipedia.

uv run --with pandas --with lxml --with openpyxl --with requests python build_nobel.py
"""

import re
from datetime import date
from pathlib import Path
from urllib.parse import unquote

import lxml.html
import openpyxl
import pandas as pd
import requests
from openpyxl.styles import Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo

HERE = Path(__file__).resolve().parent
OUT = HERE / "nobel.xlsx"
COUNTRIES = HERE.parent / "kg-a" / "countries.xlsx"
URL_COUNTRY = "https://en.wikipedia.org/wiki/List_of_Nobel_laureates_by_country"
URL_LIST = "https://en.wikipedia.org/wiki/List_of_Nobel_laureates"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
}
FIRST_YEAR = 2000
CATEGORIES = ["Physics", "Chemistry", "Physiology or Medicine", "Literature", "Peace", "Economics"]

# Wikipedia spelling -> Info sheet spelling
ALIASES = {
    "Russia/ USSR": "Russia",
    "Russia and Soviet Union": "Russia",
    "Czechia": "Czech Republic",
    "East Timor": "Timor-Leste",
    "China, People's Republic of": "China",
    "China, Republic of": "China",  # its post-2000 entries were born in mainland China
    "Congo, Democratic Republic": "Democratic Republic of the Congo",
    "Myanmar (Burma)": "Myanmar",
}


def fetch(url):
    r = requests.get(url, headers=HEADERS, timeout=60)
    r.raise_for_status()
    doc = lxml.html.fromstring(r.content.decode("utf-8"))
    # drop footnote markers and inline CSS so they don't end up in cell text
    for el in doc.xpath('//sup[contains(@class,"reference")] | //style'):
        el.drop_tree()
    return doc


def info_names():
    ws = openpyxl.load_workbook(COUNTRIES, read_only=True)["Info"]
    rows = ws.iter_rows(values_only=True)
    col = list(next(rows)).index("Country")
    return {r[col] for r in rows if r[col]}


def text(el):
    return " ".join(el.text_content().split())


def title_of(a):
    href = a.get("href", "")
    if "/wiki/" not in href and not href.startswith("./"):
        return None
    return unquote(re.split(r"/wiki/|^\./", href)[-1]).split("#")[0].replace("_", " ")


def by_country(doc, valid):
    table = doc.xpath('//table[contains(@class,"static-row-numbers")]')[0]
    rows, skipped = [], []
    for tr in table.xpath(".//tr"):
        cells = [text(c) for c in tr.xpath("./th|./td")]
        if len(cells) < 2 or cells[0] == "Country":
            continue
        name, raw = ALIASES.get(cells[0], cells[0]), cells[1]
        if name not in valid:
            skipped.append(f"{cells[0]} ({raw})")
            continue
        # "426 (429)" = laureates (prizes). A range such as "1–6" is left blank.
        m = re.fullmatch(r"(\d+)(?:\s*\(\d+\))?(?:\s*\[[^\]]*\])*", raw)
        rows.append((name, int(m.group(1)) if m else None, raw))
    return rows, skipped


def laureate_list(doc):
    """Every (year, category, name, article title) since FIRST_YEAR."""
    table = doc.xpath('//table[contains(@class,"wikitable")]')[0]
    out = []
    for tr in table.xpath(".//tr"):
        cells = tr.xpath("./th|./td")
        year = text(cells[0])[:4] if cells else ""
        if not year.isdigit() or int(year) < FIRST_YEAR:
            continue
        assert len(cells) >= 7, f"unexpected row layout for {year}"
        for category, cell in zip(CATEGORIES, cells[1:7]):
            for a in cell.xpath(".//a[not(ancestor::sup)]"):
                if title_of(a) and len(text(a)) > 3:
                    out.append((int(year), category, text(a), title_of(a)))
    return out


def country_entries(doc):
    """Every bullet since FIRST_YEAR under a country heading."""
    out, in_section, country = [], False, None
    for el in doc.iter("h2", "h3", "li"):
        if el.tag == "h2":
            in_section = "by category" in text(el)
            country = None
        elif in_section and el.tag == "h3":
            country = text(el)
        elif in_section and country:
            line = text(el)
            cat = re.search(r"\b(Physics|Chemistry|Physiology or Medicine|Literature|Peace|Economics)\b", line)
            year = re.search(r"\b(20\d\d)\b", line)
            if cat and year:
                titles = [t for t in map(title_of, el.xpath(".//a")) if t]
                out.append((country, int(year.group(1)), cat.group(1), line, titles))
    return out


def words(name):
    return set(re.findall(r"\w+", name.lower()))


def match(entry, laureates):
    """Find the laureate a country bullet refers to: same year and category,
    then same article link, else same surname."""
    _, year, category, line, titles = entry
    pool = [l for l in laureates if l[0] == year and l[1] == category]
    for t in titles:
        for l in pool:
            if l[3] == t:
                return l
    bullet = words(line.split(",")[0])
    hits = [l for l in pool if len(words(l[2]) & bullet) >= min(2, len(words(l[2])))]
    if not hits:
        hits = [l for l in pool if words(l[2].split()[-1]) <= bullet]
    return hits[0] if len(hits) == 1 else None


def add_table(ws, name, nrows, ncols):
    ref = f"A1:{openpyxl.utils.get_column_letter(ncols)}{nrows + 1}"
    table = Table(displayName=name, ref=ref)
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(table)
    ws.freeze_panes = "A2"


def main():
    valid = info_names()
    country_doc, list_doc = fetch(URL_COUNTRY), fetch(URL_LIST)

    counts, skipped_counts = by_country(country_doc, valid)
    laureates = laureate_list(list_doc)

    countries = {l: [] for l in laureates}
    unmatched, skipped_countries = [], set()
    for entry in country_entries(country_doc):
        found = match(entry, laureates)
        if not found:
            unmatched.append(f"{entry[0]}: {entry[3]}")
            continue
        name = ALIASES.get(entry[0], entry[0])
        if name not in valid:
            skipped_countries.add(entry[0])
        elif name not in countries[found]:
            countries[found].append(name)

    rows = [
        (name, year, category, c)
        for (year, category, name, title), cs in countries.items()
        for c in (sorted(cs) or [None])
    ]
    no_country = [f"{l[2]} ({l[0]})" for l, cs in countries.items() if not cs]

    df_country = pd.DataFrame([r[:2] for r in counts], columns=["Country", "Laureates"])
    df_country["Laureates"] = df_country["Laureates"].astype("Int64")
    df_laur = pd.DataFrame(rows, columns=["Name", "Year", "Category", "Country"])
    df_laur = df_laur.sort_values(["Year", "Category", "Name", "Country"])
    df_cat = pd.DataFrame(
        [(c, sum(l[1] == c for l in laureates)) for c in CATEGORIES], columns=["Category", "Count"]
    )
    today = date.today().isoformat()
    df_src = pd.DataFrame(
        [
            ("ByCountry", URL_COUNTRY, today),
            ("Laureates", URL_LIST, today),
            ("Laureates", URL_COUNTRY, today),
            ("ByCategory", URL_LIST, today),
        ],
        columns=["Sheet", "URL", "Retrieved"],
    )

    blanks = [f"{n} (source says '{raw}')" for n, v, raw in counts if v is None]
    notes = [
        "Laureates: if a laureate has two or more countries, there is one row per country.",
        "Laureates: countries come from the per-country lists, including birth-country entries. "
        "Country is blank where the page lists none.",
        "Laureates: Wikipedia's 'China, Republic of' and 'China, People's Republic of' are both written as China.",
        f"ByCategory: counts awards from {FIRST_YEAR} to today, each laureate once per prize "
        "(not once per country).",
        "ByCountry: all years, as in the page's summary table; the number of laureates, not of prizes.",
    ]
    if blanks:
        notes.append("ByCountry: left blank because there is no single number: " + "; ".join(blanks))
    if skipped_counts:
        notes.append("ByCountry: omitted, not on the Info sheet: " + "; ".join(skipped_counts))

    sheets = {
        "ByCountry": (df_country, "tblByCountry", [36, 12]),
        "Laureates": (df_laur, "tblLaureates", [52, 8, 24, 34]),
        "ByCategory": (df_cat, "tblByCategory", [26, 10]),
        "Sources": (df_src, "tblSources", [14, 66, 12]),
    }
    with pd.ExcelWriter(OUT, engine="openpyxl") as writer:
        for sheet, (df, table, widths) in sheets.items():
            df.to_excel(writer, sheet_name=sheet, index=False)
            ws = writer.sheets[sheet]
            add_table(ws, table, len(df), len(df.columns))
            for i, w in enumerate(widths):
                ws.column_dimensions["ABCD"[i]].width = w
        # notes sit below tblSources, separated by a blank row
        ws = writer.sheets["Sources"]
        start = len(df_src) + 3
        ws.cell(start, 1, "Notes")
        for i, note in enumerate(notes, start + 1):
            ws.cell(i, 1, note).alignment = Alignment(wrap_text=True, vertical="top")
            ws.merge_cells(start_row=i, start_column=1, end_row=i, end_column=3)
            ws.row_dimensions[i].height = 15 * (len(note) // 85 + 1)

    print("Row counts (excluding header):")
    for sheet, (df, _, _) in sheets.items():
        print(f"  {sheet}: {len(df)}")
    print(f"Unique laureate awards since {FIRST_YEAR}: {len(laureates)}")
    print("ByCountry omitted:", skipped_counts)
    print("ByCountry blank:", blanks)
    print("Country headings not on Info sheet:", sorted(skipped_countries))
    print("Laureates with no country:", no_country)
    print("Country bullets not matched:", unmatched)
    assert set(df_country["Country"]) <= valid
    assert set(df_laur["Country"].dropna()) <= valid
    assert df_country["Country"].is_unique


if __name__ == "__main__":
    main()
