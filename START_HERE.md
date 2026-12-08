# START HERE — Veridical Mind Institutional Memory

Welcome to the **Veridical Mind Knowledge Hub**.

## 1. What Veridical Mind Is
Veridical Mind is an evidence-governed human identity and knowledge-preservation platform. Its initial proving ground is four independently configured conversational digital identities: **Cristian José Núñez Gana**, **Karen Neumann**, **Demian Müller**, and **Marcela Thais**.

## 2. How Knowledge Is Organised
- `CONTEXT.md`: Concise primary entry point for any new AI conversation.
- `17_STRUCTURED_MEMORY/records/master_records.json`: Authoritative structured records (workstreams, instructions, decisions, milestones, blockers, timeline).
- `17_STRUCTURED_MEMORY/indexes/veridical_memory.db`: Portable SQLite + FTS5 database (`records_fts` + `documents_fts`).
- `EXTRACTED_KNOWLEDGE/`: Preprocessed, repository-relative text from PDFs, DOCX, XLSX, and WhatsApp chats.
- `14_DASHBOARD/index.html`: Clickable local dashboard generated from authoritative records.
- `16_AUTOMATION/memory_cli.py` & `mcp_server.py`: CLI and local stdio MCP server.

## 3. Quick Start (Windows PowerShell)
```powershell
python .\16_AUTOMATION\memory_cli.py status
python .\16_AUTOMATION\memory_cli.py search "avatar"
python .\16_AUTOMATION\memory_cli.py validate
```

## 4. Restricted Material
`P01`–`P10` private correspondence, credentials, and `.env` files are strictly excluded.
