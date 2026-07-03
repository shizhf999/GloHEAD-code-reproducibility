# Licensing and Redistribution Guide (GloHEAD v1.0)

GloHEAD is an **integrated** dataset built from multiple upstream sources with heterogeneous licensing terms. Users and redistributors must comply with **each upstream license/terms**.

This document provides practical guidance for reuse and redistribution.

---

## 1. License Summary by Component

| Component | Tables | License | Commercial Use | Key Restrictions |
|-----------|--------|---------|----------------|------------------|
| **GBD Health Outcomes** | `pcos_complete_with_regions` | CC BY-NC 4.0 | ❌ Non-commercial only | Attribution required; IHME citation |
| **GBD Risk Factors** | `gbd_severity` | CC BY-NC 4.0 | ❌ Non-commercial only | Attribution required; IHME citation |
| **Climate Data** | `era5_climate` | Copernicus License | ✅ Yes | Attribution required |
| **Air Pollution** | `pm25_pollution` | Open Access | ✅ Yes | Citation required |
| **Socioeconomic** | `world_bank` | CC BY 4.0 | ✅ Yes | Attribution required |
| **Emissions** | `co2_emissions` | CC BY 4.0 | ✅ Yes | Attribution required |
| **Environmental Health** | `who_env` | Open Access | ✅ Yes | Attribution required |
| **Harmonization Tables** | `country_mapping` | CC BY 4.0 | ✅ Yes | Part of GloHEAD contribution |
| **Code Repository** | All scripts | MIT License | ✅ Yes | Attribution required |

---

## 2. Integrated Database Implications

Because the SQLite database file (`glohead_v1.0.db`) contains **GBD-derived content under CC BY-NC 4.0**, the entire integrated database inherits non-commercial restrictions when distributed as a single file.

### Options for Users

**Option A: Use integrated database for non-commercial research**
- Simply use `glohead_v1.0.db` as provided
- Cite Data Descriptor and upstream sources
- Respect CC BY-NC 4.0 terms

**Option B: Use only open-licensed components**
- Extract tables without GBD content (era5_climate, pm25_pollution, world_bank, co2_emissions, who_env, country_mapping)
- These can be used commercially under CC BY 4.0 terms
- See `data/exports/` for pre-extracted CSV files

**Option C: Rebuild with user-obtained GBD data**
- Run build scripts in `code/collection/`
- Obtain GBD data directly from IHME (accepting their terms)
- Resulting database is under user's direct agreement with IHME

---

## 3. Upstream Sources and Licenses

### IHME / GBD (CC BY-NC 4.0)
- **URL**: https://vizhub.healthdata.org/gbd-results/
- **Terms**: https://www.healthdata.org/data-tools-practices/data-practices/ihme-free-charge-non-commercial-user-agreement
- **Required citation**: "Global Burden of Disease Collaborative Network. Global Burden of Disease Study 2023 Results. Seattle: Institute for Health Metrics and Evaluation (IHME), 2025."

### ERA5 / Copernicus
- **URL**: https://cds.climate.copernicus.eu/
- **Terms**: https://cds.climate.copernicus.eu/cdsapp#!/terms/licence-to-use-copernicus-products
- **Key points**: Free for research; attribution required; specific redistribution terms apply

### World Bank WDI (CC BY 4.0)
- **URL**: https://databank.worldbank.org/source/world-development-indicators
- **Attribution**: "World Bank World Development Indicators"

### WHO GHO (Open Access)
- **URL**: https://www.who.int/data/gho
- **Terms**: Open access with attribution; some indicators may have additional terms

### PM2.5 / van Donkelaar et al. (Open Access)
- **URL**: https://sites.wustl.edu/acag/datasets/
- **Citation**: van Donkelaar A, et al. Environ Sci Technol. 2021;55:15287-300.

### Our World in Data CO2 (CC BY 4.0)
- **URL**: https://github.com/owid/co2-data
- **Attribution**: "Our World in Data based on Global Carbon Project"

---

## 4. Attribution and Citation Requirements

### Minimum Citation Requirements

When using GloHEAD, all publications must:

1. **Cite the GloHEAD Data Descriptor** (once published):
   > Shi Z, Jin H, Li Y, Cai L. A harmonized global health and environment dataset for reproductive health research, 1990–2023. Sci Data. 2026;XX:XXX.

2. **Cite IHME/GBD** (if using health outcomes or SEVs):
   > Global Burden of Disease Collaborative Network. Global Burden of Disease Study 2023 Results. Seattle: IHME, 2025.

3. **Cite PM2.5 source** (if using air pollution data):
   > van Donkelaar A, et al. Monthly global estimates of fine particulate matter and their uncertainty. Environ Sci Technol. 2021;55:15287-300.

4. **Acknowledge other sources** as appropriate (ERA5, World Bank, WHO, Our World in Data)

---

## 5. Redistribution Guidelines

### Permitted
- Academic/research redistribution of the integrated database with proper attribution
- Redistribution of code under MIT terms
- Redistribution of open-licensed table extracts under CC BY 4.0

### Not Permitted
- Commercial redistribution of integrated database containing GBD content
- Redistribution without required citations
- Removal of license/attribution notices

### Recommended
- Include this LICENSING_AND_REDISTRIBUTION.md file with any redistribution
- Direct users to original upstream sources for their own compliance
- Provide build scripts rather than redistributing restricted data

---

## 6. Contact

For licensing questions: shizhongfeng@gdpu.edu.cn

**Disclaimer**: This document is a best-effort summary for research communication and does not constitute legal advice. Users should consult original license terms for authoritative guidance.
