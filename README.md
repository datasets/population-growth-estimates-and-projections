<a className="gh-badge" href="https://datahub.io/core/population-growth-estimates-and-projections"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

World population reached 8.1 billion in 2023, more than three times the 2.5 billion of 1950; the UN's medium projection has it peaking at 10.3 billion in 2084 and easing to 10.2 billion by 2100, with the low and high variants ending at 7.0 and 14.4 billion. Population estimates for 1950-2023 and nine projection variants to 2100 for every country, region and the world, from the UN World Population Prospects 2024, in thousands.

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
