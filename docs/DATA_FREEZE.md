# Data Freeze and File Integrity Verification

## Versioning

- **Database file**: `data/glohead_v1.0.db`
- **Project version label**: GloHEAD v1.0 (repository tag to be set at release)

## Freeze date

This release is considered **frozen** on the date indicated in `data/CHECKSUMS_SHA256.txt`.

## Integrity verification (SHA256)

This repository provides SHA256 checksums for key release artifacts:

- `data/CHECKSUMS_SHA256.txt`

To verify locally (Python):

```bash
python code/release/generate_checksums.py
```

Compare the generated `data/CHECKSUMS_SHA256.txt` with the distributed one. Any mismatch indicates file corruption or modification.

## Notes

- The dataset aggregates multiple upstream sources with different licensing terms. See `docs/DATA_PROVENANCE.md`.
- Country coverage reporting definitions are documented in `docs/COUNTRY_COVERAGE.md`.
