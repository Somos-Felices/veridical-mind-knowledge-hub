# MCP Troubleshooting

## Client cannot start the server
Check the Python executable, local checkout path, requirements installation and that the MCP command points to 16_AUTOMATION/mcp_server.py.

## No tools discovered
Restart the client, inspect initialization and tools/list, and verify the client supports local STDIO MCP.

## Search returns no results
Use a simple FTS query. Check get_system_health for DB presence, records_fts count and record_index_matches_json. GitHub updates do not rebuild the local SQLite snapshot.

## New workstream record appears in status but not search
get_workstream_status and other structured readers use current master_records.json. The document search portion still uses FTS5; pull latest changes and rebuild the local index using the supported CLI workflow.

## A proposal is not reflected in current status
propose_memory_update writes a pending JSON file only. It does not modify master_records.json. A human must inspect source evidence, approve the change, version the record, rebuild FTS5 and commit.

## Cloud ChatGPT/Claude cannot connect
Local STDIO MCP only works for clients on the same machine or host. Cloud Projects use connected GitHub retrieval on demand. A remote MCP service would require a separately designed authenticated HTTPS deployment with TLS, authorization, audit, rate limits and data-classification controls.
