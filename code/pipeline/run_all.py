#!/usr/bin/env python3
"""One-command reproducible pipeline.

Runs:
1) Country coverage export
2) Technical validation (writes docs/TECHNICAL_VALIDATION.md + docs/validation_report.json)
3) Submission supplementary tables export (writes manuscript/supplements/*.csv)
4) Figures 1–4 generation (writes manuscript/figures/*)
5) SHA256 checksum generation (writes data/CHECKSUMS_SHA256.txt)
6) Submission bundle build (folder + zip under submission_bundle/)

Usage:
    python code/pipeline/run_all.py
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]


def run_step(args: list[str], name: str) -> None:
    print(f"\n=== {name} ===")
    proc = subprocess.run(args, cwd=str(REPO_ROOT))
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)


def main() -> None:
    py = sys.executable

    run_step(
        [py, "code/release/generate_country_coverage.py"],
        "Export country coverage artifacts",
    )
    run_step(
        [py, "code/validation/run_technical_validation.py"],
        "Run technical validation",
    )
    run_step(
        [py, "code/harmonization/generate_harmonization_audit.py"],
        "Generate harmonization method audit",
    )
    run_step(
        [py, "code/release/export_supplementary_tables.py"],
        "Export submission supplementary tables (S1–S3)",
    )
    run_step(
        [py, "code/release/export_data_provenance_table.py"],
        "Export Supplementary Table S4 (data provenance and estimation methods)",
    )
    run_step(
        [py, "code/visualization/generate_figures_data_descriptor.py"],
        "Generate Data Descriptor figures (Figure 1–4)",
    )
    run_step(
        [py, "code/visualization/generate_er_diagram.py"],
        "Generate Supplementary Figure S1 (ER diagram)",
    )
    run_step(
        [py, "code/release/generate_checksums.py"],
        "Generate SHA256 checksums",
    )
    run_step(
        [py, "code/release/build_submission_bundle.py"],
        "Build submission bundle (folder + zip)",
    )

    print("\nDONE")
    print("- docs/TECHNICAL_VALIDATION.md")
    print("- docs/validation_report.json")
    print("- docs/HARMONIZATION_AUDIT.md")
    print("- docs/harmonization_audit.json")
    print("- docs/LOCATION_HARMONIZATION_AUDIT.md")
    print("- docs/TEMPORAL_HARMONIZATION_AUDIT.md")
    print("- docs/PROVENANCE_FIELD_AUDIT.md")
    print("- docs/ANALYSIS_READY_VIEWS_AUDIT.md")
    print("- docs/HARMONIZATION_READINESS_INDEX.md")
    print("- docs/analysis_ready_views.sql")
    print("- docs/COUNTRY_COVERAGE.md")
    print("- data/release_countries_std.csv")
    print("- data/release_country_aliases.csv")
    print("- data/CHECKSUMS_SHA256.txt")
    print("- manuscript/supplements/supplementary_table_s1_data_dictionary.csv")
    print("- manuscript/supplements/supplementary_table_s2_country_mapping_aliases.csv")
    print("- manuscript/supplements/supplementary_table_s2_country_mapping_standardized.csv")
    print("- manuscript/supplements/supplementary_table_s3_completeness_matrix.csv")
    print("- manuscript/supplements/supplementary_table_s4_data_provenance.csv")
    print("- manuscript/supplements/supplementary_table_s6_harmonization_audit.csv")
    print("- manuscript/supplements/supplementary_table_s6a_location_harmonization.csv")
    print("- manuscript/supplements/supplementary_table_s6b_temporal_harmonization.csv")
    print("- manuscript/supplements/supplementary_table_s6c_provenance_fields.csv")
    print("- manuscript/supplements/supplementary_table_s6d_analysis_ready_views.csv")
    print("- manuscript/supplements/supplementary_table_s6e_harmonization_readiness_index.csv")
    print("- manuscript/figures/figure1_workflow.(png|tiff)")
    print("- manuscript/figures/figure2_spatial_coverage.(png|tiff)")
    print("- manuscript/figures/figure3_temporal_heatmap.(png|tiff)")
    print("- manuscript/figures/figure4_associations.(png|tiff)")
    print("- manuscript/supplements/supplementary_figure_s1_er_diagram.(png|tiff)")
    print("- notebooks/example_analysis.ipynb")
    print("- submission_bundle/GloHEAD_ScientificData_YYYYMMDD.zip")


if __name__ == "__main__":
    main()
