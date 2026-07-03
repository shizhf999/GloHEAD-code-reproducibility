#!/usr/bin/env python3
"""Shared helpers for GloHEAD harmonization audit modules."""

from __future__ import annotations

import csv
import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[2]
DB_PATH = REPO_ROOT / "data" / "glohead_v1.0.db"
DOCS_DIR = REPO_ROOT / "docs"
SUPP_DIR = REPO_ROOT / "manuscript" / "supplements"


@dataclass(frozen=True)
class SourceSpec:
    label: str
    table: str
    raw_location_candidates: tuple[str, ...]
    std_location_candidates: tuple[str, ...]
    year_candidates: tuple[str, ...]
    provenance_fields: tuple[str, ...]


SOURCES: tuple[SourceSpec, ...] = (
    SourceSpec("PCOS health outcomes", "pcos_complete_with_regions", ("location_name",), (), ("year",), ()),
    SourceSpec("GBD risk-factor SEVs", "gbd_severity", ("location_name",), (), ("year",), ()),
    SourceSpec("World Bank WDI", "world_bank", ("country_name",), ("std_country",), ("year", "std_year"), ("data_source", "last_updated", "download_date")),
    SourceSpec("WHO GHO", "who_env", ("location_name", "std_country"), ("std_country",), ("std_year",), ("data_source", "indicator_description", "geographic_level")),
    SourceSpec("ERA5 climate", "era5_climate", ("country",), (), ("year",), ("data_source",)),
    SourceSpec("PM2.5", "pm25_pollution", ("location_name",), (), ("year",), ()),
    SourceSpec("CO2 emissions", "co2_emissions", ("location_name",), ("std_country",), ("year", "std_year"), ("source", "processed_at")),
)


def connect_db() -> sqlite3.Connection:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")
    return sqlite3.connect(str(DB_PATH))


def table_columns(con: sqlite3.Connection, table: str) -> set[str]:
    return {row[1] for row in con.execute(f"PRAGMA table_info({table})")}


def pick_column(columns: set[str], candidates: tuple[str, ...]) -> str | None:
    for candidate in candidates:
        if candidate in columns:
            return candidate
    return None


def fetch_set(con: sqlite3.Connection, query: str) -> set[str]:
    return {str(row[0]) for row in con.execute(query).fetchall() if row[0] is not None}


def pcos_release_sets(con: sqlite3.Connection) -> tuple[set[str], set[str]]:
    raw = fetch_set(
        con,
        """
        SELECT DISTINCT m.pcos_location_name
        FROM pcos_complete_with_regions p
        INNER JOIN country_mapping m
            ON p.location_name = m.pcos_location_name
        WHERE p.measure_name = 'Prevalence'
          AND p.age_name = 'Age-standardized'
          AND p.sex_name = 'Female'
          AND p.metric_name = 'Rate'
        """,
    )
    std = fetch_set(
        con,
        """
        SELECT DISTINCT m.pcos_std_country
        FROM pcos_complete_with_regions p
        INNER JOIN country_mapping m
            ON p.location_name = m.pcos_location_name
        WHERE p.measure_name = 'Prevalence'
          AND p.age_name = 'Age-standardized'
          AND p.sex_name = 'Female'
          AND p.metric_name = 'Rate'
          AND m.pcos_std_country IS NOT NULL
        """,
    )
    return raw, std


def write_csv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if fieldnames is None:
        fieldnames = list(rows[0].keys()) if rows else []
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def metric_row(group: str, source: str, metric: str, value: Any, denominator: Any = None, percent: Any = None, note: str = "") -> dict[str, Any]:
    return {
        "metric_group": group,
        "source": source,
        "metric": metric,
        "value": value,
        "denominator": denominator,
        "percent": percent,
        "note": note,
    }


def write_metric_markdown(path: Path, title: str, rows: list[dict[str, Any]], intro: str) -> None:
    by_group: dict[str, list[dict[str, Any]]] = {}
    for row in rows:
        by_group.setdefault(str(row["metric_group"]), []).append(row)

    lines = [f"# {title}", "", intro, ""]
    for group, group_rows in by_group.items():
        lines.extend([f"## {group}", "", "| Source | Metric | Value | Denominator | Percent | Note |", "|---|---|---:|---:|---:|---|"])
        for row in group_rows:
            lines.append(
                f"| {row['source']} | {row['metric']} | {row['value']} | "
                f"{row['denominator'] if row['denominator'] is not None else ''} | "
                f"{row['percent'] if row['percent'] is not None else ''} | {row['note']} |"
            )
        lines.append("")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")