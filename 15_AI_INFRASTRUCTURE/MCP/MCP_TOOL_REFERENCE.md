# MCP Tool Reference

11 tools exposed by `16_AUTOMATION/mcp_server.py`:
- `search_project_memory` (read-only)
- `get_project_context` (read-only)
- `get_workstream_status` (read-only)
- `get_milestone_status` (read-only)
- `get_founder_instructions` (read-only)
- `get_decisions` (read-only)
- `get_project_timeline` (read-only)
- `get_source_reference` (read-only)
- `get_related_records` (read-only)
- `propose_memory_update` (writes proposal JSON to `18_INBOX/PENDING_REVIEW/`)
- `apply_approved_memory_update` (requires human approval)
