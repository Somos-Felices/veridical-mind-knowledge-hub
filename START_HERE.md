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


## Historical founder update — 9 December 2026

Cristian approved a first **private local evaluation** batch limited to his direct first-person testimony records, with explicit exclusions and no external APIs. All data remains `ADMIN_PRIVADO`. Do not run the evaluation until the local eligible-source manifest and fail-closed exclusions are verified. This does not authorise all 150 records. See `02_FOUNDER_COMMUNICATIONS/2026-12-09_CRISTIAN_APPROVAL_AND_COMMITMENTS.md` and `00_PROJECT_OVERVIEW/CURRENT_STATUS.md`.

A separate Gili Eco Connect idea is preserved in `18_INBOX/NEW_DOCUMENTS/GILI_ECO_CONNECT/`; it is not a Veridical Mind workstream.


## Latest engineering update — 12 December 2026

Core main has OpenAI API as its default model-generation provider; Ollama is an explicit local opt-in, not the default. Embeddings and optional NLI remain local. Before any OpenAI request, the Core Gateway checks source-level or separately validated purpose-bound owner-evaluation authorization. A configured API key does not bypass data permissions.

The Investor routes remain synthetic-only. Do not send real-corpus material through Investor mode. The current Core main is `e6d1955c1628e3d42d42b8637e3f9a0a4b718929`; its latest runtime/provider-policy code revision is `96bc35a702f85b9b4eeefc2154f017a0a93c655e` (PR #35 and #36 merged; later PR #37–#39 are documentation-only handoff/setup updates). PR #35 PR/merge CI passed 460 tests; PR #36 PR/merge CI passed 461 tests; Secret Scan passed on both. See `08_DECISIONS/2026-12-12_OPENAI_GENERATION_DEFAULT_AND_DATA_GUARD.md`, `06_WORKSTREAMS/CORE/CURRENT_STATUS.md` and `09_TRACKING/2026-12-12_P0_AGENT_CLOSEOUT_HANDOFF.md`.

The next local technical action is one current-main synthetic OpenAI Investor/Core E2E rerun from the user's Windows loopback Qdrant environment, using the repository-owned launcher. The execution prompt is linked from the Core repository's `docs/P0_CLOSEOUT_EXECUTION_HANDOFF_2026-12-12.md`. A real-corpus owner-evaluation OpenAI run is permitted only when the exact local scope manifest and all corresponding point markers already contain valid separate provider approval; no scope or source metadata may be changed to force it.

Formal P0 acceptance remains open. The frozen 20-case 18/20 result is development evidence, not an independent holdout. Q36 adjudication, independent human answer/locator review, any separate development set and written milestone acceptance remain outstanding.

## Latest checkpoint — 22 December 2026

The current state is in `00_PROJECT_OVERVIEW/CURRENT_STATUS.md`. The new Cristian-specific real-time avatar authorization, operative decision and January execution plan are:
- `02_FOUNDER_COMMUNICATIONS/2026-12-22_CRISTIAN_REALTIME_AVATAR_AUTHORIZATION.md`
- `08_DECISIONS/2026-12-22_REALTIME_AVATAR_AND_VOICE_WORKSTREAM.md`
- `09_TRACKING/2026-12-22_JANUARY_P0_AND_AVATAR_EXECUTION_PLAN.md`

For the next session, read the dated decision and plan before provider work. The avatar is authorized only for Cristian's own media and internal use by Cristian and his mother. P0 remains open; use only the exact 38-record register after reconciliation, preserve A/B/C, keep private-source LLM processing local, and do not commit new paid spend without itemized written owner approval. No avatar/provider implementation is claimed complete as of this checkpoint.


## Latest checkpoint — 23 December 2026

Read `00_PROJECT_OVERVIEW/CURRENT_STATUS.md`, then `09_TRACKING/2026-12-23_CRISTIAN_FOLLOWUP_EXECUTION.md` before the January restart. The latest owner instructions, account and provider-plan research, 60-case allocation/protocol, and Render service audit are indexed in `DOCUMENTATION_INDEX.md`. The exact 38-record register is expected in the restricted `VM P0 Review` Drive folder before 4 January; do not create case questions, labels, source IDs, hashes or locators until the approved records are received. Existing paid HeyGen and ElevenLabs accounts must be reused; no new accounts or purchases. Read-only Render access is required before any shutdown decision. P0 remains open; external beta remains no-go.


## Repository closeout — 23 December 2026

There are currently zero open pull requests across Core, Investor Demos, the public site and this Knowledge Hub. Read `09_TRACKING/2026-12-23_REPOSITORY_ISSUE_REGISTER.md` for current repository heads, merged/closed PR dispositions, CI/deployment results and all active issues. Core PR #94 and site PR #1 are merged; Core draft PR #82 is closed as superseded. P0 remains open; external beta remains no-go.
