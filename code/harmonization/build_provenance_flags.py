#!/usr/bin/env python3
"""Audit table-level provenance field availability."""

from __future__ import annotations

from common import DOCS_DIR, SOURCES, SUPP_DIR, connect_db, metric_row, table_columns, write_csv, write_json, write_metric_markdown


CSV_OUT = SUPP_DIR / "supplementary_table_s6c_provenance_fields.csv"
JSON_OUT = DOCS_DIR / "provenance_field_audit.json"
MD_OUT = DOCS_DIR / "PROVENANCE_FIELD_AUDIT.md"


def build_metrics() -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    with connect_db() as con:
        for spec in SOURCES:
            cols = table_columns(con, spec.table)
            fields = [field for field in spec.provenance_fields if field in cols]
            denominator = len(spec.provenance_fields)
            rows.append(metric_row("provenance_field_availability", spec.label, "available_expected_provenance_fields", len(fields), denominator, round(100 * len(fields) / denominator, 2) if denominator else None, ";".join(fields) if fields else "no table-level provenance fields expected or found"))
    return rows


def main() -> None:
    rows = build_metrics()
    write_csv(CSV_OUT, rows)
    write_json(JSON_OUT, {"metrics": rows})
    write_metric_markdown(MD_OUT, "Provenance Field Audit", rows, "This report quantifies source-level provenance metadata availability in the harmonized tables.")
    print("SUCCESS")
    print(f"- {MD_OUT}")
    print(f"- {JSON_OUT}")
    print(f"- {CSV_OUT}")


if __name__ == "__main__":
    main()