# Nobel laureates per million inhabitants

Calculation: laureates / (population / 1,000,000), done by the coordinator session.

- **Laureate counts:** coordinator session (kg-b), `ByCountry` sheet, all years. Source: Wikipedia "List of Nobel laureates by country", retrieved 2026-12-08.
- **Populations:** kg-a-c1 session (kg-a), from its countries graph. Source it reports: Wikipedia "List of countries and dependencies by population", retrieved 2026-12-08.

## Top 10 among the 25 countries with the most laureates

Belarus, Czech Republic and Egypt tie for 25th place with 6 each, so 27 countries were ranked.

| # | Country | Laureates (coordinator, kg-b) | Population (kg-a-c1) | Population date | Per million |
|--:|---|--:|--:|---|--:|
| 1 | Sweden | 34 | 10,623,148 | 2026-10-31 | 3.20 |
| 2 | Switzerland | 27 | 9,175,991 | 2026-09-30 | 2.94 |
| 3 | Austria | 25 | 9,228,795 | 2026-10-01 | 2.71 |
| 4 | Norway | 14 | 5,646,598 | 2026-10-30 | 2.48 |
| 5 | Denmark | 14 | 6,044,001 | 2026-10-01 | 2.32 |
| 6 | United Kingdom | 143 | 69,487,000 | 2025-06-30 | 2.06 |
| 7 | Ireland | 11 | 5,525,600 | 2026-04-01 | 1.99 |
| 8 | Hungary | 16 | 9,488,428 | 2026-01-01 | 1.69 |
| 9 | Germany | 116 | 83,298,787 | 2026-06-30 | 1.39 |
| 10 | Israel | 14 | 10,310,300 | 2026-10-31 | 1.36 |

## Top 10 among all countries with a count

The top-25 cut leaves out small countries with few laureates. This ranking uses every country in `ByCountry` that has a number (80 of 81).

| # | Country | Laureates (coordinator, kg-b) | Population (kg-a-c1) | Population date | Per million |
|--:|---|--:|--:|---|--:|
| 1 | Faroe Islands | 1 | 55,616 | 2026-10-01 | 17.98 |
| 2 | Saint Lucia | 2 | 184,100 | 2023-07-01 | 10.86 |
| 3 | Iceland | 3 | 397,710 | 2026-09-30 | 7.54 |
| 4 | Sweden | 34 | 10,623,148 | 2026-10-31 | 3.20 |
| 5 | Switzerland | 27 | 9,175,991 | 2026-09-30 | 2.94 |
| 6 | Luxembourg | 2 | 690,959 | 2026-01-01 | 2.89 |
| 7 | Austria | 25 | 9,228,795 | 2026-10-01 | 2.71 |
| 8 | Norway | 14 | 5,646,598 | 2026-10-30 | 2.48 |
| 9 | Denmark | 14 | 6,044,001 | 2026-10-01 | 2.32 |
| 10 | United Kingdom | 143 | 69,487,000 | 2025-06-30 | 2.06 |

Faroe Islands is a self-governing territory of Denmark, not a sovereign state. Places with only 1 or 2 laureates rank high because their populations are very small.

## The other countries in the top-25 group

| # | Country | Laureates (coordinator, kg-b) | Population (kg-a-c1) | Population date | Per million |
|--:|---|--:|--:|---|--:|
| 11 | United States | 426 | 341,784,857 | 2025-07-01 | 1.25 |
| 12 | Netherlands | 22 | 18,192,693 | 2026-09-30 | 1.21 |
| 13 | France | 78 | 69,081,996 | 2026-01-01 | 1.13 |
| 14 | Belgium | 12 | 11,956,868 | 2026-10-01 | 1.00 |
| 15 | Canada | 30 | 41,798,407 | 2026-07-01 | 0.72 |
| 16 | Belarus | 6 | 9,056,080 | 2026-01-01 | 0.66 |
| 17 | Czech Republic | 6 | 10,903,655 | 2026-06-30 | 0.55 |
| 18 | Australia | 15 | 27,921,150 | 2026-03-31 | 0.54 |
| 19 | Poland | 19 | 37,212,000 | 2026-09-30 | 0.51 |
| 20 | Italy | 21 | 58,946,570 | 2026-08-31 | 0.36 |
| 21 | Japan | 34 | 122,430,000 | 2026-11-01 | 0.28 |
| 22 | Ukraine | 7 | 28,500,000 | 2026-07-01 | 0.25 |
| 23 | Russia | 30 | 146,028,325 | 2025-01-01 | 0.21 |
| 24 | South Africa | 12 | 63,522,380 | 2026-06-30 | 0.19 |
| 25 | Spain | 8 | 49,935,642 | 2026-10-01 | 0.16 |
| 26 | Egypt | 6 | 108,613,296 | 2026-01-01 | 0.06 |
| 27 | India | 13 | 1,429,404,000 | 2026-07-01 | 0.01 |

## Missing data

- **Populations:** none. kg-a-c1 found all 81 requested.
- **Laureate counts:** Taiwan. The cell is empty because the source page gave no single number. It is not ranked; at its population it would need 32 laureates to enter the first table.

## Limits

- `graphify query` with `--budget 1500` was truncated (37 of 321 nodes) and did not return the counts. They were read from the converted source of the kg-b graph (`graphify-out/converted/`).
- `build_nobel.py` keeps only countries whose names appear in the kg-a country list. Any other place on the Wikipedia page is absent here, and the full match of names is therefore expected.
- Population dates range from 2022-06-14 to 2026-11-01.
- All-time laureate counts are divided by current population.
