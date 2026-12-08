# MCP Tool Reference

The local STDIO server is 16_AUTOMATION/mcp_server.py. Its current tool contract is defined in the server's TOOLS list. All query tools read the local SQLite snapshot, not a remote GitHub database.

| Tool | Required input | Result / behaviour | Writes? |
|---|---|---|---|
| search_project_memory | query: string | Up to 10 structured records and 10 full-text document snippets from records_fts and documents_fts. Includes index freshness note. | No |
| get_project_context | none | Reads local CONTEXT.md. | No |
| get_workstream_status | workstream: string | Structured records filtered by workstream key. | No |
| get_milestone_status | none | Structured milestone records. | No |
| get_founder_instructions | none | Structured instruction records. | No |
| get_decisions | none | Structured decision records. | No |
| get_project_timeline | none | Timeline records ordered by created_at. | No |
| get_source_reference | record_id: string | Returns source IDs and confidence attached to one structured record; it does not fetch the raw source file. | No |
| get_related_records | record_id: string | Returns records referenced by related_records. | No |
| propose_memory_update | target_id, status, optional note | Writes an unapproved proposal JSON to 18_INBOX/PENDING_REVIEW. It does not alter master_records.json. | Proposal only |
| apply_approved_memory_update | none | Returns a guard message. The current implementation does not apply proposals or commit Git changes; manual human review/versioned update is required. | No |

## Access and consistency limits

- Search is against the local SQLite FTS5 snapshot. It can be stale relative to the latest GitHub Markdown/JSON.
- get_source_reference returns structured source IDs, not raw private source content.
- Current tools do not implement arbitrary source-file retrieval.
- A local stdio MCP process is only available to clients that can launch it on the same machine.
- The proposal tool is a local write to the review inbox. It is not an approval mechanism.
- Do not expose P01–P10, ADMIN_PRIVADO content, participant media or patent-sensitive details.
