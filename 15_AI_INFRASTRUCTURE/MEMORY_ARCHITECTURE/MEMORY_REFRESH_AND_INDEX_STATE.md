# Memory Refresh and Index State

## Authoritative layers
- Approved human-readable knowledge: Markdown in canonical directories and 20_PREPROCESSED_SOURCES.
- Structured record source: 17_STRUCTURED_MEMORY/records/master_records.json.
- JSON Schema: 17_STRUCTURED_MEMORY/schemas/record.schema.json.
- Generated FTS5 snapshot: 17_STRUCTURED_MEMORY/indexes/veridical_memory.db.
- Local CLI/MCP: 16_AUTOMATION/memory_cli.py and mcp_server.py.

## Snapshot freshness
The 8 Dec release audit reported documents_fts = 5,645 and records_fts = 20. This is a previous build snapshot. New Markdown and JSON changes committed remotely do not update the SQLite binary. Until the owner runs local indexing, new material is discoverable through GitHub Markdown/JSON, not necessarily the committed SQLite database.

## Local refresh checklist
1. Pull latest master.
2. Run the current CLI validation.
3. Use the supported local ingest/index command from CLI help/operations guide.
4. Compare records_fts to master_records.json count.
5. Compare documents_fts to the intended indexed-source set, excluding restricted material.
6. Run regression tests and MCP smoke queries.
7. Record build time, source commit, record/document counts and validation result.
8. Commit the rebuilt DB only if it is intentionally tracked and verified not to contain restricted data.
