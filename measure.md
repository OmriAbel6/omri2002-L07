| מדידה | לפני | אחרי | הפרש |
|---|---|---|---|
| קריאה ישירה (מדידה 9) | 38600 | 46200 | 7600 |
| דרך הגרף (מדידה 10) | 38600 | 48400 | 9800 |
| דרך הגרף בתקציב 4000 (מדידה 10ב) | 38600 | 51800 | 13200 |

## השאלות שנמדדו

לפני כל מדידה הורצו `/clear` וקריאה של `/context`.

**קריאה ישירה (מדידה 9):**

> Answer using only kg-a/countries.xlsx and kg-b/nobel.xlsx. Do not touch any graphify-out folder. Which 5 countries have the most Nobel laureates per million inhabitants? Show the 5 numbers, and report any country with a missing population instead of guessing.

**דרך הגרף (מדידה 10):**

> Answer using only the two knowledge graphs. Run exactly these two commands and do not open any .xlsx file: graphify query "Nobel laureates by country" --graph kg-b/graphify-out/graph.json ; graphify query "population by country" --graph kg-a/graphify-out/graph.json . Which 5 countries have the most Nobel laureates per million inhabitants? Show the 5 numbers and say explicitly what data was missing from the subgraphs.

**דרך הגרף בתקציב 4000 (מדידה 10ב):** כמו מדידה 10, עם `--budget 4000` בשתי הפקודות, ובלי קריאה של `graphify-out/converted`.

## קריאה ישירה (מדידה 9)

Laureates per million inhabitants, from `kg-a/countries.xlsx` (population) and `kg-b/nobel.xlsx` (ByCountry):

| # | Country | Laureates | Population | Per million |
|---|---|---|---|---|
| 1 | Faroe Islands | 1 | 55,616 | 17.98 |
| 2 | Saint Lucia | 2 | 184,100 | 10.86 |
| 3 | Iceland | 3 | 397,710 | 7.54 |
| 4 | Sweden | 34 | 10,623,148 | 3.20 |
| 5 | Switzerland | 27 | 9,175,991 | 2.94 |

- **Missing population:** none. All 79 countries with a laureate count matched a population row by name.
- **Missing data (not a population):** Taiwan has a population (23,204,000) but a blank laureate count in `ByCountry`. I left it out instead of guessing a count, so it isn't ranked. If it has even a few laureates, it could change the list.
- **Close to the cutoff:** Luxembourg (2.89) and Austria (2.71) are just behind Switzerland.
- **Small populations:** The top three are tiny, so a single laureate moves their rate a lot.

## דרך הגרף (מדידה 10)

I can't give you the 5 countries or their numbers. The two subgraphs don't contain the data needed to compute them, and I won't invent figures. I ran exactly the two commands and opened no `.xlsx` file.

**What the subgraphs returned**

- **`kg-b` (Nobel laureates by country):** This returned 31 nodes. They describe the structure of the build, not the data:
  - the `build_nobel.py` script and its functions, such as `country_entries()`, `by_country()` and `laureate_list()`
  - the sheet names `ByCountry`, `Laureates` and `ByCategory`
  - citations of the Wikipedia pages "List of Nobel laureates" and "List of Nobel laureates by country"
- **`kg-a` (population by country):** This returned 507 nodes, but the output was truncated to 53. It lists country names (Abkhazia, Afghanistan, Albania and so on, in alphabetical order up to Christmas Island) and a `Population` node. It shows no population values.

**What was missing**

1. **Laureate counts per country.** No node carries a count. The `ByCountry` sheet appears only as a label, and its rows were not extracted into the graph.
2. **Population figures.** The `Population` node and the country nodes have no numeric values attached. The data may be in the 454 nodes that were cut, but the output doesn't show it.
3. **The rest of the population list.** The output stopped alphabetically at "Christmas Island". Countries such as Denmark, Sweden, Switzerland, Norway and Austria that would likely rank highly weren't shown. Austria appeared only as a name.
4. **Per-million figures.** There are no ratios to read. Computing them would need counts and populations for the same countries, and I have neither.
5. **Matching country names.** I couldn't check that the names in the two graphs line up, for example "United States" against "USA".

**Options**

- Rerun the population query with `--budget 18539` to get all 507 nodes. That may expose population values if they're stored in the graph. The Nobel graph would still lack counts.
- Allow me to read the `.xlsx` files, or the converted markdown under `graphify-out/converted/`. That's the only reliable source for the numbers.

הערת תיקון: הנתונים קיימים ב-`graph.json` (אוכלוסייה ב-A, ספירות זוכים ב-B), והם היו חסרים רק בפלט השאילתה.

## דרך הגרף בתקציב 4000 (מדידה 10ב)

I can't give the 5 numbers. The two subgraphs contain no laureate counts and no population figures, so any ranking would be made up.

**What the Nobel subgraph (kg-b) returned**
- It returned 31 nodes, almost all of them code structure from `build_nobel.py`. These include `country_entries()`, `by_country()`, `laureate_list()`, `match()` and the library imports.
- It also has nodes for the sheets `Laureates`, `ByCountry` and `ByCategory`, plus the Wikipedia source pages.
- Those sheet nodes are only labels and `cites` edges. There is no country node with a laureate count, and no edge or attribute carrying one.

**What the population subgraph (kg-a) returned**
- It found 507 nodes, but the 4000-token budget showed only 108. The cut was alphabetical, so the list stops at Israel and everything from Italy to Zimbabwe is missing.
- The visible nodes are country names (Afghanistan, Albania, and so on) with source line numbers and community labels such as "Africa Capitals" and "X + capital".
- None of them has a population value. The `Population` node is only a column header, and there is no `population = N` attribute or edge.

**Missing data**
1. Laureate counts per country. There are none in kg-b, and the `ByCountry` sheet is not expanded into per-country nodes.
2. Population figures for any country. kg-a has country names but no numbers.
3. About 399 population-graph nodes, cut by the budget. The truncation message suggests `--budget 18539` to see them all.
4. Any link between the two graphs. A country in kg-a and the same country in kg-b have no shared key, so even with numbers a join would have to match names by hand (for example "Czech Republic" against "Czechia").

I stuck to the constraint and did not open any `.xlsx` or `graphify-out/converted` file. Raising the budget would not fix this, because the graphs don't hold the numbers in the first place. To get the answer, the extraction would need to put the per-country counts and populations on nodes, or reading the converted sheets would have to be allowed.

הערת תיקון: הנתונים קיימים ב-`graph.json` (אוכלוסייה ב-A, ספירות זוכים ב-B), והם היו חסרים רק בפלט השאילתה.

הערת תיקון נוספת: הדוגמה "Czech Republic" מול "Czechia" בתשובה 10ב שגויה. בשני קובצי `graph.json` התווית היא `Czech Republic`. התשובה עצמה מובאת כפי שנכתבה.
