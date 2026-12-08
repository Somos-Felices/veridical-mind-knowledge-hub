# MCP Connection Guide

## Local Agents (Claude Desktop, Claude Code, Codex, Antigravity)
Configure stdio MCP:
```json
{
  "mcpServers": {
    "veridical-mind-memory": {
      "command": "python",
      "args": ["<PATH_TO_REPO>/16_AUTOMATION/mcp_server.py"]
    }
  }
}
```

## Cloud Agents (ChatGPT / Claude.ai)
Cloud ChatGPT cannot directly connect to a local stdio MCP server on Windows. Connect cloud agents to the private GitHub repository (once published) or upload `CONTEXT.md` + relevant `EXTRACTED_KNOWLEDGE/` files.
