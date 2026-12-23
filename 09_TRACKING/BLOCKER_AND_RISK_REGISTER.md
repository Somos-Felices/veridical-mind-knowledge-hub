# Blocker and Risk Register

| ID | Workstream | Blocker / risk | State | Exit evidence |
|---|---|---|---|---|
| BLK-OWNER-APPROVAL-150 | Data governance | Apply Cristian's 9 Dec approval for his direct first-person testimony records to a record-level local manifest and prove all exclusions. | **Owner scope approved 9 Dec; execution gate open pending exact eligible-ID manifest and fail-closed exclusion evidence.** | Local eligible source-ID manifest; excluded-set/count report for 11 inherited unvalidated records and the other stated exclusions; provenance/authorship checks; isolation/no-network evidence. Do not expand beyond the approved category/purpose. |
| BLK-REAL-CORPUS-E2E | Real corpus | Real evidence/claim support and abstention not accepted by baseline; later staging report is not the same as E2E acceptance. | Open | Approved manifest, dedicated corpus, redacted query traces and benchmark. |
| BLK-IDENTITY-READINESS | Four identities | Cristian's narrow first-person testimony evaluation scope was approved 9 Dec; this is not full identity onboarding. Karen onboarding pending; Demian/Marcela not onboarded in app README. | Open per person | Consent, approved corpus, mapping, isolation, media rights and individual acceptance. |
| BLK-LIVE-PROVIDER | Voice/avatar | Contracts exist; production adapter not registered; live synchronized playback unverified. | Open | Consent, provider terms, credentials, adapter, browser E2E and deletion/retention. |
| BLK-PRIVACY-CONTRACTS | Legal/deployment | Hosting, processors, retention/deletion, backup/restore and incident operations not evidenced complete. | Open | Approved contracts, data map, retention matrix, tested controls/runbooks. |
| BLK-LIVE-GENERATION | Core/deployment | OpenAI is the default generation provider; synthetic app→Core→Qdrant E2E on current main still needs local Windows execution. Real-corpus generation is only within the existing owner-evaluation manifest's exact provider-authorized scope. | Local current-main E2E pending; real-corpus scope conditional | Sanitized synthetic E2E result; for owner evaluation, exact scope manifest + provider reference + matching point markers and aggregate report. |
| BLK-MEMORY-INDEX-DRIFT | Knowledge Hub | SQLite FTS5 is a binary generated snapshot and cannot auto-update when GitHub Markdown/JSON changes. | Open after this remote content update | Local reindex, counts checked, validation and new DB commit. |
| BLK-EMAIL-COVERAGE | Communications | All mails derivative is a 415-byte stub, not a reconstructed mailbox. | Open | Approved complete email export with threads/headers/attachments. |
| BLK-MEDIA-TRANSCRIPTION | Media | Three audio/video items were metadata-probed only; no full transcript in Hub. | Review required | Local authorised transcription and human review with timecodes. |
| RISK-RELEASE-TARGET-CONFLICT | Product | 31 Dec beta-ready candidate and February 2027 POC dates coexist. | Unresolved | Explicit current owner release date/class. |
| RISK-IP-OWNERSHIP | Legal/IP | Patent title, assignment, contribution and software ownership require legal verification. | Open | Counsel review and official executed documents. |
| RISK-CAREY-UNCONFIRMED | Commercial | Carey opportunity is discussion/outreach, not a signed pilot or customer. | Discovery | Written partner confirmation, scope, terms and data permissions. |

## Operating principles
Do not solve approval blockers by modifying source status. Do not use synthetic fixtures to close a real-corpus blocker. Do not make production or clinical claims from design documents. Preserve evidence and contradictory states.


## 9 December blocker reassessment

The 9 Dec message resolves the prior *owner decision* for the narrow batch of Cristian's direct first-person testimony records. It does **not** resolve the execution control. Keep `BLK-OWNER-APPROVAL-150` open until the local candidate manifest and all exclusion checks are complete. Do not ask for broader approval, infer broader permission or include ambiguous records.

The $150 payment statement is promised but receipt-unverified. Company/shareholder/formal-role arrangements are founder-stated intentions pending counsel-prepared and executed documents; do not record as completed corporate action.

## 9 December 2026 — post-merge integration and provider update

- **Provider/model selection:** resolved for the planned P0 evaluation based on Yashas's latest report of Cristian's approval to use any suitable LLM/provider. This supersedes the earlier external-API restriction for that evaluation scope.
- **Real-corpus P0 acceptance:** remains open. The synthetic OpenAI E2E is green but does not establish factual support, correct qualification, traceability or abstention over the private staged corpus. Required exit evidence: real evaluation output, redacted source locators and the 20-case benchmark.
- **Positive browser journey:** remains open. API-level synthetic E2E and an observed unsupported/Category-C UI result do not prove the positive real-corpus answer journey.
- **Staging evidence:** 150 points in the local staging collection are reported by the engineering team; this Hub has not independently connected to the local runtime. Capture a fresh redacted runtime manifest tied to the merged Core SHA.
- **Data governance:** `ADMIN_PRIVADO` remains unchanged. Preserve exclusions for ambiguous provenance, inherited unvalidated material and sensitive third-party records; do not modify source status as a shortcut.

## 9 December A/B/C trace reconciliation

A 7 December local in-process Core run previously reported A/B/C trace IDs on the then-existing staging collection (A `81b294f8-0eab-473f-bb62-6845cc96ac06`; B `90524428-58a0-4c38-916d-14f3b8870738`; C `165fb519-afa6-4a43-b993-44dc5a828586`). The local deterministic adapter was used and no external provider was called. The raw trace payloads and exact Q/A/locator mapping are not available in the current handover record.

The later 7 December metadata reconciliation correctly moved the 150 canonical points to pending/unverified/rights-pending, kept `ADMIN_PRIVADO`, and caused ordinary approved-only retrieval to return zero. This intentionally invalidated the old collection's eligibility for further active A/B answers pending human approval. Historical trace IDs should not be discarded, but a new approved-subset evaluation run with source locators is still required before P0 real-evidence acceptance.


## 9 December — founder checkpoint and engineering reassessment

Cristian's latest P0 reply is recorded at `02_FOUNDER_COMMUNICATIONS/2026-12-09_CRISTIAN_P0_STAGING_CHECKPOINT_REPLY.md`. The first run remains a staging checkpoint (9/20), not acceptance. The owner requested Q40 root cause, A/B completeness explanation, bilingual policy, frozen criteria, larger approved subset and secure trace transfer.

### Resolved engineering items (not project acceptance)

- Core PR #14 merged: optional reviewed-facet A/B/C evidence assessment and category-C pre-generation suppression for the owner-evaluation runner. CI: 352 passed; Secret Scan passed.
- Core PR #14 filters the second embedding-comparison Qdrant scroll by exact corpus ID and approved hash set, addressing the prior P1 collection-wide payload read review finding.
- Core PR #15 merged: optional pinned local NLI evaluation dependencies and Windows CPU setup instructions. Base runtime remains unchanged. CI: 352 passed; Secret Scan passed.

### Remaining blockers / updated controls

- **BLK-POST-MERGE-FACET-EVAL:** open — run the 20-case controlled facet evaluation locally against the existing five approved points; local CPU NLI + Ollama only; retain raw report in the git-ignored private directory. No fresh run is recorded yet.
- **BLK-FACET-CALIBRATION:** open — candidate entailment/margin thresholds are not calibrated; freeze before holdout and obtain Cristian's written acceptance criteria. Do not alter labels or tune against holdout.
- **BLK-PRODUCTION-FREEFORM-FACETS:** open — PR #14 is an opt-in owner-evaluation path. The public Investor API does not automatically decompose arbitrary user questions into facets. This needs separate specification, privacy/performance review, implementation and browser acceptance; do not claim it's resolved by PR #14.
- **BLK-INVESTOR-REAL-CORPUS-JOURNEY:** open — successful Core unit CI and synthetic Investor/Core integration are not a positive browser query over real approved evidence.
- **BLK-LARGER-SUBSET:** blocked — current approved source scope remains five direct first-person testimony records. Additional 15–20 records require a precise owner-approved source-ID list and exclusion check before processing.
- **BLK-SECURE-RAW-TRACE-TRANSFER:** open — raw Gateway and embedding JSON are still on Yashas's local Windows worktree. Confirm secure recipient/channel with Cristian, then hash/redact/transfer and record receipt. Do not attach raw answers/traces to ordinary Gmail or Git.
- **BLK-PAID-PROVIDER-SPEND:** blocked pending estimate — Cristian explicitly stated no paid provider spend without a written estimate first. Continue using local Ollama for the next evaluation.
- **BLK-SHAREHOLDER-MILESTONE-DEFINITION:** open — formal acceptance remains tied to settling milestone definitions in the shareholder agreement.

The five-record source status, access control and source governance remain unchanged. No additional source records were authorised, no provider spend was incurred, and no formal P0 acceptance is claimed.

## 9 December 2026 — post-PR14 evaluation blocker reassessment

| ID | Workstream | Updated state | Exit evidence / next action |
|---|---|---|---|
| BLK-POST-MERGE-FACET-EVAL | Five-source owner evaluation | CLOSED — execution only; benchmark quality NOT PASSED | Post-PR14 20/20 executed, 0 errors, 17/20 (85%), macro-F1 0.8564, C false-safes 0. |
| BLK-FACET-CALIBRATION | A/B facet semantics | OPEN | Adjudicate Q36 activity false-negative candidates and Q43 brand false-positive candidate against original source; calibrate on development data, then lock holdout. No post-hoc tuning. |
| BLK-EN-ES-RETRIEVAL | English-to-Spanish retrieval | OPEN | English subgroup 3/5 vs Spanish 14/15; compare multilingual model with both source and query re-embedding in a separate private collection. |
| BLK-ACCEPTANCE-CRITERIA | Founder acceptance contract | PROPOSED v0.2 | 60 cases / 20 per class, 30/30 languages, >=20 EN-to-ES, 20% locked holdout, >=90% accuracy/recall/macro-F1, zero C false-safe, zero errors, full locator traceability. Obtain written approval. |
| BLK-LARGER-SUBSET | Additional source approval | BLOCKED | Five records remain the only approved scope. Obtain exact written record IDs and exclusions before any further ingestion/evaluation. |
| BLK-SECURE-RAW-TRACE-TRANSFER | Raw report delivery | OPEN — channel dependency | Obtain confirmed recipient and secure channel; hash exact Windows files locally, review redaction, transfer, and record receipt. |
| BLK-INVESTOR-REAL-CORPUS-JOURNEY | Positive Investor browser flow | NOT VERIFIED / PERMISSION-BOUND | Owner-evaluation points remain pending/unverified and ADMIN_PRIVADO; positive Investor query needs separately approved user-facing corpus/audience configuration. Do not bypass. |
| BLK-SHAREHOLDER-MILESTONE-DEFINITION | Formal P0 acceptance | OPEN | Cristian/counsel settle milestone definitions and record founder disposition. |

No source status, public permission, rights, verification, lifecycle, or audience access changed by the post-PR14 run. The OpenAI run used 14 generation invocations; the attached report contains no token/cost ledger, so no spend figure is asserted. Do not conduct further paid calls without a written estimate and explicit approval.

## 9 December 2026 — PRECERT staging implementation reassessment

- **BLK-KITTYKILLS-PRECERT-CODE:** CLOSED — Core PR #17 merged as `c281a691d378f4449a2ccac7557d64d621877b97`; merge CI 363 passed; Secret Scan passed.
- **BLK-KITTYKILLS-PRECERT-WINDOWS-RUN:** OPEN — execute the offline Windows wrapper against local loopback Qdrant; confirm the 104+46 staging import, deterministic point count, idempotency, ablation, bilingual and audience-control results. CI cannot satisfy this local runtime gate.
- **BLK-PRECERT-EXTERNAL-PROCESSING:** CONTROLLED / PROHIBITED — no external API, OpenAI, Ollama or hosted model calls with the new PRECERT package. The runner blocks non-loopback Python network access and reads no OpenAI/Ollama settings.
- **BLK-PRECERT-PERMISSIONS:** CONTROLLED — all 150 records remain ADMIN_PRIVADO, unapproved, pending rights/verification/lifecycle, with empty public/demo/external-processing permissions. No production or Investor audience registration.
- **BLK-CORRECTION-MAPPING:** IMPLEMENTED / VERIFY ON RUN — eight NULL targets remain NULL; six inferred candidates unresolved; one archive-verified relation mapped but unapplied/unapproved; six Miami variants remain separate and unresolved.
- **BLK-REAL-EVIDENCE-REVIEW:** OPEN — inspect the private run's per-case locators, claim links and routing decisions. No raw report/answer/testimony is placed in Git or ordinary Gmail.
- **BLK-INVESTOR-POSITIVE-BROWSER-JOURNEY:** OPEN — this staging import does not approve or enable public/Investor access.
- **BLK-P0-OWNER-ACCEPTANCE:** OPEN — no formal P0 completion/acceptance claim until local evidence and human review are recorded, followed by Cristian's disposition and settled shareholder milestone definitions.

The earlier five-source OpenAI facet run remains a separate historical diagnostic. It is not permission to send the larger PRECERT package to an external provider.


## 9 December 2026, 19:04 IST — Qdrant timeout recovery

- **BLK-KITTYKILLS-QDRANT-HTTP-TIMEOUT:** mitigated in code. First V5 run reached local embedding/NLI completion then timed out during local Qdrant apply. Exact request and whether some points were written are unknown from the old console log.
- Recovery merged as Core PR #19 / `9f75caf9efc726aea9a2abd8c5e18864a88391f3`; CI 366 passed; Secret Scan passed. It configures 180s Qdrant timeout, three retry attempts for repeat-safe transport failures, deterministic 16-point upsert batches, scroll pages of 32, and detailed per-operation logs.
- **BLK-KITTYKILLS-LOCAL-STAGING-RUN:** remains OPEN until the operator re-runs V5 after the new Core main merge and supplies the private acceptance report. Existing pinned partial state, if any, is reconciled through deterministic IDs/fingerprints; conflict detection remains fail-closed.
- The timeout was a local Qdrant client response failure, not a model-provider timeout. Offline NLI/embedding preflight succeeded. No Ollama or OpenAI calls were made.
- External API processing with PRECERT data remains prohibited pending Cristian's explicit approval. A configured API key is not permission.


## 12 December 2026 — blocker refresh

Core provider selection is resolved (OpenAI API default), and automated code validation is green on the PR/merge commits. The current local Windows synthetic E2E remains the only immediate technical execution item. The 18/20 owner-evaluation benchmark remains development evidence; report integrity, human answer/locator review and Q36 adjudication remain open. Any real-corpus OpenAI call must be limited to the already-approved exact owner-evaluation scope and stop if the local manifest/provider reference is absent or conflicts with current owner instructions. No real-corpus Investor route is to be tested.

## 21 December 2026 — owner decision refresh

- **Source scope:** the former five-record scope is superseded by owner-declared 38 records (28 BIO, 10 testimonies); 21 pending review, remaining records excluded. Exact register/IDs are not yet received. Blocker remains until register, source IDs, hashes, versions, locators and exclusions reconcile.
- **P0 contract:** now approved/frozen at holdout accuracy ≥85%, A recall ≥80%, B/C recall ≥90%, zero expected-C false-safe, zero unsupported factual overclaims, zero runner errors, 100% source/locator traceability and an A/B/C demo. No retrospective tuning or relabeling.
- **Human review:** Cristian owns 14 answer and 20 source/locator reviews. Independent bilingual reviewer owns Q43 and 14 language reviews after accepting written confidentiality terms. Name/contact, terms and Drive folder remain pending.
- **Secure evidence:** raw traces, source inventory and review material only in restricted Drive under Cristian's account, shared to named emails. No email attachments, GitHub, WhatsApp or AI tools.
- **Real-source Investor path:** approved only local/internal for Cristian using records in the received register until P0 acceptance. It must stay disabled until exact record allowlist, verified source mapping and owner-only auth are implemented and tested. Synthetic fixtures remain the path for all other integration.
- **FMT UX:** text-first; expandable source references; clear Category C abstention; Category B distinguishes established facts from missing facts. Exact AI disclosure: “This is an AI representation of Cristian based on approved sources. It is not Cristian himself.”
- **Mobile:** responsive website only, no native app; iPhone Safari and Android Chrome; portrait first; landscape/tablet nice-to-have; readable contrast, scalable text, labeled controls.
- **Voice:** Spanish first, English second; Chilean Spanish target. Real-time avatar is the long-term goal; initial slice is text-first.
- **Other identities:** Karen, Demian, Marcela stay inactive until FMT acceptance.
- **Privacy/operations:** session data 24h, aggregate audit 12 months, deletion within 7 days, backups 30 days. Local encrypted backup, Cristian/Yashas-only access, RPO 24h/RTO 48h. Private-source restore requires written owner approval; reapply revocations/deletions after restore. Isolated restore rehearsal remains outstanding.
- **Hosting/legal/spend:** region awaits legal data-location review; future company accounts under Veridical Mind SpA, credentials with Cristian. No spend without itemized estimate and per-item approval; monthly ceiling pending. Agreement must align P0 milestone definitions and include IP assignment; executed agreement not evidenced.
- **Clinical:** reviewer not named; no-clinical-claims remains binding.
- **Schedule:** P0 disposition owner target 31 January 2027; sequence P0 → Cristian/FMT text-first → voice/avatar evaluation → internal integration. This is not an external-beta date.

## 22 December 2026 — avatar authorization and January delivery risks

| ID | Risk / blocker | Current position | Next control/action | Owner |
|---|---|---|---|---|
| VA-01 | Live agent/HeyGen/ElevenLabs path not configured | Authorized scope recorded; no implementation or provider call yet | Provision/configure the one-person stack after 4 Jan; verify entitlements and terms | Yashas |
| VA-02 | HeyGen feature/API entitlement and usage limits | Cristian reports an existing paid account; exact real-time/API features and usable allowance not verified | Confirm entitlement through secure account access; never request password | Yashas |
| VA-03 | ElevenLabs plan/clone entitlement and provider data terms | Planned; no account/plan/clone operation evidenced | Compare intended plan, voice-clone feature, retention, training/data terms and price | Yashas |
| VA-04 | Spend approval and budget boundary | Existing funds are the initial planning envelope; balance and quotes are unverified | Itemized written estimate and Cristian's written approval per purchase; request incremental transfer if needed | Yashas / Cristian |
| VA-05 | Real-source allowlist not reconciled | Exact 38-record register and local Qdrant mapping outstanding | Keep real-source query disabled until IDs/versions/hashes/locators/points match | Yashas / Cristian |
| VA-06 | Hosted LLM exposure | 22 Dec media authorization does not change local/synthetic-only LLM rule | Keep private-source retrieval/generation local; seek separate written approval before any hosted LLM | Yashas / Cristian |
| VA-07 | Mother tester access not configured | Mother is authorized as first internal avatar tester only | Create separate least-privilege tester identity; do not share Cristian's credentials or reviewer Drive | Yashas |
| VA-08 | A/B/C could be bypassed by media layer | Core controls exist; live end-to-end path not tested | Make Core answer the only input to rendering; C suppresses TTS/avatar | Yashas |
| VA-09 | P0 review/restore work remains open | Reviews, Q43/language review, source mapping, Qdrant preflight and isolated restore remain open | Execute frozen P0 plan and record failures without retuning labels/thresholds | Yashas / Cristian / reviewer |

The first avatar demo target is 11–15 January 2027; P0 disposition remains 31 January. Both are distinct from external-beta authorization.


## 23 December 2026 — new owner follow-up blockers and risks

| ID | Workstream | Blocker / risk | State | Exit evidence |
|---|---|---|---|---|
| BLK-PROVIDER-ENTITLEMENTS | HeyGen / LiveAvatar | Existing paid HeyGen account is owner-confirmed, but exact standard plan, LiveAvatar subscription, credits, custom avatar slot, API entitlement, overage state and team-member permission are not yet inspected. | OPEN — owner invitation pending | Accept named invitation; record actual plan and permissions; identify only the incremental features/cost required. No new account or purchase. |
| BLK-ELEVENLABS-ZRM | Voice / provider privacy | Existing paid ElevenLabs account and team invitation do not establish PVC, TTS API or ZRM entitlement. IVC/PVC clone-training endpoints are not ZRM-eligible; current Core TTS adapter requires the approved ZRM gate. | OPEN — workspace entitlement and clone data terms pending | Verify Full/Basic seat, voice sharing, API and ZRM entitlement; Cristian creates/verifies his own PVC; document retention/deletion for clone training; keep Core gate closed unless approved. |
| BLK-P0-38-REGISTER | P0 source governance | Exact 38-record owner register is not yet available; source IDs, versions, hashes, locators and Qdrant point map cannot be inferred from the count. | OWNER-UPLOAD EXPECTED BEFORE 4 JAN; NOT RECEIVED | Receive in restricted VM P0 Review Drive; reconcile each record and verify pending/excluded records fail closed. |
| BLK-P0-60-CASES | P0 evaluation | Owner asked Yashas to draft 60 questions, but source-specific question wording and expected evidence cannot be prepared without the approved register and source content. | ALLOCATION/PROMPT TEMPLATE PREPARED; FACTUAL DRAFT BLOCKED | Populate 60 cases only from the 38 approved records; owner adjudicates labels/facets; lock stratified holdout and seed before calibration. |
| BLK-RENDER-SERVICE-OWNER-AUDIT | Render / infrastructure | Static-site source review found no API call to Render, but live service status, service data, persistent storage, other clients/consumers and billing payer are unknown. Owner and deploy-workflow hostnames differ. | OPEN — Render workspace read access required | Inspect services, dependencies, disks, databases, traffic, logs, domains and invoices with read-only access; stop only after verified no dependency and rollback path. No current shutdown. |

Budget reconciliation is being handled separately by Yashas and is intentionally not recorded in this Hub update. No cost balance is asserted.


## 23 December 2026 — all-repository PR closeout and issue cross-reference

All four tracked repositories now have **zero open pull requests**. Core PR #94 is merged; Core PR #82 is closed as superseded. Public-site PR #1 and Knowledge Hub PR #41 are merged. Investor Demos had no open PR.

| Repository | Active issue | Current blocker / exit evidence |
|---|---|---|
| Core | [#95](https://github.com/Somos-Felices/veridical-mind-core/issues/95) | Owner 38-record register, immutable source map, 60 case contents/labels/holdout and required human reviews |
| Core | [#96](https://github.com/Somos-Felices/veridical-mind-core/issues/96) | Real Core session route, provider orchestration, Category C suppression and lifecycle E2E |
| Core | [#97](https://github.com/Somos-Felices/veridical-mind-core/issues/97) | Private Qdrant restore and operational backup security/RPO/RTO evidence |
| Core | [#98](https://github.com/Somos-Felices/veridical-mind-core/issues/98) | Real bilingual TTS weights/assets, license and human listening results |
| Investor | [#26](https://github.com/Somos-Felices/veridical-mind-investor-demos/issues/26) | Internal Cristian/mother real-time browser path and session controls |
| Investor | [#27](https://github.com/Somos-Felices/veridical-mind-investor-demos/issues/27) | External beta individual auth, role/identity grants, durability, mobile and release acceptance |
| Site | [#2](https://github.com/Somos-Felices/somos-felices-site/issues/2) | Live-domain smoke, responsive/accessibility verification and deployment record |
| Site | #3 — CLOSED | Dependency advisories fixed in PR #4; `npm ci` and `npm audit --audit-level=low` report zero vulnerabilities; CI/build/deploy passed |
| Knowledge Hub | [#42](https://github.com/Somos-Felices/veridical-mind-knowledge-hub/issues/42) | Intake the exact owner register after restricted Drive upload and synchronize only approved metadata/status |

P0 remains OPEN; external beta remains NO-GO. The internal avatar target of 11–15 January is not a completed demo. Owner/account and restricted-source dependencies remain open and are not to be fabricated.


## 23 December 2026 — resolved dependency security item

Public-site issue #3 is **CLOSED**: site PR #4 merged the compatible patched package lock; post-merge `npm ci` and `npm audit --audit-level=low` report zero vulnerabilities; lint, build and Namecheap deployment passed. Site issue #2 remains open only for manual production-domain, responsive and accessibility smoke.


## 23 December 2026 — Render owner audit now tracked

- [Core #99](https://github.com/Somos-Felices/veridical-mind-core/issues/99): read-only inspection of the Render Core service, hostname mapping, service health, disk/database state, other consumers and billing payer; evidence-backed reversible stop recommendation only after all dependencies and data are verified.
- Public site runtime does not call Render. The old unused site build variable and local proxy have been removed. No Render service has been stopped or deleted.


## 23 December 2026 — Avatar Guard direct-runner defect resolved

| ID | Workstream | Blocker / risk | State | Exit evidence |
|---|---|---|---|---|
| BLK-AVATAR-GUARD-DRY-RUN | Core test tooling | Direct invocation failed with `ModuleNotFoundError: No module named 'src'`. | RESOLVED IN CODE — Core PR #101 merged; issue #100 closed. Core CI #361 (674 tests), PowerShell parse and Secret Scan #390 passed. | The direct-file subprocess regression test launches from an external working directory with `PYTHONPATH`/LiveAvatar variables removed and confirms dry-run JSON, synthetic-only flags and no provider call. |

This was an invocation/import-path issue, not evidence of a LiveAvatar provider outage or failed live session. The fix keeps the default path no-network. Real-provider entitlement, custom-avatar creation and live browser acceptance remain separate open work.
