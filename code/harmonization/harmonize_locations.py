#!/usr/bin/env python3
"""Audit location harmonization and source joinability."""

from __future__ import annotations

import sqlite3

from common import DOCS_DIR, SOURCES, SUPP_DIR, connect_db, fetch_set, metric_row, pcos_release_sets, pick_column, table_columns, write_csv, write_json, write_metric_markdown


CSV_OUT = SUPP_DIR / "supplementary_table_s6a_location_harmonization.csv"
JSON_OUT = DOCS_DIR / "location_harmonization_audit.json"
MD_OUT = DOCS_DIR / "LOCATION_HARMONIZATION_AUDIT.md"


def mapped_source_locations(con: sqlite3.Connection, table: str, raw_col: str) -> set[str]:
    rows = con.execute(
        f"""
        SELECT DISTINCT COALESCE(m.pcos_std_country, s.{raw_col}) AS std_like_location
        FROM {table} s
        LEFT JOIN country_mapping m
            ON s.{raw_col} = m.pcos_location_name
        WHERE s.{raw_col} IS NOT NULL
        """
    ).fetchall()
    return {str(row[0]) for row in rows if row[0] is not None}


def build_metrics(con: sqlite3.Connection) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for method, n_aliases, confidence in con.execute(
        """
        SELECT COALESCE(mapping_method, 'missing') AS mapping_method,
               COUNT(*) AS n_aliases,
               ROUND(AVG(COALESCE(confidence_score, 0)), 4) AS mean_confidence
        FROM country_mapping
        GROUP BY COALESCE(mapping_method, 'missing')
        ORDER BY n_aliases DESC, mapping_method
        """
    ):
        rows.append(metric_row("location_mapping_method", "country_mapping", str(method), int(n_aliases), note=f"mean_confidence={confidence}"))

    pcos_raw, pcos_std = pcos_release_sets(con)
    for spec in SOURCES:
        if spec.table == "pcos_complete_with_regions":
            continue
        cols = table_columns(con, spec.table)
        raw_col = pick_column(cols, spec.raw_location_candidates)
        std_col = pick_column(cols, spec.std_location_candidates)
        if raw_col is None:
            continue
        source_raw = fetch_set(con, f"SELECT DISTINCT {raw_col} FROM {spec.table} WHERE {raw_col} IS NOT NULL")
        naive_n = len(pcos_raw & source_raw)
        rows.append(metric_row("naive_name_joinability", spec.label, "release_raw_labels_intersect_source_raw_locations", naive_n, len(pcos_raw), round(100 * naive_n / len(pcos_raw), 2), f"source_raw_locations={len(source_raw)}; raw_col={raw_col}"))

        if std_col:
            source_std = fetch_set(con, f"SELECT DISTINCT {std_col} FROM {spec.table} WHERE {std_col} IS NOT NULL")
        else:
            source_std = mapped_source_locations(con, spec.table, raw_col)
        mapped_n = len(pcos_std & source_std)
        rows.append(metric_row("mapping_layer_joinability", spec.label, "release_standardized_locations_intersect_source_standardized_locations", mapped_n, len(pcos_std), round(100 * mapped_n / len(pcos_std), 2), f"source_standardized_like_locations={len(source_std)}; std_col={std_col or 'country_mapping_fallback'}"))
    return rows


def main() -> None:
    with connect_db() as con:
        rows = build_metrics(con)
    write_csv(CSV_OUT, rows)
    write_json(JSON_OUT, {"metrics": rows})
    write_metric_markdown(MD_OUT, "Location Harmonization Audit", rows, "This report quantifies location mapping methods and source joinability.")
    print("SUCCESS")
    print(f"- {MD_OUT}")
    print(f"- {JSON_OUT}")
    print(f"- {CSV_OUT}")


if __name__ == "__main__":
    main()