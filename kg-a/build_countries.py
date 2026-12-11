"""Build countries.xlsx from English Wikipedia.

Run: uv run --with pandas --with lxml --with openpyxl --with requests build_countries.py
"""
import io
import re
from datetime import date
from pathlib import Path

import pandas as pd
import requests
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.table import Table, TableStyleInfo

BASE = "https://en.wikipedia.org/wiki/"
URLS = {
    "Population": BASE + "List_of_countries_and_dependencies_by_population",
    "Area": BASE + "List_of_countries_and_dependencies_by_area",
    # The only one of these lists that gives continent and capital in one table.
    "Info": BASE + "List_of_national_capitals",
}
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
}
OUTPUT = Path(__file__).with_name("countries.xlsx")

# Trailing "(sovereign state)" / status labels that are not part of the name.
SUFFIX = re.compile(
    r"\s*\((?:US|UK|China|France|Netherlands|Denmark|New Zealand|Australia|"
    r"Norway|Finland|Chile|Argentina|disputed|Unclaimed|Côte d'Ivoire)\)$"
)
# Different spellings of the same place -> the one name used in every sheet.
ALIASES = {
    "Bahamas, The": "Bahamas",
    "Gambia, The": "Gambia",
    "The Gambia": "Gambia",
    "East Timor": "Timor-Leste",
    "Congo": "Republic of the Congo",
    "United States Virgin Islands": "U.S. Virgin Islands",
    "Åland Islands": "Åland",
}
NOT_COUNTRIES = {"World", "Earth", "European Union (de facto)", "European Union"}


def strip_notes(value):
    """Remove footnote markers such as [3] or [a] and tidy whitespace."""
    if pd.isna(value):
        return None
    text = re.sub(r"\[[^\]]*\]", "", str(value))
    return " ".join(text.split()) or None


def country_name(value):
    name = strip_notes(value)
    if name is None:
        return None
    name = SUFFIX.sub("", name)
    return ALIASES.get(name, name)


def fetch_table(url, required_columns):
    response = requests.get(url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    for table in pd.read_html(io.StringIO(response.text)):
        if set(required_columns) <= set(map(str, table.columns)):
            return table
    raise RuntimeError(f"No table with columns {required_columns} at {url}")


def with_countries(df, column):
    df = df.assign(Country=df[column].map(country_name))
    return df[df["Country"].notna() & ~df["Country"].isin(NOT_COUNTRIES)]


def build_population():
    df = fetch_table(URLS["Population"], ["Location", "Population", "Date"])
    df = with_countries(df, "Location")
    return pd.DataFrame({
        "Country": df["Country"],
        "Population": pd.to_numeric(df["Population"].map(strip_notes)).astype("Int64"),
        # Kept as text: some entries give only a year.
        "Date": df["Date"].map(strip_notes),
    }).reset_index(drop=True)


def parse_area(value):
    """'17,098,246 (6,601,667)' -> 17098246.0 (the km2 figure)."""
    text = strip_notes(value)
    match = re.match(r"[\d,]+(?:\.\d+)?", text or "")
    return float(match.group().replace(",", "")) if match else None


def build_area():
    total = "Total in km2 (mi2)"
    df = fetch_table(URLS["Area"], ["Country / dependency", total])
    df = with_countries(df, "Country / dependency")
    return pd.DataFrame({
        "Country": df["Country"],
        "Area_km2": df[total].map(parse_area),
    }).reset_index(drop=True)


def join_unique(values):
    """Join the distinct non-empty values, in page order."""
    kept = [v for v in dict.fromkeys(map(strip_notes, values)) if v and v.lower() != "none"]
    return "; ".join(kept) or None


def build_info():
    df = fetch_table(URLS["Info"], ["City/Town", "Country/Territory", "Continent"])
    df = with_countries(df, "Country/Territory")
    # One row per country; countries with several capitals get all of them.
    grouped = df.groupby("Country", sort=False).agg(
        Continent=("Continent", join_unique),
        Capital=("City/Town", join_unique),
    )
    return grouped.reset_index().sort_values("Country").reset_index(drop=True)


def add_table(sheet, name):
    sheet_range = f"A1:{get_column_letter(sheet.max_column)}{sheet.max_row}"
    table = Table(displayName=name, ref=sheet_range)
    table.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    sheet.add_table(table)
    for column in sheet.columns:
        width = max(len(str(c.value)) for c in column if c.value is not None)
        sheet.column_dimensions[column[0].column_letter].width = min(width + 3, 90)


def main():
    sheets = {
        "Population": build_population(),
        "Area": build_area(),
        "Info": build_info(),
    }
    for name, df in sheets.items():
        duplicates = df.loc[df["Country"].duplicated(), "Country"].tolist()
        if duplicates:
            raise RuntimeError(f"Duplicate countries in {name}: {duplicates}")

    sheets["Sources"] = pd.DataFrame(
        [(name, url, date.today().isoformat()) for name, url in URLS.items()],
        columns=["Sheet", "URL", "Retrieved"],
    )

    with pd.ExcelWriter(OUTPUT, engine="openpyxl") as writer:
        for name, df in sheets.items():
            df.to_excel(writer, sheet_name=name, index=False)
            add_table(writer.sheets[name], f"tbl{name}")
        for cell in writer.sheets["Population"]["B"][1:]:
            cell.number_format = "#,##0"
        for cell in writer.sheets["Area"]["B"][1:]:
            cell.number_format = "#,##0.##" if cell.value and cell.value % 1 else "#,##0"

    print(f"Wrote {OUTPUT.name}\n\nRow counts:")
    for name, df in sheets.items():
        print(f"  {name}: {len(df)}")

    names = {n: set(sheets[n]["Country"]) for n in URLS}
    everyone = sorted(set().union(*names.values()))
    mismatched = [c for c in everyone if not all(c in s for s in names.values())]
    print(f"\nCountries not in all three country sheets ({len(mismatched)} of {len(everyone)}):")
    for country in mismatched:
        present = ", ".join(n for n in names if country in names[n])
        missing = ", ".join(n for n in names if country not in names[n])
        print(f"  {country}: in {present}; missing from {missing}")

    print("\nEmpty cells:")
    for name, df in sheets.items():
        for _, row in df[df.isna().any(axis=1)].iterrows():
            print(f"  {name} / {row.iloc[0]}: {', '.join(row.index[row.isna()])}")


if __name__ == "__main__":
    main()
