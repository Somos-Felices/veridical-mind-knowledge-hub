# MCP Tool Contract and Troubleshooting

## Expected MCP flow
A compatible client starts the local Python process, sends initialize, then tools/list. tools/call dispatches to a named tool with JSON arguments. The server returns JSON-RPC results; tool failures return a JSON-RPC error.

## Required arguments
- search_project_memory: query (non-empty FTS5 string).
- get_workstream_status: workstream key (e.g. core, real_corpus, voice_and_avatar).
- get_source_reference: record_id.
- get_related_records: record_id.
- propose_memory_update: target_id and status; note optional.
- Other current reads accept no arguments.

## Error handling
The server returns a missing-database error if the local SQLite file is absent, validation errors if a required parameter is missing and JSON-RPC error results for handler exceptions. A search can return no matches if the FTS snapshot is stale or its FTS syntax is invalid.

## Common issues
- Server does not start: check Python path, checkout path, dependencies and current working directory.
- Empty search: confirm local FTS database freshness and use a simple term/phrase.
- New GitHub record missing: pull and rebuild local FTS5; GitHub Markdown/JSON does not update the local DB.
- Write proposal not reflected: proposal goes to 18_INBOX/PENDING_REVIEW only. It does not update structured records.
- Cloud client cannot connect: local STDIO is not a remote transport. Use GitHub read access or separately deploy a secured supported remote MCP endpoint.
