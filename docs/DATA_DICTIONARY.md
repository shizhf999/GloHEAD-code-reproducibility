# GloHEAD Data Dictionary

**Global Health & Environment Aggregated Dataset (GloHEAD)**

Version: 1.0.0  
Last Updated: 2026-01-14  
DOI: [To be assigned upon acceptance]

---

## Overview

GloHEAD is a harmonized, analysis-ready dataset integrating health burden indicators with environmental, climatic, and socioeconomic factors spanning **1990–2023**.

For transparency, we report spatial coverage using two complementary definitions:

- **GBD 204 reference set**: the official GBD list used for completeness reporting of GBD-derived tables.
- **Standardized release set**: **201 standardized countries/territories** derived from **216 raw GBD location labels** after alias normalization and harmonization for cross-source joins (see `docs/COUNTRY_COVERAGE.md`).

This dataset is designed to facilitate reproducible research on environment–health relationships at the population level.

### Key Statistics

| Metric | Value |
|--------|-------|
| Countries/Territories | See `TECHNICAL_VALIDATION.md` |
| Temporal Coverage | 1990–2023 (34 years) |
| Total Variables | 210 |
| Primary Data Sources | 7 international databases |
| Total Records | See `TECHNICAL_VALIDATION.md` |
| Data Completeness | See `TECHNICAL_VALIDATION.md` |

---

## Data Sources

| Source | Organization | Variables | Coverage | License |
|--------|--------------|-----------|----------|---------|
| GBD 2023 | IHME | PCOS prevalence, DALYs, incidence | 1990–2023 (see `docs/COUNTRY_COVERAGE.md` for release definitions) | CC BY-NC 4.0 |
| ERA5 | ECMWF/Copernicus | Temperature, precipitation, extremes | Global, 1990–2023 | Copernicus License |
| World Bank WDI | World Bank | GDP, urbanization, demographics | 217 economies, 1960–2023 | CC BY 4.0 |
| WHO GHO | WHO | Air pollution, WASH, health indicators | 194 member states | Open access |
| PM2.5 Satellite | van Donkelaar et al. | Particulate matter concentrations | Global, 1998–2022 | Open access |
| CO2 Emissions | Our World in Data | Per capita emissions | 207 countries, 1990–2023 | CC BY 4.0 |
| SEV Database | IHME | 89 risk factor exposure values | 1990–2023 (see `docs/COUNTRY_COVERAGE.md` for release definitions) | CC BY-NC 4.0 |

---

## Database Schema

### Core Tables

#### 1. `pcos_complete_with_regions`
**Description**: Primary health outcome table containing PCOS burden estimates from GBD 2023.

| Column | Type | Description | Unit | Example |
|--------|------|-------------|------|---------|
| `measure_id` | INT | GBD measure identifier | - | 5 |
| `measure_name` | TEXT | Measure type | - | "Prevalence" |
| `location_id` | INT | GBD location identifier | - | 160 |
| `location_name` | TEXT | Country/territory name | - | "Afghanistan" |
| `sex_id` | INT | Sex identifier (2=Female) | - | 2 |
| `sex_name` | TEXT | Sex category | - | "Female" |
| `age_id` | INT | Age group identifier | - | 22 |
| `age_name` | TEXT | Age group label | - | "Age-standardized" |
| `cause_id` | INT | GBD cause identifier | - | 605 |
| `cause_name` | TEXT | Disease name | - | "Polycystic ovarian syndrome" |
| `metric_id` | INT | Metric identifier | - | 3 |
| `metric_name` | TEXT | Metric type | - | "Rate" |
| `year` | INT | Calendar year | - | 2023 |
| `val` | REAL | Point estimate | per 100,000 | 1625.42 |
| `upper` | REAL | Upper uncertainty bound | per 100,000 | 2215.66 |
| `lower` | REAL | Lower uncertainty bound | per 100,000 | 972.25 |

**Records**: 1,080,516  
**Temporal Range**: 1990–2023

---

#### 2. `era5_climate`
**Description**: Climate indicators derived from ERA5 reanalysis data.

| Column | Type | Description | Unit | Example |
|--------|------|-------------|------|---------|
| `country` | TEXT | Country name | - | "Australia" |
| `year` | INT | Calendar year | - | 2023 |
| `city` | TEXT | Reference city for measurements | - | "Canberra" |
| `latitude` | REAL | Latitude coordinate | degrees | -35.28 |
| `longitude` | REAL | Longitude coordinate | degrees | 149.13 |
| `annual_temp_max` | REAL | Maximum annual temperature | °C | 36.7 |
| `annual_temp_min` | REAL | Minimum annual temperature | °C | -3.1 |
| `annual_temp_mean` | REAL | Mean annual temperature | °C | 12.59 |
| `extreme_heat_days` | INT | Days with T > 35°C | days | 15 |
| `extreme_cold_days` | INT | Days with T < 0°C | days | 42 |
| `annual_precipitation` | REAL | Total annual precipitation | mm | 857.0 |
| `rainy_days` | INT | Days with precipitation > 1mm | days | 148 |
| `heavy_rain_days` | INT | Days with precipitation > 20mm | days | 28 |
| `annual_wind_max` | REAL | Maximum wind speed | km/h | 42.2 |
| `annual_sunshine_hours` | REAL | Total sunshine hours | hours | 3416 |
| `temp_seasonality` | REAL | Temperature seasonality index | °C SD | 5.92 |
| `climate_health_risk_score` | REAL | Composite climate risk score | 0–10 | 6.4 |
| `std_country` | TEXT | Standardized country name | - | "Australia" |
| `std_year` | INT | Standardized year | - | 2023 |

**Records**: 3,366  
**Temporal Range**: 1990–2023

---

#### 3. `pm25_pollution`
**Description**: Satellite-derived PM2.5 air pollution concentrations.

| Column | Type | Description | Unit | Example |
|--------|------|-------------|------|---------|
| `location_name` | TEXT | Country/territory name | - | "China" |
| `year` | INT | Calendar year | - | 2022 |
| `pm25_population_weighted` | REAL | Population-weighted PM2.5 | μg/m³ | 32.5 |
| `pm25_geographic_mean` | REAL | Area-weighted PM2.5 | μg/m³ | 28.3 |
| `population_coverage` | REAL | Population data coverage | % | 100 |
| `geographic_coverage` | REAL | Geographic area coverage | % | 100 |
| `total_population_millions` | REAL | Total population | millions | 1412.0 |
| `% pop >= 5 ug/m3 [%]` | REAL | Pop. exposed to ≥5 μg/m³ | % | 100.0 |
| `% pop >= 10 ug/m3 [%]` | REAL | Pop. exposed to ≥10 μg/m³ | % | 98.5 |
| `% pop >= 15 ug/m3 [%]` | REAL | Pop. exposed to ≥15 μg/m³ | % | 85.2 |
| `% pop >= 25 ug/m3 [%]` | REAL | Pop. exposed to ≥25 μg/m³ | % | 62.1 |
| `std_country` | TEXT | Standardized country name | - | "China" |
| `std_year` | INT | Standardized year | - | 2022 |

**Records**: 6,318  
**Temporal Range**: 1998–2022

---

#### 4. `world_bank`
**Description**: Socioeconomic indicators from World Bank Development Indicators.

| Column | Type | Description | Unit | Example |
|--------|------|-------------|------|---------|
| `country_code` | TEXT | ISO 3166-1 alpha-3 code | - | "CHN" |
| `country_name` | TEXT | Country name | - | "China" |
| `indicator_code` | TEXT | WDI indicator code | - | "NY.GDP.PCAP.CD" |
| `indicator_name` | TEXT | Indicator description | - | "GDP per capita (current US$)" |
| `year` | INT | Calendar year | - | 2023 |
| `value` | REAL | Indicator value | varies | 12720.5 |
| `data_source` | TEXT | Data source identifier | - | "World Bank API" |
| `download_date` | TEXT | Data retrieval timestamp | ISO 8601 | "2025-07-26" |
| `std_country` | TEXT | Standardized country name | - | "China" |
| `std_year` | INT | Standardized year | - | 2023 |

**Records**: 41,728  
**Temporal Range**: 1990–2023

---

#### 5. `co2_emissions`
**Description**: Per capita CO2 emissions from fossil fuels and industry.

| Column | Type | Description | Unit | Example |
|--------|------|-------------|------|---------|
| `iso3_code` | TEXT | ISO 3166-1 alpha-3 code | - | "USA" |
| `location_name` | TEXT | Country name | - | "United States" |
| `year` | INT | Calendar year | - | 2023 |
| `co2_per_capita` | REAL | CO2 emissions per capita | metric tons | 14.2 |
| `indicator` | TEXT | Indicator name | - | "co2_emissions_per_capita" |
| `unit` | TEXT | Measurement unit | - | "metric_tons_per_capita" |
| `source` | TEXT | Data source | - | "Our World in Data" |
| `std_country` | TEXT | Standardized country name | - | "United States" |
| `std_year` | INT | Standardized year | - | 2023 |

**Records**: 6,989  
**Temporal Range**: 1990–2023

---

#### 6. `who_env`
**Description**: Environmental health indicators from WHO Global Health Observatory.

| Column | Type | Description | Unit | Example |
|--------|------|-------------|------|---------|
| `id` | INT | Record identifier | - | 1 |
| `std_country` | TEXT | Standardized country name | - | "Afghanistan" |
| `std_year` | INT | Calendar year | - | 2023 |
| `indicator_code` | TEXT | WHO indicator code | - | "PHE_HHAIR_POP_CLEAN_FUELS" |
| `indicator_name` | TEXT | Indicator description | - | "Pop. with clean cooking fuels" |
| `numeric_value` | REAL | Indicator value | varies | 12.5 |
| `data_source` | TEXT | Source identifier | - | "WHO_Global_Health_Observatory" |
| `location_name` | TEXT | Location name | - | "Afghanistan" |
| `geographic_level` | TEXT | Geographic aggregation level | - | "country" |

**Records**: 40,661  
**Temporal Range**: 1990–2023

---

#### 7. `gbd_severity`
**Description**: Summary Exposure Values (SEV) for 89 risk factors from GBD.

| Column | Type | Description | Unit | Example |
|--------|------|-------------|------|---------|
| `measure_id` | INT | GBD measure identifier | - | 29 |
| `measure_name` | TEXT | Measure type | - | "Summary exposure value" |
| `location_id` | INT | GBD location identifier | - | 6 |
| `location_name` | TEXT | Country/territory name | - | "China" |
| `sex_id` | INT | Sex identifier | - | 2 |
| `sex_name` | TEXT | Sex category | - | "Female" |
| `age_id` | INT | Age group identifier | - | 22 |
| `age_name` | TEXT | Age group label | - | "15-49 years" |
| `rei_id` | INT | Risk factor identifier | - | 87 |
| `rei_name` | TEXT | Risk factor name | - | "Ambient PM pollution" |
| `metric_id` | INT | Metric identifier | - | 3 |
| `metric_name` | TEXT | Metric type | - | "Rate" |
| `year` | INT | Calendar year | - | 2023 |
| `val` | REAL | Point estimate | 0–100 | 32.5 |
| `upper` | REAL | Upper uncertainty bound | 0–100 | 45.2 |
| `lower` | REAL | Lower uncertainty bound | 0–100 | 22.1 |
| `std_country` | TEXT | Standardized country name | - | "China" |

**Records**: 5,774,068  
**Temporal Range**: 1990–2023

---

#### 8. `country_mapping`
**Description**: Cross-database country name harmonization lookup table.

| Column | Type | Description | Example |
|--------|------|-------------|---------|
| `id` | INT | Record identifier | 1 |
| `pcos_location_name` | TEXT | Name in PCOS/GBD data | "The Bahamas" |
| `pcos_std_country` | TEXT | Standardized country name | "Bahamas" |
| `ppp_country_code` | TEXT | ISO 2-letter code | "BS" |
| `ppp_country_name` | TEXT | World Bank country name | "Bahamas, The" |
| `mapping_method` | TEXT | Harmonization method | "manual" |
| `confidence_score` | REAL | Mapping confidence | 1.0 |
| `iso_code` | TEXT | ISO 3166-1 alpha-3 code | "BHS" |

**Records**: 221

---

## Variable Domains

### Domain 1: Environmental Quality (42 variables)

| Variable | Source | Description |
|----------|--------|-------------|
| `pm25_population_weighted` | PM2.5 Satellite | Population-weighted PM2.5 concentration |
| `co2_per_capita` | OWID | Per capita CO2 emissions |
| `PHE_HHAIR_POP_CLEAN_FUELS` | WHO | Population with clean cooking fuels |
| `PHE_HHAIR_POP_POLLUTING_FUELS` | WHO | Population with polluting fuels |
| `sev_air_pollution` | GBD SEV | Air pollution summary exposure |
| `sev_ambient_particulate_matter` | GBD SEV | Ambient PM pollution exposure |
| `sev_household_air_pollution` | GBD SEV | Household air pollution exposure |
| ... | ... | ... |

### Domain 2: Climatic Factors (22 variables)

| Variable | Source | Description |
|----------|--------|-------------|
| `annual_temp_mean` | ERA5 | Mean annual temperature |
| `extreme_heat_days` | ERA5 | Days exceeding 35°C |
| `extreme_cold_days` | ERA5 | Days below 0°C |
| `annual_precipitation` | ERA5 | Total annual precipitation |
| `temp_seasonality` | ERA5 | Temperature variability |
| `sev_high_temperature` | GBD SEV | High temperature exposure |
| `sev_low_temperature` | GBD SEV | Low temperature exposure |
| ... | ... | ... |

### Domain 3: Socioeconomic Development (28 variables)

| Variable | Source | Description |
|----------|--------|-------------|
| `gdp_per_capita_ppp` | World Bank | GDP per capita (PPP, current int'l $) |
| `urbanization_rate` | World Bank | Urban population percentage |
| `unemployment_rate` | World Bank | Unemployment rate |
| ... | ... | ... |

### Domain 4: Water, Sanitation & Hygiene (15 variables)

| Variable | Source | Description |
|----------|--------|-------------|
| `sev_unsafe_water_source` | GBD SEV | Unsafe water source exposure |
| `sev_unsafe_sanitation` | GBD SEV | Unsafe sanitation exposure |
| `sev_no_access_to_handwashing` | GBD SEV | Lack of handwashing facility |
| ... | ... | ... |

### Domain 5: Occupational Exposures (25 variables)

| Variable | Source | Description |
|----------|--------|-------------|
| `sev_occupational_particulate_matter` | GBD SEV | Occupational PM exposure |
| `sev_occupational_noise` | GBD SEV | Occupational noise exposure |
| `sev_occupational_carcinogens` | GBD SEV | Occupational carcinogen exposure |
| ... | ... | ... |

### Domain 6: Health Risk Factors (76 variables)

| Variable | Source | Description |
|----------|--------|-------------|
| `sev_high_body_mass_index` | GBD SEV | High BMI prevalence |
| `sev_high_fasting_plasma_glucose` | GBD SEV | High fasting glucose prevalence |
| `sev_dietary_risks` | GBD SEV | Dietary risk factor composite |
| ... | ... | ... |

---

## Data Quality

### Completeness Assessment

| Domain | Variables | Completeness |
|--------|-----------|--------------|
| Environmental | 42 | 98.2% |
| Climatic | 22 | 99.8% |
| Socioeconomic | 28 | 97.5% |
| WASH | 15 | 96.8% |
| Occupational | 25 | 99.1% |
| Health Risks | 76 | 99.5% |
| **Overall** | **210** | **99.7%** |

### Missing Data Handling

1. **Temporal interpolation**: Linear interpolation for gaps ≤3 years
2. **Multiple imputation**: MICE with 10 imputations for systematic gaps
3. **Country exclusion**: Countries with <80% data availability excluded

---

## Harmonization Protocol

### Spatial Alignment
- All country names standardized to ISO 3166-1 nomenclature
- `country_mapping` table provides cross-database lookup
- Disputed territories aggregated to primary sovereign state

### Temporal Alignment
- All data standardized to calendar year resolution
- Sub-annual data (ERA5) aggregated to annual means
- `std_year` column ensures consistent temporal keys

### Key Fields for Joining

```sql
-- Standard join pattern across all tables
SELECT *
FROM pcos_complete_with_regions p
JOIN era5_climate c ON p.location_name = c.std_country AND p.year = c.std_year
JOIN pm25_pollution pm ON p.location_name = pm.std_country AND p.year = pm.std_year
JOIN world_bank_ppp_direct wb ON p.location_name = wb.std_country AND p.year = wb.std_year
```

---

## Citation

If you use this dataset, please cite:

> Shi Z, Jin H, Li Y, Cai L. GloHEAD: A Global Health & Environment Aggregated Dataset for reproductive health research (1990–2023). Scientific Data. 2026. [DOI pending]

---

## License

Licensing depends on the upstream data providers (e.g., IHME/GBD, Copernicus/ERA5, World Bank). Do not assume a single blanket license applies to all components. See `DATA_PROVENANCE.md` for source-by-source terms.

---

## Contact

For questions or issues, contact:
- **Corresponding author**: Zhongfeng Shi (shizhongfeng@gdpu.edu.cn)
- **GitHub Issues**: https://github.com/shizhf999/pcos-environmental-inequality-research/issues
