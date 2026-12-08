# Automation and Local Operations

This directory contains the local memory command-line interface, PowerShell wrapper, STDIO JSON-RPC MCP server and validation scripts. The CLI and MCP operate against the local repository and SQLite snapshot. They do not automatically access cloud GitHub from every agent, and GitHub commits do not mutate a running local database.

## Main entry points
- memory_cli.py — status, search, timeline, workstream retrieval, inbox ingestion/watch, validation and dashboard generation.
- memory.ps1 — PowerShell convenience wrapper.
- mcp_server.py — local STDIO MCP server.
- validation/test_memory_system.py — regression tests.
- validation/validate_docs.py — documentation checks.

## Safe use
Run from a clean local checkout, inspect --help for the exact current command arguments, and do not point tools at unrelated directories or raw restricted archives. Treat writes as proposals unless the owner-approved workflow explicitly commits them. P01–P10 and ADMIN_PRIVADO restrictions apply to every ingestion and search operation.
