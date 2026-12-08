# MCP Configuration Guide

```json
{
  "mcpServers": {
    "veridical-mind-memory": {
      "command": "python",
      "args": ["<REPO_ROOT>/16_AUTOMATION/mcp_server.py"]
    }
  }
}
```
Supported for local stdio clients (Claude Desktop, Claude Code, Codex, Antigravity). Cloud ChatGPT connects via the private GitHub repository (`Somos-Felices/veridical-mind-knowledge-hub`), not local stdio.
