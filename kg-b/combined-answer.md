# Nobel laureates per million inhabitants

## Top 10 among the top countries by laureate count

| Rank | Country | Laureates (B) | Population (A) | per 1M | Laureates from | Population from |
|---:|---|---:|---:|---:|---|---|
| 1 | Sweden | 34 | 10,623,148 (31 Oct 2026) | 3.20 | coordinator (`kg-b`) | `kg-a` session |
| 2 | Switzerland | 27 | 9,175,991 (30 Sep 2026) | 2.94 | coordinator (`kg-b`) | `kg-a` session |
| 3 | Austria | 25 | 9,228,795 (1 Oct 2026) | 2.71 | coordinator (`kg-b`) | `kg-a` session |
| 4 | Norway | 14 | 5,646,598 (30 Oct 2026) | 2.48 | coordinator (`kg-b`) | `kg-a` session |
| 5 | Denmark | 14 | 6,047,010 (1 Nov 2026) | 2.32 | coordinator (`kg-b`) | `kg-a` session |
| 6 | United Kingdom | 143 | 69,487,000 (30 Jun 2025) | 2.06 | coordinator (`kg-b`) | `kg-a` session |
| 7 | Ireland | 11 | 5,525,600 (1 Apr 2026) | 1.99 | coordinator (`kg-b`) | `kg-a` session |
| 8 | Hungary | 16 | 9,488,428 (1 Jan 2026) | 1.69 | coordinator (`kg-b`) | `kg-a` session |
| 9 | Germany | 116 | 83,298,787 (30 Jun 2026) | 1.39 | coordinator (`kg-b`) | `kg-a` session |
| 10 | Israel | 14 | 10,310,300 (31 Oct 2026) | 1.36 | coordinator (`kg-b`) | `kg-a` session |

(B) means the number came from the coordinator session in `kg-b`; (A) means it came from the session in `kg-a`.

Manual calculator check, Israel: 14 / 10.3103 = 1.357865, which rounds to 1.36.

The ranking covers the 25 countries with the most laureates, extended to 27 because Belarus, Czech Republic and Egypt tie at 6 for 25th place.

## Small-country check (not part of the top-25 method)

The top-25 cut leaves out small countries with high ratios. These five were checked as well:

| Rank | Country | Laureates (B) | Population (A) | per 1M | Laureates from | Population from |
|---:|---|---:|---:|---:|---|---|
| 1 | Faroe Islands | 1 | 55,616 (1 Oct 2026) | 17.98 | coordinator (`kg-b`) | `kg-a` session |
| 2 | Saint Lucia | 2 | 184,100 (1 Jul 2023) | 10.86 | coordinator (`kg-b`) | `kg-a` session |
| 3 | Iceland | 3 | 397,710 (30 Sep 2026) | 7.54 | coordinator (`kg-b`) | `kg-a` session |
| 4 | Luxembourg | 2 | 690,959 (1 Jan 2026) | 2.89 | coordinator (`kg-b`) | `kg-a` session |
| 5 | Timor-Leste | 2 | 1,409,452 (1 Jul 2026) | 1.42 | coordinator (`kg-b`) | `kg-a` session |

With these five added, the top 10 would be: Faroe Islands (17.98), Saint Lucia (10.86), Iceland (7.54), Sweden (3.20), Switzerland (2.94), Luxembourg (2.89), Austria (2.71), Norway (2.48), Denmark (2.32), United Kingdom (2.06).

The coordinator session checked only these five outside the top 27. Added later, during the self-review (12 Dec 2026): a recalculation from the two xlsx files over all 79 countries that have a laureate count gives the same top 10 as the list above.

## Who supplied each number

| Number | Session | Source |
|---|---|---|
| Laureates (B) | coordinator, `kg-b` | `ByCountry` sheet of `nobel.xlsx`, read from the converted text the graph cites (`graphify-out/converted/`). The `graphify query` output did not include totals. |
| Population (A) | `kg-a` session ("countries.xlsx sheets and rows") | Its countries graph, sourced from https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population, captured 2026-12-11. It reported reading the figures from node attributes in `graph.json`, because `graphify query` text output does not print them. |
| per 1M | coordinator, `kg-b` | B / (A / 1,000,000) |

## Missing data

- **Laureate count missing:** Taiwan. The workbook cell is blank because the source gave a range, not a single number. Its population (23,204,000, 31 Oct 2026, from `kg-a`) is known, but no ratio was computed and it is not ranked.
- **Population missing:** none; `kg-a` found every country requested.

## Caveats

- Population reference dates differ by country (2023 to late 2026).
- Laureates who belong to more than one country can be counted in each of them.
