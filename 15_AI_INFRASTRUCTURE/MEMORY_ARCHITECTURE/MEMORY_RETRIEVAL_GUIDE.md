# Memory Retrieval Guide

## Local CLI
From repository root, use memory_cli.py status, search, timeline, workstream, validate and supported ingest/watch commands as shown by CLI help. Search results must be followed to the source ID/path and relevant page/message/commit.

## MCP
The local STDIO server exposes 11 tools according to MCP_TOOL_REFERENCE.md. Current code tool descriptions advertise empty input schemas despite tool handlers expecting fields such as query, workstream and record_id; check/repair the MCP tool schemas before relying on client-side form validation. MCP operations read from local SQLite and records; a stale DB may not include recent GitHub Markdown/JSON updates.

## Remote ChatGPT/Claude Projects
Use the GitHub integration for on-demand reads of committed files. It is read-only and does not auto-sync project uploads or connect to local STDIO MCP. Retrieve current root context and task-specific workstream evidence on each substantial task.
