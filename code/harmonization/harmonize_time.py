#!/usr/bin/env python3
"""Audit temporal harmonization and source location-year coverage."""

from __future__ import annotations

from common import DOCS_DIR, SOURCES, SUPP_DIR, connect_db, metric_row, pick_column, table_columns, write_csv, write_json, write_metric_markdown


CSV_OUT = SUPP_DIR / "supplementary_table_s6b_temporal_harmonization.csv"
JSON_OUT = DOCS_DIR / "temporal_harmonization_audit.json"
MD_OUT = DOCS_DIR / "TEMPORAL_HARMONIZATION_AUDIT.md"


def build_metrics() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    with connect_db() as con:
        for spec in SOURCES:
            cols = table_columns(con, spec.table)
            loc_col = pick_column(cols, spec.std_location_candidates) or pick_column(cols, spec.raw_location_candidates)
            year_col = pick_column(cols, spec.year_candidates)
            if loc_col is None or year_col is None:
                continue
            n_locations, min_year, max_year, observed_cells = con.execute(
                f"""
                SELECT COUNT(DISTINCT {loc_col}) AS n_locations,
                       MIN({year_col}) AS min_year,
                       MAX({year_col}) AS max_year,
                       COUNT(DISTINCT {loc_col} || '|' || {year_col}) AS observed_cells
                FROM {spec.table}
                WHERE {loc_col} IS NOT NULL AND {year_col} IS NOT NULL
                """
            ).fetchone()
            if n_locations and min_year is not None and max_year is not None:
                expected_cells = int(n_locations) * (int(max_year) - int(min_year) + 1)
                percent = round(100 * int(observed_cells) / expected_cells, 2) if expected_cells else None
                note = f"years={int(min_year)}-{int(max_year)}; loc_col={loc_col}; year_col={year_col}"
            else:
                expected_cells = None
                percent = None
                note = f"loc_col={loc_col}; year_col={year_col}"
            rows.append(metric_row("temporal_alignment_coverage", spec.label, "observed_location_year_cells", int(observed_cells or 0), expected_cells, percent, note))
    return rows


def main() -> None:
    rows = build_metrics()
    write_csv(CSV_OUT, rows)
    write_json(JSON_OUT, {"metrics": rows})
    write_metric_markdown(MD_OUT, "Temporal Harmonization Audit", rows, "This report quantifies source-specific location-year coverage after annual temporal alignment.")
    print("SUCCESS")
    print(f"- {MD_OUT}")
    print(f"- {JSON_OUT}")
    print(f"- {CSV_OUT}")


if __name__ == "__main__":
    main()