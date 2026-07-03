#!/usr/bin/env python3
"""Build a source-level Harmonization Readiness Index for PHM."""

from __future__ import annotations

from common import DOCS_DIR, SUPP_DIR, metric_row, write_csv, write_json, write_metric_markdown
from harmonize_time import build_metrics as build_temporal_metrics
from build_provenance_flags import build_metrics as build_provenance_metrics
from build_analysis_ready_views import create_views, build_metrics as build_view_metrics


CSV_OUT = SUPP_DIR / "supplementary_table_s6e_harmonization_readiness_index.csv"
JSON_OUT = DOCS_DIR / "harmonization_readiness_index.json"
MD_OUT = DOCS_DIR / "HARMONIZATION_READINESS_INDEX.md"

# Component order used for both the equal-weight index and the sensitivity check.
COMPONENTS = (
    "standardized_view_joinability",
    "temporal_alignment_coverage",
    "provenance_field_availability",
)
# Default index uses equal weights. The alternative scheme up-weights
# cross-source joinability, which is the component most relevant to linked
# population-health analysis, to test whether readiness categories are stable.
EQUAL_WEIGHTS = {name: 1 / len(COMPONENTS) for name in COMPONENTS}
ALT_WEIGHTS = {
    "standardized_view_joinability": 0.50,
    "temporal_alignment_coverage": 0.30,
    "provenance_field_availability": 0.20,
}


def categorize(score: float | None) -> str:
    if score is None:
        return "insufficient components"
    if score >= 95:
        return "high"
    if score >= 85:
        return "moderate"
    return "needs attention"


def weighted_score(components: dict[str, float | None], weights: dict[str, float]) -> float | None:
    # Require all components before scoring so sources with different available
    # components are never compared on an unequal basis.
    if any(components[name] is None for name in COMPONENTS):
        return None
    total = sum(components[name] * weights[name] for name in COMPONENTS)
    return round(total, 2)


def source_score_map(rows: list[dict[str, object]], group: str) -> dict[str, float | None]:
    out: dict[str, float | None] = {}
    for row in rows:
        if row.get("metric_group") != group:
            continue
        source = str(row.get("source"))
        percent = row.get("percent")
        if percent in (None, ""):
            out[source] = None
        else:
            out[source] = float(percent)
    return out


def build_index_rows() -> list[dict[str, object]]:
    create_views()
    view_scores = source_score_map(build_view_metrics(), "standardized_view_joinability")
    temporal_scores = source_score_map(build_temporal_metrics(), "temporal_alignment_coverage")
    provenance_scores = source_score_map(build_provenance_metrics(), "provenance_field_availability")

    sources = sorted(set(view_scores) | set(temporal_scores) | set(provenance_scores))
    rows: list[dict[str, object]] = []
    for source in sources:
        components = {
            "standardized_view_joinability": view_scores.get(source),
            "temporal_alignment_coverage": temporal_scores.get(source),
            "provenance_field_availability": provenance_scores.get(source),
        }
        available = [name for name in COMPONENTS if components[name] is not None]
        score = weighted_score(components, EQUAL_WEIGHTS)
        alt_score = weighted_score(components, ALT_WEIGHTS)
        category = categorize(score)
        alt_category = categorize(alt_score)
        if score is None:
            stability = "not scored"
        else:
            stability = "stable" if category == alt_category else "category changes under alt weights"
        rows.append(
            {
                "source": source,
                "standardized_view_joinability_pct": components["standardized_view_joinability"],
                "temporal_alignment_coverage_pct": components["temporal_alignment_coverage"],
                "provenance_field_availability_pct": components["provenance_field_availability"],
                "harmonization_readiness_index": score,
                "readiness_category": category,
                "hri_alt_weights": alt_score,
                "readiness_category_alt_weights": alt_category,
                "sensitivity": stability,
                "components_available": len(available),
                "components_included": ";".join(available),
            }
        )
    return rows


def rows_as_metric_rows(index_rows: list[dict[str, object]]) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for row in index_rows:
        rows.append(
            metric_row(
                "harmonization_readiness_index",
                str(row["source"]),
                str(row["readiness_category"]),
                row["harmonization_readiness_index"],
                100,
                row["harmonization_readiness_index"],
                f"components={row['components_included']}; sensitivity={row['sensitivity']}",
            )
        )
    return rows


def main() -> None:
    index_rows = build_index_rows()
    write_csv(
        CSV_OUT,
        index_rows,
        [
            "source",
            "standardized_view_joinability_pct",
            "temporal_alignment_coverage_pct",
            "provenance_field_availability_pct",
            "harmonization_readiness_index",
            "readiness_category",
            "hri_alt_weights",
            "readiness_category_alt_weights",
            "sensitivity",
            "components_available",
            "components_included",
        ],
    )
    write_json(JSON_OUT, {"metrics": index_rows})
    write_metric_markdown(
        MD_OUT,
        "Harmonization Readiness Index",
        rows_as_metric_rows(index_rows),
        "This report summarizes source-level readiness for linked population-health analysis. "
        "The index is computed only when all three components (standardized-view joinability, temporal alignment coverage, "
        "and provenance-field availability) are available, so that sources with differing available components are never compared on an unequal basis. "
        "Sources missing any component are reported as insufficient components. "
        "The equal-weight index is accompanied by an alternative weighting scheme (joinability 0.50, temporal 0.30, provenance 0.20) as a sensitivity check.",
    )
    print("SUCCESS")
    print(f"- {MD_OUT}")
    print(f"- {JSON_OUT}")
    print(f"- {CSV_OUT}")


if __name__ == "__main__":
    main()