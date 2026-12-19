Reported cases of Guinea worm disease fell from about 890,000 in 1989 to 10 in 2025, in Chad, Ethiopia and South Sudan. The campaign aims to make it the second human disease eradicated, after smallpox. This dataset gives reported human cases of dracunculiasis each year for the 22 countries that have reported any since 1980, and the world total, from WHO's global surveillance summaries as compiled by Our World in Data.

Updated annually when WHO publishes the year's surveillance summary (see Upkeep).

## What stands out

- **From 890,000 to 10.** Reported cases peaked at 892,000 in 1989, when Nigeria alone reported 640,000. They fell below 1,000 in 2012 and have stayed between 10 and 54 a year since 2015.
- **Three countries left.** In 2025 Chad and Ethiopia each reported 4 cases and South Sudan 2. In 1989, 15 countries reported cases.

## Data

### data/world.csv

One row per year, 1980-2025 (46 rows): `cases` (WHO's world total), `sum_of_countries` (the sum of the country rows) and `countries_with_cases`.

### data/guinea-worm-cases.csv

One row per country and year (1,012 rows): `country_code`, `country`, `year` and `cases`. Only the 22 countries that reported at least one case in any year are included. A 0 is a reported zero; years without a figure are left out.

## Caveats

- **Early totals undercount.** Before the late 1980s few countries searched village by village, so the totals for 1980-1986 are far below the true number; the jump to 760,000 in 1988 and 892,000 in 1989 reflects searching, not a surge in disease. Before 1989 the world total is also higher than the sum of countries, because some early country figures are missing.
- **Human cases only.** Guinea worm infections in animals, mostly dogs in Chad, are reported separately and are not in this dataset.

## Source and licence

Source: World Health Organization, "Dracunculiasis eradication: global surveillance summary 2025" and earlier summaries (Weekly Epidemiological Record), with major processing by Our World in Data, "Reported cases of guinea worm disease in humans - WHO", https://ourworldindata.org/grapher/number-of-reported-guinea-worm-dracunculiasis-cases, retrieved 19 December 2026. `archive/` holds the CSV and metadata as downloaded and `sources.json` (URLs, sizes, sha256).

Licence: CC BY 4.0 for Our World in Data's compilation. The figures are WHO's, used under WHO's data terms (attribution; not for the promotion of a commercial enterprise). Credit: World Health Organization, via Our World in Data.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) downloads the series on the 20th of each month and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if the columns change or the world total stops matching the countries. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py`.
