# MCP Configuration Guide — Local STDIO

## Server
The tracked server is 16_AUTOMATION/mcp_server.py. An MCP-compatible local client launches it as a subprocess. Use the actual local Python executable and absolute path to the repository.

## Claude Code example
~~~json
{
  "mcpServers": {
    "veridical-mind-memory": {
      "command": "python",
      "args": [
        "C:\\path\\to\\veridical-mind-knowledge-hub\\16_AUTOMATION\\mcp_server.py"
      ]
    }
  }
}
~~~
Replace the example path with the real checkout path. Do not place credentials in the config.

## Codex / Antigravity / other clients
Use the current client version's verified MCP/STDIO configuration mechanism. Check the client schema rather than assuming one filename/configuration format. Test initialization, tool discovery and a harmless read query.

## ChatGPT and remote clients
A local STDIO MCP process is not automatically visible to cloud-hosted ChatGPT Projects. GitHub integration provides on-demand repository reading, not local MCP. Remote MCP requires an approved authenticated HTTPS transport, TLS, client authentication, least privilege, rate limits, access logging, revocation and data-class controls. Do not expose the database or local filesystem publicly.

## Verification
1. Start server through the target client.
2. Verify MCP initialization and list-tools.
3. Run get_project_context or search_project_memory.
4. Check source IDs and relative paths.
5. Confirm restricted material is not returned.
6. Test proposed/approved writes only in disposable test data and a review branch.
