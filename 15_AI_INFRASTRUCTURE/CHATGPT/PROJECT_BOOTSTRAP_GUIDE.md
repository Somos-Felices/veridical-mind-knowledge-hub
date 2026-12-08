# ChatGPT Project Bootstrap Guide

## Purpose
A ChatGPT Project is a scoped reasoning/coordination workspace with project instructions and selected source files. It does not train the model on the repository or continuously sync all commits.

## Recommended setup
- Project name: Veridical Mind — Project HQ.
- Memory: Project-only, if available.
- Instructions: use CHATGPT_PROJECT_INSTRUCTIONS.md; refresh when this file changes.
- Selected Project Sources: START_HERE.md, CONTEXT.md, KNOWLEDGE_SOURCE_OF_TRUTH.md, AI_AGENT_PROTOCOL.md, PROJECT_OVERVIEW.md, CURRENT_STATUS.md, REPOSITORY_MAP.md, DOCUMENTATION_INDEX.md and SECURITY.md. Respect account file/size limits.
- Connect the official GitHub app where available and authorise this repository.

## Retrieval workflow
1. Fetch current CONTEXT and CURRENT_STATUS from GitHub.
2. Read relevant workstream OVERVIEW, status, decisions, blockers and evidence index.
3. Retrieve the exact source, code and test evidence linked from those records.
4. Check current commit/date and supersession before stating "latest".
5. Cite repository sources or file paths in the answer.

## Limitations
GitHub integration is read-only/on-demand; it does not auto-update Project Source snapshots or push changes. A local STDIO MCP process does not connect to ChatGPT cloud by itself. Remote MCP needs a supported authenticated HTTPS deployment, reviewed access controls and explicit data classification. Never expose local raw originals or ADMIN_PRIVADO data to an external provider without permission.
