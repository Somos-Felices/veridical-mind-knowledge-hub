# Data Governance and Canonical Source Lifecycle — Decisions and Constraints

All 150 canonical BIO/testimony records remain ADMIN_PRIVADO. No external API calls or third-party transfers. Eight correction rows with NULL target BIO remain NULL. Six Miami variants are open questions. Six editorially inferred correction links are pending human review. ZIPs in 06_ARCHIVOS_ORIGINALES_NO_INGESTAR are audit copies, not new facts to ingest. The separate R1 archive is not a new ingest target.

## 9 Dec 2026 — owner approval received for a narrow batch
Cristian authorised private local evaluation of his direct first-person testimony records only. Exclude the 11 inherited unvalidated records, sensitive material about children/family/other people, unresolved corrections and Miami variants. All records remain ADMIN_PRIVADO; no external APIs or third-party transfers.

This is not approval for the full 150-record package, production use, reclassification or external processing. Exact local source-ID mapping and fail-closed exclusion checks remain required.

## Remaining execution evidence
Need reproducible redacted evidence: package digest, source/record counts, Core commit, runtime version, ingestion run ID, isolated collection, point counts and regression results. No source approval or access-level promotion can be inferred.

## Change control
Record decision ID, date, owner, scope, source IDs, affected code/configuration and supersession. Consequential changes require explicit owner approval. Never overwrite the earlier decision or invent missing approval.


The earlier statement that owner approval was pending is historical as of 8 Dec and is superseded only for this narrow scope. Reference: `COMMS-2026-12-09-01`.
