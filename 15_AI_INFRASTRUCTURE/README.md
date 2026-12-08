# AI Infrastructure and Agent Access

This directory describes how AI workspaces and coding agents consume the Knowledge Hub and its local retrieval service. GitHub repository retrieval and local MCP are distinct access paths: cloud Projects can retrieve authorised Git-tracked text on demand; local agents can launch the STDIO MCP on a machine with the Hub checkout and database. A local STDIO process is not automatically reachable from a cloud-hosted session.

ChatGPT/Claude Projects are reasoning workspaces, not model training or automatic repository synchronization. See CHATGPT and CLAUDE bootstrap guides. MCP docs describe the local server and security boundary. Memory architecture docs describe database freshness and local reindex requirements.