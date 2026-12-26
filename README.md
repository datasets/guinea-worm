Reported cases of Guinea worm disease fell from about 890,000 in 1989 to 10 in 2025 (provisional), in Chad, Ethiopia and South Sudan. The campaign aims to make it the second human disease eradicated, after smallpox. This dataset gives reported human cases of dracunculiasis each year for the 22 countries that have reported any since 1980, and the world total, from WHO's global surveillance summaries as compiled by Our World in Data.

Updated annually when WHO publishes the year's surveillance summary (see Upkeep).

## What stands out

- **From 890,000 to 10.** Reported cases peaked at about 890,000 in 1989, when Nigeria alone reported 640,000. They fell below 1,000 in 2012 and have stayed between 10 and 54 a year since 2015.
- **Three countries reported human cases in 2025.** Chad and Ethiopia each reported 4 and South Sudan 2 (provisional). In 1989, 15 countries reported cases. WHO counts six countries as endemic (Angola, Cameroon, Chad, Ethiopia, Mali and South Sudan), partly because of infections in animals. It added Cameroon in 2025.

## Data

### data/world.csv

One row per year, 1980-2025 (46 rows): `cases` (WHO's world total), `sum_of_countries` (the sum of the country rows) and `countries_with_cases`.

### data/guinea-worm-cases.csv

One row per country and year, 1980-2025 (1,012 rows): `country_code`, `country`, `year` and `cases`. Only the 22 countries that reported at least one case in any year are included. The source records a 0 both for reported zeros and for years with no report (for example South Sudan before 2006, Sudan 1989-91), so treat early zeros as "no figure".

## Caveats

- **Early totals undercount.** WHO estimates about 3.5 million cases a year in the mid-1980s, in 20 countries. Few countries then searched village by village, so the reported totals for 1980-1986 are far below that; the jump to 760,000 in 1988 and 892,000 in 1989 reflects searching, not a surge in disease. Before 1989 the world total is also higher than the sum of countries, because some early country figures are missing.
- **2025 is provisional.** The 2025 figures come from the Carter Center and are confirmed at the programme's annual meeting in April.
- **Human cases only.** Guinea worm infections in animals, mostly dogs in Cameroon and Chad, are reported separately and are not in this dataset.

## Source and licence

Source: World Health Organization, "Dracunculiasis eradication: global surveillance summary" reports (Weekly Epidemiological Record) to 2024, with provisional 2025 figures from the Carter Center, compiled with major processing by Our World in Data, "Reported cases of guinea worm disease in humans - WHO", https://ourworldindata.org/grapher/number-of-reported-guinea-worm-dracunculiasis-cases, retrieved 19 December 2026. `archive/` holds the CSV and metadata as downloaded and `sources.json` (URLs, sizes, sha256).

Licence: CC BY 4.0 for Our World in Data's compilation. The figures are WHO's, used under WHO's data terms (attribution; not for the promotion of a commercial enterprise). Credit: World Health Organization, via Our World in Data.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads the series on the 20th of each month and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if the columns change or the world total stops matching the countries. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
