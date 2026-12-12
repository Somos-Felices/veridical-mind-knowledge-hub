# VERIDICAL MIND — PROJECT CONTEXT

**Snapshot:** 12 December 2026 (Asia/Kolkata)  
**Founder/project owner:** Cristian José Núñez Gana  
**Technical lead:** Yashas Sadananda  
**Knowledge Hub:** Somos-Felices/veridical-mind-knowledge-hub

## Vision
Veridical Mind is an evidence-governed human identity and knowledge-preservation platform. It governs what may be asserted before generation, using source provenance, versioned records, claim/evidence links, contradiction/correction history, identity permissions, uncertainty and controlled abstention. It is not merely a chatbot or avatar generator.

The flagship direction is one shared Core/application serving four separately governed identities: Cristian, Karen Neumann, Demian Müller and Marcela Thais. Each needs its own approved corpus, consent, source permissions, disclosure and media rights.

## Architecture
Source artifact + approved manifest → source-governance validation → immutable source version and UDV/locator → embeddings/Qdrant → filtered retrieval → IR ranking → MCG answerability/classification → generation gateway or deterministic RPA → MRM trace → application response and optional authorised media.

Core: FastAPI/Python, Qdrant and local FastEmbed. Investor: Node.js server/browser app for authentication, sessions, Core proxying and sanitised responses. Public site: separate React/Vite static site.

## Separate application repositories
- Core: Somos-Felices/veridical-mind-core, main head inspected at 1d66a757 (provider/avatar/job lifecycle contracts).
- Investor: Somos-Felices/veridical-mind-investor-demos, main head inspected at 7cc5b7d5 (protected media/job lifecycle).
- Public site: Somos-Felices/somos-felices-site, main head inspected at 915d7230; patent-disclosure cleanup at 3080bcc0.
- Knowledge Hub: this repository, master branch.

## Current status snapshot
- Core implementation and 272 tests were reported in the 6 Dec baseline; they were not rerun by this Hub review. Real approved-corpus E2E remains separate.
- Investor implementation and 33 tests were reported in the baseline. Its production entry point does not register a media provider; its docs report media unavailable/provider_not_configured.
- Provider-neutral avatar contracts and synthetic tests exist; live provider-backed synchronized playback is not accepted.
- On 8 Dec at 18:09, Yashas reported 104 BIOs + 46 testimonies (150 total) reconciled and locally retrievable in isolated staging, with security/regression checks reportedly passing. This remains an engineering report, not independent runtime verification.
- On 9 Dec, Cristian approved a first private local evaluation batch limited to his direct first-person testimony records. He excluded 11 inherited unvalidated records, sensitive information about children/family/other people, unresolved corrections and Miami variants. All data remains ADMIN_PRIVADO; no external APIs. The approval is narrow, not for all 150. Record-level local source-ID mapping and exclusion enforcement must precede evaluation; no run is yet evidenced.
- The R1 original ZIP is listed under 06_ARCHIVOS_ORIGINALES_NO_INGESTAR as an audit copy. Do not treat it as a fresh ingest target or conflate it with the 150-record staging representation.
- Carey legal-institution pilot outreach was discussed as a public-source, one-practice-area proposal; no signed partnership or data access is evidenced.
- Hosting, privacy/processor contracts, retention/deletion, backup/restore, incident controls, identity consent and legal/IP verification remain open.

## Governance
P01–P10 remain excluded. Canonical staging remains ADMIN_PRIVADO. Preserve NULL correction targets, unresolved Miami variants and pending inferred correction links. Do not reproduce protected patent details in general documentation.

## Entry points
Read START_HERE.md, KNOWLEDGE_SOURCE_OF_TRUTH.md, AI_AGENT_PROTOCOL.md, 00_PROJECT_OVERVIEW/CURRENT_STATUS.md and the relevant workstream evidence index. SQLite/FTS5 is a generated snapshot and does not automatically update when Markdown/JSON changes in GitHub.


## 9 December founder administration update

Cristian stated that he would send $150 for the current month (receipt unverified) and that he is arranging legal funding/advice for setting up both companies, the shareholder structure, Yashas's formal inclusion and related paperwork. These are statements of intent and a payment commitment, not evidence of receipt, completed incorporation, employment, share issuance or executed agreements. Exact role and financial terms remain for formal documentation.

A separate Gili Eco Connect concept was also shared. It is catalogued as a separate, unvalidated initiative in 18_INBOX and is not part of Veridical Mind's product scope.


## 12 December 2026 — current Core engineering and provider state

The current Core main SHA is `e6d1955c1628e3d42d42b8637e3f9a0a4b718929`; the latest runtime/provider-policy code revision remains `96bc35a702f85b9b4eeefc2154f017a0a93c655e` (subsequent commits update the local-agent handoff/setup documentation only). PR #35 made OpenAI API the default generation provider (Ollama is opt-in) and added a fail-closed Gateway policy: hosted generation requires either explicitly synthetic public E2E evidence or valid external-processing authorization for every evidence source. PR #36 connects the existing purpose-bound owner-evaluation provider authorization to that gate through a request-local, non-persisted capability. It requires the exact owner-evaluation manifest to set `allow_external_provider=true` and provide a separate `provider_approval_reference`; the general source flag and all ADMIN_PRIVADO approval/rights/lifecycle fields remain unchanged.

PR #35 CI passed 460 tests and Secret Scan passed. PR #36 PR and merge-commit Core CI passed 461 tests; Secret Scan passed.

Investor routes are synthetic-only by implementation. OpenAI provider default does not create Investor audience permissions. The standard local task still outstanding is a fresh Windows loopback synthetic OpenAI app→Core→Qdrant E2E run on current main. No local Windows/Qdrant execution is claimed by this Hub update.

The previously recorded owner-evaluation result (18/20) remains development evidence and overlaps calibration; it is not independent acceptance evidence. Real-corpus OpenAI evaluation may run only if the exact local owner-evaluation manifest and point markers already carry valid separate provider authorization and do not conflict with the latest owner instruction. Do not edit the manifest or source metadata to create permission.

See `08_DECISIONS/2026-12-12_OPENAI_GENERATION_DEFAULT_AND_DATA_GUARD.md` and `09_TRACKING/2026-12-12_P0_AGENT_CLOSEOUT_HANDOFF.md`.
