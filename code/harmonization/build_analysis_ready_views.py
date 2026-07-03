#!/usr/bin/env python3
"""Create standardized analysis-ready SQLite views and audit panel joinability."""

from __future__ import annotations

from common import DOCS_DIR, SUPP_DIR, connect_db, metric_row, write_csv, write_json, write_metric_markdown


SQL_OUT = DOCS_DIR / "analysis_ready_views.sql"
CSV_OUT = SUPP_DIR / "supplementary_table_s6d_analysis_ready_views.csv"
JSON_OUT = DOCS_DIR / "analysis_ready_views_audit.json"
MD_OUT = DOCS_DIR / "ANALYSIS_READY_VIEWS_AUDIT.md"


VIEW_SQL = """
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
""".strip()


def create_views() -> None:
    with connect_db() as con:
        con.executescript(VIEW_SQL)
        con.commit()
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    SQL_OUT.write_text(VIEW_SQL + "\n", encoding="utf-8")


def build_metrics() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    with connect_db() as con:
        pcos_denominator = con.execute(
            """
            SELECT COUNT(DISTINCT std_country)
            FROM vw_pcos_std
            WHERE measure_name = 'Prevalence'
              AND age_name = 'Age-standardized'
              AND sex_name = 'Female'
              AND metric_name = 'Rate'
            """
        ).fetchone()[0]
        source_queries = {
            "GBD risk-factor SEVs": "SELECT COUNT(DISTINCT std_country) FROM vw_gbd_sev_std WHERE std_country IS NOT NULL",
            "World Bank WDI": "SELECT COUNT(DISTINCT harmonized_country) FROM vw_world_bank_std WHERE harmonized_country IS NOT NULL",
            "WHO GHO": "SELECT COUNT(DISTINCT harmonized_country) FROM vw_who_env_std WHERE harmonized_country IS NOT NULL",
            "ERA5 climate": "SELECT COUNT(DISTINCT harmonized_country) FROM vw_era5_climate_std WHERE harmonized_country IS NOT NULL",
            "PM2.5": "SELECT COUNT(DISTINCT harmonized_country) FROM vw_pm25_std WHERE harmonized_country IS NOT NULL",
            "CO2 emissions": "SELECT COUNT(DISTINCT harmonized_country) FROM vw_co2_std WHERE harmonized_country IS NOT NULL",
        }
        intersect_queries = {
            "GBD risk-factor SEVs": "SELECT COUNT(DISTINCT p.std_country) FROM vw_pcos_std p JOIN vw_gbd_sev_std s ON p.std_country = s.std_country WHERE p.measure_name='Prevalence' AND p.age_name='Age-standardized' AND p.sex_name='Female' AND p.metric_name='Rate'",
            "World Bank WDI": "SELECT COUNT(DISTINCT p.std_country) FROM vw_pcos_std p JOIN vw_world_bank_std w ON p.std_country = w.harmonized_country WHERE p.measure_name='Prevalence' AND p.age_name='Age-standardized' AND p.sex_name='Female' AND p.metric_name='Rate'",
            "WHO GHO": "SELECT COUNT(DISTINCT p.std_country) FROM vw_pcos_std p JOIN vw_who_env_std w ON p.std_country = w.harmonized_country WHERE p.measure_name='Prevalence' AND p.age_name='Age-standardized' AND p.sex_name='Female' AND p.metric_name='Rate'",
            "ERA5 climate": "SELECT COUNT(DISTINCT p.std_country) FROM vw_pcos_std p JOIN vw_era5_climate_std e ON p.std_country = e.harmonized_country WHERE p.measure_name='Prevalence' AND p.age_name='Age-standardized' AND p.sex_name='Female' AND p.metric_name='Rate'",
            "PM2.5": "SELECT COUNT(DISTINCT p.std_country) FROM vw_pcos_std p JOIN vw_pm25_std pm ON p.std_country = pm.harmonized_country WHERE p.measure_name='Prevalence' AND p.age_name='Age-standardized' AND p.sex_name='Female' AND p.metric_name='Rate'",
            "CO2 emissions": "SELECT COUNT(DISTINCT p.std_country) FROM vw_pcos_std p JOIN vw_co2_std c ON p.std_country = c.harmonized_country WHERE p.measure_name='Prevalence' AND p.age_name='Age-standardized' AND p.sex_name='Female' AND p.metric_name='Rate'",
        }
        for source, query in intersect_queries.items():
            value = int(con.execute(query).fetchone()[0] or 0)
            source_locations = int(con.execute(source_queries[source]).fetchone()[0] or 0)
            rows.append(metric_row("standardized_view_joinability", source, "pcos_standardized_locations_intersect_source_view", value, int(pcos_denominator), round(100 * value / int(pcos_denominator), 2), f"source_view_locations={source_locations}"))

        panel_queries = {
            "pcos_plus_wdi_pm25_climate_co2_2019_standardized": """
                SELECT COUNT(DISTINCT p.std_country)
                FROM vw_pcos_std p
                JOIN vw_world_bank_std w ON p.std_country = w.harmonized_country AND p.year = w.year
                JOIN vw_pm25_std pm ON p.std_country = pm.harmonized_country AND p.year = pm.year
                JOIN vw_era5_climate_std e ON p.std_country = e.harmonized_country AND p.year = e.year
                JOIN vw_co2_std c ON p.std_country = c.harmonized_country AND p.year = c.year
                WHERE p.measure_name='Prevalence'
                  AND p.age_name='Age-standardized'
                  AND p.sex_name='Female'
                  AND p.metric_name='Rate'
                  AND p.year=2019
                  AND w.indicator_code='NY.GDP.PCAP.CD'
            """,
            "pcos_plus_wdi_pm25_climate_co2_panel_1998_2023_standardized": """
                SELECT COUNT(DISTINCT p.std_country || '|' || p.year)
                FROM vw_pcos_std p
                JOIN vw_world_bank_std w ON p.std_country = w.harmonized_country AND p.year = w.year
                JOIN vw_pm25_std pm ON p.std_country = pm.harmonized_country AND p.year = pm.year
                JOIN vw_era5_climate_std e ON p.std_country = e.harmonized_country AND p.year = e.year
                JOIN vw_co2_std c ON p.std_country = c.harmonized_country AND p.year = c.year
                WHERE p.measure_name='Prevalence'
                  AND p.age_name='Age-standardized'
                  AND p.sex_name='Female'
                  AND p.metric_name='Rate'
                  AND p.year BETWEEN 1998 AND 2023
                  AND w.indicator_code='NY.GDP.PCAP.CD'
            """,
        }
        for metric, query in panel_queries.items():
            rows.append(metric_row("standardized_analytic_panel", "multi-source panels", metric, int(con.execute(query).fetchone()[0] or 0), note="Uses analysis-ready standardized views"))
    return rows


def main() -> None:
    create_views()
    rows = build_metrics()
    write_csv(CSV_OUT, rows)
    write_json(JSON_OUT, {"sql": str(SQL_OUT.relative_to(SQL_OUT.parents[1])), "metrics": rows})
    write_metric_markdown(MD_OUT, "Analysis-Ready Views Audit", rows, "This report quantifies standardized-view joinability after creating reusable SQLite views.")
    print("SUCCESS")
    print(f"- {SQL_OUT}")
    print(f"- {MD_OUT}")
    print(f"- {JSON_OUT}")
    print(f"- {CSV_OUT}")


if __name__ == "__main__":
    main()