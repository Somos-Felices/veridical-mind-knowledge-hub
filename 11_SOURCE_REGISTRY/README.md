# Source Registry

The source catalogue records source IDs, filename/path metadata, format, modification time, digest, sensitivity and inventory status. The catalogue field DISCOVERED is inventory metadata; use the processing ledger for copied/indexed/review-required outcomes. A source catalogue entry does not grant permission to ingest or expose content.

## Incremental intake

New items received after the last generated catalogue snapshot may be recorded in dated intake appendices and source-relationship notes. Do not silently alter historic catalogue counts. Merge new local files into `SOURCE_CATALOG.csv` only during an authorised local inventory refresh, with source checksum, sensitivity and processing status verified.

The 9 Dec 2026 intake is documented in `SOURCE_INTAKE_APPENDIX_2026-12-09.md` and `SOURCE_RELATIONSHIPS.md`. The current source-catalogue snapshot remains unchanged.
