<a className="gh-badge" href="https://datahub.io/core/population-growth-estimates-and-projections"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

Total Population - Both Sexes. De facto population in a country, area or region as of 1 July of the year indicated. Figures are presented in thousands.

## Data

Data comes from the [United Nations Population Division, World Population Prospects 2024](https://population.un.org/wpp/) (`WPP2024_TotalPopulationBySex.csv.gz`). Total population (both sexes combined) by region, subregion and country, annually for 1950-2100 (thousands), in machine-readable CSV. The dataset has several resources:
* Estimates, 1950 - 2023
* Medium, High and Low fertility variants, 2024 - 2100
* Constant fertility, Instant replacement, Momentum, Zero migration, Constant mortality and No change variants, 2024 - 2100

The refresh job runs monthly and picks up a new WPP revision (published every two years) once `WPP_REVISION` in the script is bumped.

## Preparation

You will need Python 3.8 or greater (standard library only). To update the data run:

```
python population_estimates_flow.py
```

## Licence

United Nations, Department of Economic and Social Affairs, Population Division (2024). World Population Prospects 2024, Online Edition.
