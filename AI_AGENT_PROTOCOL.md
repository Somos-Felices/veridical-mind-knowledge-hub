# AI Agent Operating Protocol

Every AI agent (ChatGPT, Claude, Codex, Claude Code, Copilot, Antigravity) must follow this protocol:

1. Read `START_HERE.md` and `CONTEXT.md`.
2. Inspect current status via `python 16_AUTOMATION/memory_cli.py status` or MCP `get_project_context`.
3. Query task-specific knowledge via `memory_cli.py search <query>` or MCP `search_project_memory`.
4. Check `superseded_by` before relying on any historical decision.
5. Never overwrite historical records; propose updates via `memory_cli.py update` or MCP `propose_memory_update`.
6. Never expose `P01`–`P10` or credentials.
