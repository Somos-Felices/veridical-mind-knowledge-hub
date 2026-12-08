# Veridical Mind Knowledge Hub

Private, version-controlled institutional memory for Veridical Mind: project history, founder instructions, product/architecture, engineering analysis, workstreams, source catalogue, evidence, structured records, retrieval and AI-agent onboarding.

## Start here
1. START_HERE.md
2. CONTEXT.md
3. KNOWLEDGE_SOURCE_OF_TRUTH.md
4. DOCUMENTATION_INDEX.md
5. REPOSITORY_MAP.md

## Canonical structure
00_PROJECT_OVERVIEW holds product/current state; 01_PROJECT_HISTORY and 13_CHANGE_HISTORY preserve chronology; 02_FOUNDER_COMMUNICATIONS and 08_DECISIONS preserve instructions/decisions; 03_PRODUCT and 04_ARCHITECTURE describe product/system; 05_ENGINEERING analyses the three application repos; 06_WORKSTREAMS holds eleven evidence-linked topics; 07_MILESTONES, 09_TRACKING and 10_EVIDENCE manage execution; 11_SOURCE_REGISTRY and 20_PREPROCESSED_SOURCES link sources to readable derivatives; 14_DASHBOARD, 15_AI_INFRASTRUCTURE, 16_AUTOMATION and 17_STRUCTURED_MEMORY provide human/agent interfaces.

## Local commands
~~~powershell
python .\16_AUTOMATION\memory_cli.py status
python .\16_AUTOMATION\memory_cli.py search "avatar"
python .\16_AUTOMATION\memory_cli.py validate
python .\16_AUTOMATION\memory_cli.py dashboard
~~~
Use CLI help for full syntax. SQLite is a generated snapshot; it does not auto-sync when GitHub Markdown/JSON changes. Refresh locally after approved records are added.

## Security and scope
Raw originals under 01_ORIGINAL_SOURCES/ are excluded from Git. P01–P10 are excluded. Canonical staging remains ADMIN_PRIVADO and must not be sent to third-party APIs without explicit approval. Patent-sensitive implementation parameters remain protected. The Hub is not proof every source has been analysed or that every workstream is production-ready.
