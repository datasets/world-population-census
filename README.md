The world had about 8.2 billion people in mid-2026, more than three times as many as in 1950. The US Census Bureau projects that it will keep growing for most of this century, to a peak of about 10.6 billion in 2093. This dataset gives the population of 227 countries and areas (all those with 5,000 people or more) every year from 1950 to 2100, with births, deaths, migration, fertility, life expectancy and median age, from the Census Bureau's International Database, and the world total summed from the countries.

## What stands out

- **8 billion in 2024, 10 billion by 2059.** The midyear world total first tops 8 billion in 2024; Census projects 9 billion in 2039 and 10 billion in 2059, a peak of about 10.6 billion in 2093 and a slight fall by 2100. That is later and higher than the United Nations' projection (a peak of about 10.3 billion in the mid-2080s).
- **India has overtaken China.** By Census's figures India passed China in 2024. China's population peaked in 2021 at 1.41 billion; Census projects it will fall to about 660 million by 2100, less than half.
- **Africa's giants rise.** By 2100 Nigeria (about 620 million) and the DR Congo (about 580 million) would be the third and fourth most populous countries, ahead of Pakistan and the United States.
- **47 countries and areas are already shrinking.** In 2026 Census's growth rate is below zero for 47 of them, home to about 2.1 billion people: among them China, Russia, Japan, Germany, Italy, South Korea and Poland.

## Data

- `data/world.csv`: world population by year, 1950-2100, summed from the 227 countries and areas, with the change from the year before.
- `data/countries.csv`: one row per country or area and year: population at 1 July, Census's growth rate, births, deaths, net migrants, fertility rate, life expectancy and median age. Births, deaths, migration and the rates are blank in early years for many countries.

## Method

The Census Bureau estimates each country's population from censuses, surveys and registers and projects it forward from a base year that differs by country, so there is no single year where estimates end and projections begin. There is no world figure in the release, so the world total here is the sum of the 227 countries and areas. Where a country's series switches source it can jump: the published US series drops by 2.3 million between 2025 and 2026, where Census moves from its Vintage 2025 estimates to its 2023 national projections, although Census's growth rate for 2026 is positive. Use `growth_rate_pct`, not the difference between years, for one country's growth around that point. Hong Kong, Macao and Taiwan are listed separately from China; the West Bank and the Gaza Strip are listed separately.

## Source and licence

US Census Bureau, [International Database (IDB)](https://www.census.gov/programs-surveys/international-programs/about/idb.html), November 2026 release, entire dataset (`https://www.census.gov/data-tools/demo/data/idb/dataset/idbzip.zip`, file `idb5yr.txt`, SHA-256 `d6c64e0a0dbfb3ae8e3c819476a043b9844ea3c2c30b92d53a305ec6f6eb5cff`), retrieved 12 December 2026. Country names: from [country-codes](https://datahub.io/core/country-codes) (CLDR English names) plus Kosovo, the West Bank and the Gaza Strip, in `archive/country-names.csv`.

The IDB is a work of the US federal government and in the public domain in the United States (`US-PD`). The Census Bureau says: "Data/works created by Census Bureau employees generally are not subject to copyright protection within the United States" ([DS027](https://www2.census.gov/foia/ds_policies/ds027.pdf)), and asks users to [cite it](https://www.census.gov/about/policies/citation.html) as the source. Cite as: U.S. Census Bureau, International Database, November 2026 release, accessed 12 December 2026.

## Upkeep

Frozen snapshot of the November 2026 release; Census plans the next release for November 2027. `scripts/build.py` rebuilds the CSVs from the downloaded zip (85 MB, not kept in the repo).
