# VERIDICAL MIND — PROJECT CONTEXT

**Snapshot:** 22 December 2026 (Asia/Kolkata)  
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
- Core: Somos-Felices/veridical-mind-core, main at b6103d3b1cfd24c288b0f6b98ced91e50d4f4d82 (P0 evaluation, source/version/locator binding, local owner route and full acceptance audit).
- Investor: Somos-Felices/veridical-mind-investor-demos, main at 247f65c2afb267fa75c51776ab8342acf39c9b79 (disclosure/A-B/C UI, local owner-only auth/session, other-identity rollout gate).
- Public site: Somos-Felices/somos-felices-site, main head inspected at 915d7230; patent-disclosure cleanup at 3080bcc0.
- Knowledge Hub: this repository, master (21 Dec owner decisions and refreshed P0 implementation snapshot in PR #31).

## Historical 12 December 2026 status snapshot (retained for context)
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


## 21 December 2026 — current owner direction and engineering snapshot

The 21 December owner response and full operative interpretation are recorded in 02_FOUNDER_COMMUNICATIONS/2026-12-21_CRISTIAN_OWNER_RESPONSE.md. The frozen P0 contract is 09_TRACKING/2026-12-21_P0_ACCEPTANCE_CONTRACT_OWNER_APPROVED.md. These supersede conflicting older provider, scope, acceptance and release assumptions.

### P0 source scope and acceptance

- Cristian declared 38 approved first-person records: 28 BIO and 10 testimonies; 21 remain pending further owner review; all other records are excluded. The exact register, record IDs, versions, source-line hashes, locator IDs and point mapping remain pending. Never infer actual source membership from the count alone.
- The frozen evaluation uses 60 owner-adjudicated cases (20 A, 20 B, 20 C), 30 EN / 30 ES, at least 20 EN-question / ES-source, and at least 20% stratified holdout locked before tuning. Floors: accuracy ≥85%, A recall ≥80%, B/C recall ≥90%, zero expected-C false-safe, zero unsupported overclaims, zero runner errors and 100% required source/locator traceability.
- Cristian completes 14 answer reviews and 20 source/locator reviews. Independent bilingual reviewer completes Q43 and 14 language reviews after accepting written confidentiality terms. Reviewer identity, terms and the restricted Drive folder are pending.
- Review materials, raw traces and source inventory are restricted to Cristian's project Drive folder, shared only with named emails. No GitHub, AI tools, email attachments or WhatsApp for that material.
- Independent reviewer report precedes Cristian's final written email acceptance. P0 disposition target is 31 January 2027; it is not permission to launch an external beta.

### Current merged application changes

- Core PR #77 merged to main at 7bb149453036f2e23a571585bca658324cd64894. It adds clear B partial-evidence prompt behavior, deterministic EN/ES routing and Spanish Category C refusal, optional redacted aggregate audit archiving, and retention/deletion/backup documentation updated to the owner defaults. Post-merge Core CI and Secret Scan passed.
- Investor PR #23 merged to main at 0d19c17877861281d163d04581f730bc85f9f141. It adds the exact representation disclosure, A/B/C presentation, expandable source references, responsive layout and bilingual evidence labels. Investor Application CI and Secret Scan passed.
- Knowledge Hub PR #28 merged the owner communication and approved P0 contract. PR #29 merged the 21 Dec implementation snapshot and tooling status (00aab2d0b8872b769966b6cbd7114d56e9106787).

### P0 evaluator tooling — merged

Core PR #78: https://github.com/Somos-Felices/veridical-mind-core/pull/78  
Branch: codex/approved-p0-evaluation-tooling-20261221  
Squash merge to main: 0dd37be8fd23a92d34991957ccecd62d47a98c64  
Validated PR head: 9492688a44f22d74665ab588e9c1f3381726a02d.

The PR adds private-only validation for the exact 38-record owner manifest and source-to-Qdrant mapping (including both canonical BIO and preserved testimony types); validation for the 60-case A/B/C, EN/ES catalogue; seeded and immutable holdout locking (default 30 cases, 10/category); private holdout and NLI-facet materialization; local-only P0 runner thresholds; and aggregate P0 audit checks. It includes synthetic fixtures only. On the PR head, Core CI passed 623 tests (run #293) and full-history Secret Scan passed (run #320), after which PR #78 was squash-merged. Post-merge CI on the squash commit was not separately confirmed in this snapshot.

The evaluator remains tooling only. It has not been run against private source data because the exact register, source mapping and actual adjudicated cases have not been received. No local Qdrant collection or source inventory was accessed through this GitHub work.

### Remaining owner/local acceptance blockers

- Receive and verify the exact 38-record register and one-to-one local source point/locator mapping.
- Build and owner-adjudicate the 60-case catalogue, then lock the holdout before calibration.
- Run the loopback-only local Qdrant preflight and local Ollama evaluation; audit the report against frozen floors.
- Complete Cristian's reviews, independent confidentiality acceptance, Q43 adjudication and language reviews through the restricted Drive process.
- Demonstrate A/B/C and obtain Cristian's written P0 disposition.
- Keep the real-source Investor path disabled. The separate owner-only Core/Investor identity boundary is now implemented but all owner flags/credentials remain false/blank; the exact register, source-version/locator map and live Qdrant preflight are still missing. The shared preview code alone cannot authorize Cristian access.
- Complete the isolated encrypted local Qdrant restore rehearsal only with the actual local backup, matching Qdrant version/image, verified host ACL/encryption and owner restore authorization. This has not been run or certified.
- Hosting remains pending legal data-location review. No spending/provider purchase/hosting provisioning is approved. No participant voice/video, paid provider, additional identity or clinical claim is active. No external beta.

Older sections in this file remain a historical record; this 21 December update controls wherever they conflict.



### 21 December 2026 — further owner-boundary and P0 audit engineering

**Core PR #79** — merged at `dab3a0450570e77e9a49c6c9b3a668bf5c06b9c1`. The owner-evaluation scope binds each allowed source-line hash to exact source version, canonical document ID, Qdrant point source ID and locator IDs. Live payload validation, local authorization preflight and P0 citation audit check those exact relationships.

**Core PR #80** — merged at `0e2844b3cb9d63077ffb0db09af299908ddafaa5`. Added the separate loopback-only `/investor-demo/fmt-owner/query` route. It requires the service bearer, exact owner scope ID and local owner manifest gates; verifies exact 38-record scope and current Qdrant pending/private points; requires local Ollama; rejects hosted LLM/external telemetry; emits an exact scope echo and media-unavailable result. Validated PR head passed 634 Core tests and full-history Secret Scan. Runbook: `docs/FMT_LOCAL_OWNER_ONLY_ROUTE.md`.

**Investor PR #24** — merged at `247f65c2afb267fa75c51776ab8342acf39c9b79`. Added a second distinct local Cristian owner code/session (HttpOnly, SameSite, bounded TTL, loopback-only) and enforces that session for Cristian query/media paths. Shared demo code alone cannot query Cristian; Investor rejects a Core response whose owner scope echo differs. Karen/Demian/Marcela remain blocked until FMT_FIRST_SLICE_ACCEPTED and their individual consent/verification pass. Validated PR head passed 71 Investor tests and full-history Secret Scan.

**Core PR #81** — merged at `b6103d3b1cfd24c288b0f6b98ced91e50d4f4d82`. Completed the P0 aggregate audit report with explicit metric numerators/denominators, per-category precision/recall/F1, macro-F1, confusion matrix, EN/ES subgroup metrics, sanitized review completion counts, traceability and safety violations. It now requires local Ollama and checks exact bilingual B-section headings; Core prompt specifies those strings. Validated PR head passed 638 Core tests and full-history Secret Scan.

All owner-only environment flags and credentials remain blank/false in repository examples. The exact owner register, private manifest, actual cases and local Qdrant mappings have not been supplied or activated. No private points have been authorized or queried; no real-source evaluation, user-device testing, or restore rehearsal is claimed. This code is not a deployment or P0 acceptance sign-off.

## Latest execution checkpoint — 22 December 2026

The latest owner instruction authorizes a real-time conversational avatar for Cristian in parallel with P0. Only Cristian's own Spanish/English voice recordings and his own video footage may be used. The first internal audience is Cristian and his mother; no other users or external sharing. The avatar must answer only from the exact 38-record approved scope with the existing A/B/C controls. The 21 pending records and all excluded records remain outside scope.

Yashas owns setup of the agent, HeyGen, ElevenLabs, provider configuration, integration and evaluation. Cristian is not being asked to configure the technical stack. Use Cristian's existing paid HeyGen account through scoped team/API access if used; never request or use a password. ElevenLabs configuration and any paid activation remain subject to entitlement/terms review and written spend approval. The 19 December local/synthetic-only LLM restriction for private-source processing remains binding.

Active work resumes in the week of 4 January 2027. The first internal avatar demo target is 11–15 January 2027 (engineering target, not owner-confirmed commitment). The P0 owner-disposition target remains 31 January 2027. No provider account setup, subscription, media upload, voice clone or live demo is claimed complete. See the 22 December founder communication, decision and January execution plan linked in `DOCUMENTATION_INDEX.md`.
