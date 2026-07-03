# Data Provenance Documentation

## GloHEAD v1.0.0

This document provides complete provenance information for all data sources integrated into the GloHEAD dataset.

---

## 1. Global Burden of Disease (GBD) 2023

### Source Information
- **Provider**: Institute for Health Metrics and Evaluation (IHME)
- **URL**: https://vizhub.healthdata.org/gbd-results/
- **Version**: GBD 2023 (released 2025)
- **Download Date**: 2025-07-26 to 2025-08-03

### Data Retrieved
- PCOS prevalence, incidence, DALYs
- Spatial reporting definitions (raw vs standardized) are documented in `docs/COUNTRY_COVERAGE.md`.
- Years: 1990–2023
- Age groups: All ages, age-standardized, 5-year bands
- Sex: Female only

### Access Method
- GHDx query tool
- Bulk CSV downloads

### License
- CC BY-NC 4.0
- Citation required: "Global Burden of Disease Collaborative Network. Global Burden of Disease Study 2023 Results. Seattle: IHME, 2025."

### Tables Populated
- `pcos_complete_with_regions`
- `pcos_195_countries`
- `pcos_codi_2022_2023`

---

## 2. ERA5 Climate Reanalysis

### Source Information
- **Provider**: European Centre for Medium-Range Weather Forecasts (ECMWF)
- **Service**: Copernicus Climate Data Store
- **URL**: https://cds.climate.copernicus.eu/
- **Version**: ERA5 hourly data on single levels
- **Download Date**: 2025-07-26

### Data Retrieved
- 2m temperature (hourly → aggregated to annual)
- Total precipitation
- 10m wind speed
- Surface solar radiation

### Processing
- Extracted for capital city coordinates of each country
- Aggregated from hourly to annual statistics
- Derived variables: extreme heat days, extreme cold days, seasonality

### License
- Copernicus Climate Data Store License
- Free for research use with attribution

### Tables Populated
- `era5_climate`

---

## 3. World Bank Development Indicators (WDI)

### Source Information
- **Provider**: World Bank Group
- **URL**: https://databank.worldbank.org/source/world-development-indicators
- **API**: https://api.worldbank.org/v2/
- **Download Date**: 2025-07-26

### Indicators Retrieved
| Code | Indicator |
|------|-----------|
| NY.GDP.PCAP.CD | GDP per capita (current US$) |
| NY.GDP.PCAP.PP.CD | GDP per capita, PPP (current int'l $) |
| SP.URB.TOTL.IN.ZS | Urban population (% of total) |
| SH.H2O.BASW.ZS | Basic drinking water services (% pop.) |
| SH.STA.BASS.ZS | Basic sanitation services (% pop.) |
| SP.POP.TOTL | Total population |

### License
- CC BY 4.0
- Attribution: "World Bank Development Indicators"

### Tables Populated
- `world_bank`
- `world_bank_ppp_direct`
- `world_bank_urbanization_full`
- `ppp_gdp_data`

---

## 4. WHO Global Health Observatory (GHO)

### Source Information
- **Provider**: World Health Organization
- **URL**: https://www.who.int/data/gho
- **API**: https://ghoapi.azureedge.net/api/
- **Download Date**: 2025-07-27

### Indicators Retrieved
- PHE_HHAIR_POP_CLEAN_FUELS: Population with clean cooking fuels
- PHE_HHAIR_POP_POLLUTING_FUELS: Population with polluting fuels
- WSH indicators: Water and sanitation access
- AIR indicators: Ambient air pollution

### License
- Open access for research
- Attribution required

### Tables Populated
- `who_env`

---

## 5. Satellite-Derived PM2.5 Data

### Source Information
- **Provider**: Atmospheric Composition Analysis Group (van Donkelaar et al.)
- **URL**: https://sites.wustl.edu/acag/datasets/
- **Publication**: van Donkelaar A, et al. Environ Sci Technol. 2021;55:15287-300.
- **Version**: V5.GL.03
- **Download Date**: 2025-07-27

### Data Retrieved
- Annual population-weighted PM2.5 concentrations
- Geographic mean PM2.5
- Population exposure distributions by threshold

### Coverage
- 1998–2022
- Global 0.01° × 0.01° gridded data
- Aggregated to country level

### License
- Open access
- Citation required

### Tables Populated
- `pm25_pollution`

---

## 6. CO2 Emissions Data

### Source Information
- **Provider**: Our World in Data
- **URL**: https://github.com/owid/co2-data
- **Original Sources**: Global Carbon Project, CDIAC
- **Download Date**: 2025-07-27

### Data Retrieved
- Per capita CO2 emissions (metric tons)
- Production-based emissions

### License
- CC BY 4.0
- Citation: "Our World in Data based on Global Carbon Project"

### Tables Populated
- `co2_emissions`

---

## 7. Summary Exposure Values (SEV)

### Source Information
- **Provider**: IHME / GBD Study
- **URL**: https://vizhub.healthdata.org/gbd-results/
- **Version**: GBD 2023
- **Download Date**: 2025-10-14 to 2025-10-15

### Data Retrieved
- 89 risk factor SEVs
- Age-standardized and age-specific
- Female-specific exposures

### Risk Factor Categories
- Air pollution (ambient, household)
- Water, sanitation, hygiene
- Occupational exposures (25 categories)
- Dietary risks
- Metabolic risks
- Behavioral risks

### License
- CC BY-NC 4.0

### Tables Populated
- `gbd_severity`
- `gbd_severity_2022_2023`
- `sev_data_f15_49`

---

## Data Processing Timestamps

| Table | Created | Last Modified |
|-------|---------|---------------|
| pcos_complete_with_regions | 2025-08-03 | 2025-10-13 |
| era5_climate | 2025-07-26 | 2025-07-26 |
| pm25_pollution | 2025-07-27 | 2025-07-27 |
| world_bank | 2025-07-26 | 2025-07-26 |
| co2_emissions | 2025-07-27 | 2025-07-27 |
| who_env | 2025-07-27 | 2025-07-27 |
| gbd_severity | 2025-10-14 | 2025-10-15 |
| country_mapping | 2025-08-01 | 2025-08-01 |

---

## Harmonization Log

### Country Name Standardization

The following major mappings were applied:

| Original Name | Standardized Name | Source |
|---------------|-------------------|--------|
| "United States of America" | "United States" | GBD |
| "Russian Federation" | "Russia" | World Bank |
| "Republic of Korea" | "South Korea" | GBD |
| "Viet Nam" | "Vietnam" | GBD |
| "Iran (Islamic Republic of)" | "Iran" | World Bank |
| "Bolivia (Plurinational State of)" | "Bolivia" | GBD |
| "Venezuela (Bolivarian Republic of)" | "Venezuela" | GBD |
| "Côte d'Ivoire" | "Ivory Coast" | Mixed |
| "Cabo Verde" | "Cape Verde" | World Bank |
| "Czechia" | "Czech Republic" | GBD |

### Temporal Alignment

| Source | Original Resolution | Aligned Resolution |
|--------|--------------------|--------------------|
| ERA5 | Hourly | Annual |
| World Bank | Annual | Annual |
| PM2.5 | Annual | Annual |
| GBD | Annual | Annual |
| WHO GHO | Irregular | Annual (interpolated) |

---

## Checksums

File integrity can be verified using the following SHA-256 checksums:

```
[To be generated upon final data freeze]
comprehensive_climate_pcos_db_20250730_174633.db: [SHA256]
```

---

## Contact

For questions about data provenance:
- **Primary Contact**: Zhongfeng Shi (shizhongfeng@gdpu.edu.cn)
- **Data Issues**: Open an issue at https://github.com/shizhf999/glohead-dataset/issues
