# Reproducibility Guide (GloHEAD v1.0)

This repository supports **two levels of reproducibility**:

1. **Reproducing all release artifacts from the shipped SQLite database** (recommended for reviewers/users)
2. **Rebuilding the SQLite database from upstream raw sources** (possible in principle, but may require manual downloads and source-specific access steps)

---

## Level 1 (Recommended): Reproduce release artifacts from the shipped DB

### What this reproduces
Given the distributed SQLite database `data/glohead_v1.0.db`, the pipeline reproduces:

- Country coverage artifacts under `data/` and `docs/`
- Technical validation outputs under `docs/`
- Supplementary Tables S1–S4 under `manuscript/supplements/`
- Figures under `manuscript/figures/` and the ER diagram under `manuscript/supplements/`
- SHA256 checksums under `data/CHECKSUMS_SHA256.txt`
- A submission bundle under `submission_bundle/`

### One-command pipeline

```bash
python code/pipeline/run_all.py
```

If this completes without errors, the key release outputs should match the shipped versions (subject to deterministic rendering tools and OS differences for image encoders).

### Integrity verification

- Distributed checksums: `data/CHECKSUMS_SHA256.txt`
- Regenerate checksums:

```bash
python code/release/generate_checksums.py
```

---

## Level 2: Rebuild the SQLite DB from upstream sources

### Scope note
The distributed database integrates multiple upstream sources (GBD/IHME, ERA5/Copernicus, World Bank, WHO GHO, satellite-derived PM2.5, OWID CO2). Some upstream data are accessible via APIs, while others are obtained via web portals or bulk downloads.

As a result, a fully automated “from-scratch” rebuild may require:

- Source-specific accounts (e.g., Copernicus CDS)
- Manual acceptance of data use terms
- Interactive/bulk downloads via upstream web interfaces (e.g., some GBD exports)

### Where to find provenance details

- Source-by-source provenance and retrieval notes: `docs/DATA_PROVENANCE.md`
- Freeze/integrity policy: `docs/DATA_FREEZE.md`
- Country coverage definitions: `docs/COUNTRY_COVERAGE.md`

If you want, we can further harden Level 2 by (i) enumerating exact upstream file manifests and (ii) providing a fully scripted download/build path for the sources that support it.
