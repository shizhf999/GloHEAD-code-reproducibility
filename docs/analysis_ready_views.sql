CREATE VIEW IF NOT EXISTS vw_pcos_std AS
SELECT p.*, m.pcos_std_country AS std_country, m.iso_code AS iso3
FROM pcos_complete_with_regions p
JOIN country_mapping m ON p.location_name = m.pcos_location_name;

CREATE VIEW IF NOT EXISTS vw_gbd_sev_std AS
SELECT s.*, COALESCE(m.pcos_std_country, s.location_name) AS std_country, m.iso_code AS iso3
FROM gbd_severity s
LEFT JOIN country_mapping m ON s.location_name = m.pcos_location_name;

CREATE VIEW IF NOT EXISTS vw_world_bank_std AS
SELECT w.*, w.std_country AS harmonized_country
FROM world_bank w;

CREATE VIEW IF NOT EXISTS vw_who_env_std AS
SELECT w.*, w.std_country AS harmonized_country
FROM who_env w;

CREATE VIEW IF NOT EXISTS vw_era5_climate_std AS
SELECT e.*, COALESCE(m.pcos_std_country, e.country) AS harmonized_country, m.iso_code AS iso3
FROM era5_climate e
LEFT JOIN country_mapping m ON e.country = m.pcos_location_name;

CREATE VIEW IF NOT EXISTS vw_pm25_std AS
SELECT p.*, COALESCE(m.pcos_std_country, p.location_name) AS harmonized_country, m.iso_code AS iso3
FROM pm25_pollution p
LEFT JOIN country_mapping m ON p.location_name = m.pcos_location_name;

CREATE VIEW IF NOT EXISTS vw_co2_std AS
SELECT c.*, c.std_country AS harmonized_country
FROM co2_emissions c;
