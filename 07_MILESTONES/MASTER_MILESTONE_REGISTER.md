# Master Milestone Register

| Milestone | Current source status | Exit evidence still required |
|---|---|---|
| Gate 1 Core + Investor integration | Recorded as completed for a controlled synthetic POC | Synthetic tests do not equal real-corpus acceptance. Retain exact commit/test scope. |
| Phase 0 — baseline lock | Partially documented in late-Nov plans; later commits exist | Reconcile all three app repo heads, environment, branches and tests. |
| Phase 1 — infrastructure readiness | Foundation documented; runtime dependencies remain deployment-specific | Verify isolated Qdrant, collections, vector schema, readiness, storage, secrets and reproducible setup. |
| Phase 2 — source/participant onboarding | Partial; 8 Dec canonical staging reported; on 9 Dec Cristian authorised a narrow first-person testimony subset for private local evaluation | Map exact eligible source IDs locally, verify all exclusions and local-only controls; separate consent/corpus evidence remains required for full identity readiness. |
| Phase 3 — corpus engineering | Manifest/provenance/lifecycle foundation implemented | Real approved source ingest, exact locators, correction/revocation and lineage validation. |
| Phase 4 — real-corpus Core vertical slice | Not accepted by 6 Dec baseline; 8 Dec staging report is a separate partial advance | Approved corpus query/answer/qualify/abstain evaluation and real trace evidence. |
| Phase 5 — application/multi-avatar | Backend identity binding and Investor readiness UI exist | Live per-identity Core mapping, isolation tests and consent. |
| Phase 6 — voice provider | Contracts/adapters present; no production app provider registered | Provider approval, credentials, terms, consent and live session test. |
| Phase 7 — visual avatar | Synthetic/contract foundation | Approved likeness assets and live synchronized browser rendering. |
| Phase 8 — four-identity E2E | Not passed | Four independent approved corpora, consent and repeated end-to-end acceptance. |
| Phase 9 — deployment/beta readiness | Not ready in current evidence snapshot | Hosting, TLS, secret management, processors, retention, restore and incident response. |
| Phase 10 — release decision | Not reached | Formal owner acceptance of exact release class, scope and known limitations. |

## 8 Dec canonical staging milestone
Yashas reports 104 BIO + 46 testimony records (150 total) reconciled and locally retrievable in isolated staging, with security/regression reported passing. Cristian's approval of a defined subset for private local answer evaluation remains pending. All records remain ADMIN_PRIVADO. This is a communication/engineering report, not independently run by this Hub review.

## Required next gates
1. Apply the 9 Dec owner-approved category/purpose to the local dataset and produce the exact eligible source-ID manifest plus negative exclusion evidence.
2. Redacted reproducible staging evidence: manifest digest, run ID, Core commit, environment, collection/point counts.
3. Real-source supported/qualified/abstain and citation/locator validation, no external API.
4. Correction, NULL target, variant, revocation and idempotency validation.
5. Independent identity isolation and per-person permission review.
6. Live provider and browser media acceptance only after rights/terms/consent.
7. Privacy, hosting, retention/deletion, backup/restore and incident response.
8. Counsel/legal verification and explicit release decision.

## Schedule discrepancy
The 28 Nov plan targets a February 2027 controlled POC (15 Feb provisional). A 30 Nov blueprint also describes a 31 Dec beta-ready candidate ambition. These dates and release classes conflict; obtain owner confirmation.


## 9 Dec scoped permission update

The 9 Dec founder message advances the permission gate for the first local evaluation batch: Cristian's direct first-person testimony records only. The exact record manifest and exclusion enforcement remain to be produced locally. This is not a milestone acceptance, real-corpus E2E pass or production approval.

## 9 December 2026 — post-merge integration and provider update

- Core PR #7 is merged; Core CI and Secret Scan are green on the squash merge commit `fa05fb82c046d8f6f63020c5270f361008d8ee24`.
- Investor PR #4 is merged at `9c7aa5e334351d778e103a272d7257e8d96e1fae`; duplicate PR #5 is closed.
- Synthetic OpenAI Investor/Core E2E passed for two synthetic identities with cross-corpus, invalid-metadata, session-revocation, source-revocation and cleanup checks.
- Cristian's later provider direction, as relayed by Yashas, removes the LLM/provider-choice restriction for the planned P0 evaluation. It does not remove source governance, ADMIN_PRIVADO, identity attribution, or production/release gates.
- **P0 status: engineering integration complete; milestone acceptance remains open** until the real-corpus factual benchmark and positive browser journey are evidenced and the owner accepts the result.

### Updated next gates
1. Execute the approved real-evidence test set against the staged data with the selected LLM; capture redacted claims, source locators, MCG outcomes and model/run metadata.
2. Complete the 20-case factual benchmark (supported, qualified inference and abstention), including bilingual cases where required by the acceptance plan.
3. Capture a successful positive Investor-to-Core browser journey against the staged data, plus negative identity/access tests.
4. Record the exact Core SHA, staging collection/point counts, run ID, test results and known limitations in the evidence manifest.
5. Hold the founder walkthrough and obtain explicit P0 acceptance or a numbered punch list.


 
## Later 9 December V5 run — staging milestone complete, P0 acceptance open

The V5 Windows runner completed against the dedicated PRECERT collection. The 150-point import and repeat-import idempotency, package verification, ablation, synthetic revocation fixture, correction preservation, audience-negative path and unchanged Core/Investor counts passed on operator-reported local evidence. Full details and digests: `09_TRACKING/2026-12-09_PRECERT_V5_LOCAL_EXECUTION_AND_P0_CLOSURE.md`.

The bounded local staging-ingestion milestone is complete. The 20-case A/B/C diagnostic is 17/20 (85%) and does not meet the proposed criteria; revocation remains synthetic-only; no positive Investor browser journey was performed. P0 is not formally accepted until human adjudication, founder-approved criteria/holdout, any required source approvals, real-source revocation plan/evidence, secure trace transfer and Cristian's written disposition are complete.

## 22 December 2026 — January avatar demo added; P0 remains separate

| Target | Milestone | Exit evidence | Status / qualification |
|---|---|---|---|
| Week of 4 Jan 2027 | Restart implementation after Yashas's planned travel break | Agent/provider setup plan, source-gate check, resumption log | Planned |
| Week of 11–15 Jan 2027 | First Cristian real-time avatar demo | Bilingual live voice/video session; authorized Cristian clone/avatar; 38-record source boundary; A/B/C; internal Cristian + mother access; evaluation and limitation report | Engineering target only; not owner-confirmed commitment |
| 31 Jan 2027 | P0 owner disposition | Frozen 60-case report, human reviews, independent Q43/language report, source/locator traceability and Cristian's written disposition | Owner-approved target from 21 Dec |
| External beta | No date | Individual auth, admin MFA, roles, per-identity grants, expiry/revocation, audit, hosting/security/privacy and explicit owner go/no-go | NOT AUTHORIZED |

The January avatar demo supersedes the prior March synthetic voice/avatar evaluation target only for the newly authorized Cristian-specific internal demonstration. It does not supersede P0 acceptance gates or authorize external release.


## 23 December 2026 — owner follow-up and January preparation

Cristian confirmed the existing paid provider accounts should be reused, with team invitations to Yashas or restricted scoped API keys; no new accounts. Actual entitlement and incremental spend remain to be verified. Cristian will upload the exact 38-record register to the restricted `VM P0 Review` folder before 4 January. Yashas is responsible for drafting the 60 A/B/C questions from those approved records for Cristian's review. A 60-slot allocation template and source-bound drafting protocol have been prepared; no source-specific questions are claimed complete until the register is received.

The first internal avatar target remains 11–15 January. Standard HeyGen and LiveAvatar are separate products; ElevenLabs voice cloning is not ZRM eligible and runtime TTS remains gated by the existing Core approval control. Provider setup, purchases, voice/avatar creation and media uploads have not occurred.

A source-level public-site review found no Render API call in the current static site runtime, but did not prove the Render service is unused by other clients. Read-only Render access and a data/dependency/billing audit are required before any stop action. No service has been stopped.

The final 22 December synthetic Qdrant restore rehearsal passed; historical private backup recovery and operational backup controls remain open. P0 remains OPEN; external beta remains NO-GO.
