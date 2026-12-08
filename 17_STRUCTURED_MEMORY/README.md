# Structured Memory

## Authoritative record source
records/master_records.json is the version-controlled source for structured project records. schemas/record.schema.json defines required fields and supported record types/confidence values. Records use stable IDs and links to source IDs and related records.

## Search database
indexes/veridical_memory.db is a generated SQLite FTS5 snapshot containing records_fts and documents_fts. It is not automatically rebuilt when GitHub Markdown/JSON changes. After modifying records or text sources, refresh the database locally through the supported indexing workflow, compare record/document counts, run memory_cli.py validate and regression tests.

## Historical discipline
Do not overwrite old events/decisions. Add a new dated record, connect it to earlier record IDs and use supersession relationships where appropriate. Confidence describes evidence quality; status describes lifecycle. An engineering-reported result is not live_verified.
