# MCP Tool Reference

Server: 16_AUTOMATION/mcp_server.py — local STDIO JSON-RPC MCP.

| Tool | Inputs | Returns | Writes |
|---|---|---|---|
| search_project_memory | query | Current JSON record matches plus SQLite FTS record/document hits and index freshness | No |
| get_project_context | none | Local CONTEXT.md | No |
| get_latest_updates | none | Local 13_CHANGE_HISTORY/LATEST_UPDATES.md | No |
| get_workstream_status | workstream | Current JSON records for that workstream | No |
| get_milestone_status | none | JSON milestone records | No |
| get_founder_instructions | none | JSON instruction records | No |
| get_decisions | none | JSON decision records | No |
| get_project_timeline | none | Chronologically sorted JSON timeline records | No |
| get_source_reference | record_id | Source IDs and confidence for one record; not the raw source | No |
| get_related_records | record_id | Related structured records | No |
| get_system_health | none | JSON count, DB size/mtime, FTS counts and record-index freshness | No |
| propose_memory_update | target_id, status, optional note | Unapproved JSON proposal under 18_INBOX/PENDING_REVIEW | Proposal only |
| apply_approved_memory_update | none | Explains manual approval workflow; does not write authoritative records | No |

## Important behavior
- Structured read tools use the current master_records.json and therefore can expose records newer than the SQLite snapshot.
- Full-text document retrieval still depends on local FTS5. get_system_health and search_project_memory report index freshness.
- New GitHub Markdown/JSON commits do not rebuild the local database.
- The proposal tool does not constitute owner approval.
- The server does not expose general filesystem access or raw source retrieval.
- P01–P10 and ADMIN_PRIVADO controls remain mandatory.
