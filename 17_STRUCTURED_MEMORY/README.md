# Structured Memory

## Authoritative record source
records/master_records.json is the version-controlled source for structured project records. schemas/record.schema.json defines required fields and supported record types/confidence values. Records use stable IDs and links to source IDs and related records.

## Search database
indexes/veridical_memory.db is a generated SQLite FTS5 snapshot containing records_fts and documents_fts. It is not automatically rebuilt when GitHub Markdown/JSON changes. After modifying records or text sources, refresh the database locally through the supported indexing workflow, compare record/document counts, run memory_cli.py validate and regression tests.

## Historical discipline
Do not overwrite old events/decisions. Add a new dated record, connect it to earlier record IDs and use supersession relationships where appropriate. Confidence describes evidence quality; status describes lifecycle. An engineering-reported result is not live_verified.


## 12 December 2026 memory additions

Two structured records were added to `records/master_records.json`:
- `DEC-OPENAI-GENERATION-DEFAULT-20261212` — OpenAI API is the Core generation default; Ollama is explicit opt-in; source-scoped authorization remains mandatory; Investor remains synthetic-only.
- `TL-2026-12-12-CORE-P0-PROVIDER-BOUNDARY` — records PR #35/#36 integration and the still-pending current-main local Windows synthetic E2E / formal P0 acceptance.

The Core and Investor source/permission state was not altered. The SQLite FTS5 file is a generated snapshot and has not been refreshed by this GitHub change. After synchronizing the Hub locally, run the documented `memory_cli.py ingest` and `memory_cli.py validate` commands, verify record/document counts, then commit only the intended generated index and inbox manifest updates. Until then, use the current Markdown/JSON records as the authoritative searchable context.
