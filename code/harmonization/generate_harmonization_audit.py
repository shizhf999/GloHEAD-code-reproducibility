#!/usr/bin/env python3
"""Run all modular harmonization audits and build the combined S6 table."""

from __future__ import annotations

from common import DOCS_DIR, SUPP_DIR, connect_db, write_csv, write_json, write_metric_markdown
from harmonize_locations import build_metrics as build_location_metrics
from harmonize_time import build_metrics as build_temporal_metrics
from build_provenance_flags import build_metrics as build_provenance_metrics
from build_analysis_ready_views import create_views, build_metrics as build_view_metrics
from build_harmonization_readiness_index import build_index_rows, rows_as_metric_rows


CSV_OUT = SUPP_DIR / "supplementary_table_s6_harmonization_audit.csv"
JSON_OUT = DOCS_DIR / "harmonization_audit.json"
MD_OUT = DOCS_DIR / "HARMONIZATION_AUDIT.md"


def build_all_metrics() -> list[dict[str, object]]:
    create_views()
    rows: list[dict[str, object]] = []
    with connect_db() as con:
        rows.extend(build_location_metrics(con))
    rows.extend(build_temporal_metrics())
    rows.extend(build_provenance_metrics())
    rows.extend(build_view_metrics())
    rows.extend(rows_as_metric_rows(build_index_rows()))
    return rows


def main() -> None:
    rows = build_all_metrics()
    write_csv(CSV_OUT, rows)
    write_json(JSON_OUT, {"metrics": rows})
    write_metric_markdown(
        MD_OUT,
        "Harmonization Method Audit",
        rows,
        "This report combines the modular location, temporal, provenance, analysis-ready view, and harmonization-readiness index audits for the PHM submission.",
    )
    print("SUCCESS")
    print(f"- {MD_OUT}")
    print(f"- {JSON_OUT}")
    print(f"- {CSV_OUT}")


if __name__ == "__main__":
    main()
