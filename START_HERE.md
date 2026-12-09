# Start Here — Veridical Mind Knowledge Hub

This private repository is the version-controlled institutional memory for Veridical Mind. It connects project context, dated history, founder instructions, architecture, engineering evidence, workstreams, source indexes, preprocessed text and local memory tooling. It is not the Core runtime itself.

## First-read sequence
1. Read [CONTEXT.md](CONTEXT.md).
2. Read [KNOWLEDGE_SOURCE_OF_TRUTH.md](KNOWLEDGE_SOURCE_OF_TRUTH.md), [AI_AGENT_PROTOCOL.md](AI_AGENT_PROTOCOL.md) and [SECURITY.md](SECURITY.md).
3. Read [REPOSITORY_MAP.md](REPOSITORY_MAP.md) and [DOCUMENTATION_INDEX.md](DOCUMENTATION_INDEX.md).
4. Read [00_PROJECT_OVERVIEW/CURRENT_STATUS.md](00_PROJECT_OVERVIEW/CURRENT_STATUS.md).
5. Open the relevant [workstream dossier](06_WORKSTREAMS/README.md), then retrieve the cited source, code, commit or test report.

## What Veridical Mind is
Veridical Mind is an evidence-governed human identity and knowledge-preservation platform. Its central objective is to govern what may be asserted before generation: preserve source artifacts and provenance, version transformations, link claims to supporting/contradicting/qualifying sources, retain correction/conflict history, enforce identity and audience permissions, express uncertainty and abstain when evidence or permission is insufficient.

A conversational avatar is an interface to approved knowledge. It is not the source of truth, is not the represented person and has no independent authority to consent, transact or act. The flagship direction is one shared platform with four independently governed identities: Cristian José Núñez Gana, Karen Neumann, Demian Müller and Marcela Thais. Readiness is per identity.

## Where knowledge lives
- Product/current status: 00_PROJECT_OVERVIEW/
- Chronology: 01_PROJECT_HISTORY/, 13_CHANGE_HISTORY/
- Founder instructions/decisions: 02_FOUNDER_COMMUNICATIONS/, 08_DECISIONS/
- Product scope: 03_PRODUCT/
- Architecture: 04_ARCHITECTURE/
- Application code analyses: 05_ENGINEERING/
- Eleven topic dossiers: 06_WORKSTREAMS/
- Delivery gates, blockers and proof: 07_MILESTONES/, 09_TRACKING/, 10_EVIDENCE/
- Source catalogue and derivatives: 11_SOURCE_REGISTRY/, 20_PREPROCESSED_SOURCES/
- Research: 12_RESEARCH/
- Human dashboard: 14_DASHBOARD/index.html
- Agent/MCP/memory tools: 15_AI_INFRASTRUCTURE/, 16_AUTOMATION/, 17_STRUCTURED_MEMORY/
- Incremental intake/reports: 18_INBOX/, 19_REPORTS/

Raw originals under 01_ORIGINAL_SOURCES/ are local-only and excluded from Git. Remote agents can access only committed derivatives and documents. A Windows path or source ID is not a substitute for content.

## Local search
~~~powershell
python .\16_AUTOMATION\memory_cli.py status
python .\16_AUTOMATION\memory_cli.py search "real corpus staging"
python .\16_AUTOMATION\memory_cli.py validate
~~~
Use current CLI help for full syntax. Local STDIO MCP is launched with python .\16_AUTOMATION\mcp_server.py. It is not automatically reachable from cloud ChatGPT/Claude; remote access requires a separate secured transport.

## Evidence statuses
Keep proposed, founder-confirmed, source-documented, implemented, automated-tested, integrated, live-verified, formally accepted, superseded and blocked/unverified distinct. State date, commit, test and environment. Unit tests do not prove production readiness; synthetic provider tests do not prove live avatar operation.

## Non-negotiable controls
- P01–P10 are excluded by owner instruction. Do not inspect, hash, transcribe, ingest, index, quote or reproduce their correspondence.
- The 6 Dec canonical package remains ADMIN_PRIVADO. Staging does not authorise production or external API processing.
- Eight correction targets with NULL BIO IDs remain NULL.
- Six Miami variants remain unresolved questions, not corrections.
- Six editorially inferred correction links remain pending human review.
- ZIPs under 06_ARCHIVOS_ORIGINALES_NO_INGESTAR are audit copies, not extra facts to ingest.
- Never commit credentials, raw participant media, unapproved private corpora or local secrets.
- Do not reproduce NDA/patent-sensitive formulas, weights or thresholds in general documentation.

## Coverage limitations
The Git-tracked preprocessed directory currently contains 92 files, including 88 document derivatives, three communication text exports and media metadata. The source catalogue has 2,027 rows; the processing ledger has 10,550 rows: 5,553 indexed, 4,964 copied and 33 review-required. These outcomes are not proof that every discovered source was substantively analysed. Three media items were metadata-probed only; the available All mails extraction is a short stub, not a complete mailbox. See 11_SOURCE_REGISTRY/SOURCE_COVERAGE_AND_GAPS.md.


## Latest founder update — 9 December 2026

Cristian approved a first **private local evaluation** batch limited to his direct first-person testimony records, with explicit exclusions and no external APIs. All data remains `ADMIN_PRIVADO`. Do not run the evaluation until the local eligible-source manifest and fail-closed exclusions are verified. This does not authorise all 150 records. See `02_FOUNDER_COMMUNICATIONS/2026-12-09_CRISTIAN_APPROVAL_AND_COMMITMENTS.md` and `00_PROJECT_OVERVIEW/CURRENT_STATUS.md`.

A separate Gili Eco Connect idea is preserved in `18_INBOX/NEW_DOCUMENTS/GILI_ECO_CONNECT/`; it is not a Veridical Mind workstream.
