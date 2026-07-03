# GloHEAD: Global Health & Environment Aggregated Dataset

**Licensing**: This repository aggregates multiple upstream sources with different terms; see `docs/DATA_PROVENANCE.md` for source-by-source licensing.
[![DOI](https://img.shields.io/badge/DOI-pending-blue.svg)](#citation)

A harmonized, analysis-ready dataset integrating health burden indicators with environmental, climatic, and socioeconomic factors from **1990 to 2023**.

- **Spatial coverage (GBD reference set)**: 204 GBD countries/territories for GBD-derived completeness reporting.
- **Spatial coverage (standardized release set)**: 201 standardized countries/territories derived from 216 raw GBD location labels for cross-source joins (see `docs/COUNTRY_COVERAGE.md`).

---

## 📊 Dataset Overview

| Metric | Value |
|--------|-------|
| Countries/Territories | See `docs/COUNTRY_COVERAGE.md` and `docs/TECHNICAL_VALIDATION.md` |
| Temporal Coverage | 1990–2023 |
| Primary Data Sources | 7 international databases |
| Data Completeness | See `docs/TECHNICAL_VALIDATION.md` (auto-generated) |

### Data Sources Integrated

1. **Global Burden of Disease (GBD) 2023** — PCOS prevalence, DALYs, incidence
2. **ERA5 Climate Reanalysis** — Temperature, precipitation, extreme weather
3. **World Bank WDI** — GDP, urbanization, demographics
4. **WHO Global Health Observatory** — Air quality, WASH indicators
5. **Satellite PM2.5 Data** — Fine particulate matter concentrations
6. **Our World in Data** — CO2 emissions per capita
7. **GBD Summary Exposure Values** — 89 health risk factors

---

## 🚀 Quick Start

### Prerequisites

```bash
# Python 3.10+
pip install -r requirements.txt
```

Or with conda:

```bash
conda env create -f environment.yml
conda activate glohead
```

### One-command validation + release artifacts

```bash
python code/pipeline/run_all.py
```

This command regenerates (from the current SQLite DB):
- `docs/COUNTRY_COVERAGE.md`
- `docs/TECHNICAL_VALIDATION.md` and `docs/validation_report.json`
- Supplementary tables S1–S3 under `manuscript/supplements/`
- Figures 1–4 under `manuscript/figures/`
- Supplementary Figure S1 (ER diagram) under `manuscript/supplements/`
- `data/CHECKSUMS_SHA256.txt`
- `submission_bundle/GloHEAD_ScientificData_YYYYMMDD.zip`

### Load the Dataset

```python
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect('data/glohead_v1.0.db')

# Load PCOS outcome data
pcos = pd.read_sql_query("""
    SELECT location_name, year, val AS pcos_prevalence
    FROM pcos_complete_with_regions
    WHERE measure_name = 'Prevalence'
      AND age_name = 'Age-standardized'
      AND metric_name = 'Rate'
      AND sex_name = 'Female'
""", conn)

pm25 = pd.read_sql_query("""
  SELECT location_name, year, pm25_population_weighted
  FROM pm25_pollution
""", conn)

# Join datasets (note: this join uses raw names; for robust joins across sources,
# prefer std_country/std_year via the country_mapping table)
merged = pcos.merge(
  pm25,
  on=['location_name', 'year'],
  how='left'
)

print(f"Merged dataset: {len(merged)} country-years")
```

---

## 📁 Repository Structure

```
SCIENTIFIC_DATA_GloHEAD/
│
├── manuscript/                    # Scientific Data submission materials
│   ├── GloHEAD_Data_Descriptor.md # Main manuscript
│   ├── figures/                   # Publication figures
│   └── supplements/               # Supplementary materials (S1–S3, Fig S1)
│
├── data/                          # Data files
│   ├── glohead_v1.0.db           # SQLite database (main)
│   ├── exports/                   # CSV exports by table
│   └── CHECKSUMS_SHA256.txt       # File integrity verification
│
├── code/                          # Analysis code
│   ├── collection/               # Data collection scripts
│   ├── harmonization/            # Data cleaning & alignment
│   ├── validation/               # Technical validation
│   └── visualization/            # Figure generation

├── notebooks/                      # Example analysis notebook(s)
│   └── example_analysis.ipynb

├── submission_bundle/              # Auto-generated submission folder + zip
│   └── GloHEAD_ScientificData_YYYYMMDD.zip
│
├── docs/                          # Documentation
│   ├── DATA_DICTIONARY.md        # Complete variable definitions
│   ├── DATA_PROVENANCE.md        # Source tracking & licenses
│   └── TECHNICAL_VALIDATION.md   # Validation methodology
│
└── README.md                      # This file
```

---

## 📋 Database Schema

### Core Tables

Core tables are listed below; row counts and completeness are reported in `docs/TECHNICAL_VALIDATION.md`.

| Table | Description |
|-------|-------------|
| `pcos_complete_with_regions` | PCOS burden estimates (GBD 2023) |
| `gbd_severity` | Risk factor exposure values (SEV; 89 risk factors) |
| `era5_climate` | Climate indicators |
| `pm25_pollution` | Air pollution concentrations |
| `world_bank` | Socioeconomic indicators (WDI) |
| `co2_emissions` | Per capita CO2 emissions |
| `who_env` | WHO environmental health indicators |
| `country_mapping` | Cross-database harmonization lookup |

### Variable Coverage

Variable definitions and provenance are in:
- `docs/DATA_DICTIONARY.md`
- `manuscript/supplements/supplementary_table_s1_data_dictionary.csv` (auto-generated)

---

## Technical Validation

### Completeness

- Summary metrics are in `docs/TECHNICAL_VALIDATION.md` (auto-generated).
- Missingness handling depends on the downstream analysis; see `docs/DATA_PROVENANCE.md` and project scripts.

### Reproducible validation

Run:

```bash
python code/validation/run_technical_validation.py
```

or the full pipeline:

```bash
python code/pipeline/run_all.py
```

---

## 📖 Usage Examples

See `notebooks/example_analysis.ipynb` for a runnable end-to-end example.

---

## 📜 Citation

If you use GloHEAD in your research, please cite:

```bibtex
@article{shi2026glohead,
  title={GloHEAD: A Global Health \& Environment Aggregated Dataset for Reproductive Health Research (1990--2023)},
  author={Shi, Zhongfeng and Jin, Hongfei and Li, Yong and Cai, Linlin},
  journal={Scientific Data},
  year={2026},
  note={Dataset DOI to be added upon acceptance}
}
```

### Original Data Sources

Please also cite the original data providers:
- GBD 2023: https://vizhub.healthdata.org/gbd-results/
- ERA5: Hersbach et al. (2020) doi:10.1002/qj.3803
- World Bank WDI: https://databank.worldbank.org/
- WHO GHO: https://www.who.int/data/gho
- PM2.5: van Donkelaar et al. (2021) doi:10.1021/acs.est.1c05309

---

## License

Licensing depends on the upstream data providers (some components may be non-commercial or have specific attribution/redistribution requirements). See `docs/DATA_PROVENANCE.md` for source-by-source terms.

---

## 🤝 Contributing

We welcome contributions via issues and PRs.

### Reporting Issues

Found an error or have a suggestion? Please open an issue:
https://github.com/shizhf999/glohead-dataset/issues

---

## 📬 Contact

**Corresponding Author**: Zhongfeng Shi  
**Email**: shizhongfeng@gdpu.edu.cn  
**Affiliation**: Guangdong Pharmaceutical University, Guangzhou, China

---

*Last updated: 2026-01-14*
