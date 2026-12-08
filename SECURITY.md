# Security & Confidentiality Policy

- **Excluded Material:** `P01`–`P10` correspondence is strictly excluded from inspection, hashing, ingestion, and Git tracking.
- **Secrets:** Never commit `.env`, API keys, tokens, or passwords.
- **Local-Only Originals:** `01_ORIGINAL_SOURCES/` raw multi-gigabyte archives remain local-only and are not pushed to public services.
- **MCP Access:** `16_AUTOMATION/mcp_server.py` defaults to read-only; consequential updates require explicit human approval.
