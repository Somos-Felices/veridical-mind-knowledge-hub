# Complete Change Log — Selected Evidence-Based Events

| Date | Event/change | Evidence | Qualification |
|---|---|---|---|
| 19 Sep 2026 | First available exchange frames evidence sufficiency in sensitive historical/cultural knowledge. | WhatsApp export | Initial problem framing. |
| 26 Sep 2026 | Independent technical proposal delivered, followed by founder confidential technical specification under NDA. | SRC-00015, SRC-00052 and WhatsApp | Preserve contribution chronology; no inventorship conclusion. |
| 5 Oct 2026 | Isidora Goyenechea Sprint 2 POC scope documented. | Historical Sprint 2 PDF | Bounded historical POC. |
| 15 Oct 2026 | Music-producer teaching-avatar specification prepared. | October specification | Working concept; requires producer approval/corpus. |
| 29 Oct 2026 | Gate 1 Core/Investor integration recorded. | Structured memory/Git history | Synthetic POC milestone. |
| 2 Nov 2026 | Public site patent-disclosure cleanup. | Site commit 3080bcc0 | Public disclosure removal. |
| 16 Nov 2026 | FMT Avatar Master Corpus V2. | SRC-00016 | Source/knowledge corpus document, not clinical validation. |
| 28–30 Nov 2026 | Four-identity shared-Core blueprint and phase plan. | Dated blueprint/status/plans | Release dates differ and require reconciliation. |
| 4 Dec 2026 | Core/Investor provider/avatar/job lifecycle contract changes. | Core 1d66a757; Investor 7cc5b7d5 | Synthetic/contract work; no live provider acceptance. |
| 6 Dec 2026 | Master Blueprint and Strategic Technical Assessment delivered. | SRC-00044, SRC-00038 | Project synthesis. |
| 6 Dec 2026 | Canonical package supplied under staging-only/ADMIN_PRIVADO/no external API instruction. | SRC-00019, SRC-00089–SRC-00106, WhatsApp | Owner governance. |
| 6 Dec 2026 | Carey public-source legal pilot discussed. | WhatsApp | Outreach proposal, no signed agreement evidenced. |
| 8 Dec 2026 | 150 BIO/testimony records reported locally staged; source subset approval still pending. | WhatsApp 18:09 | Engineering report, not independently runtime verified. |

This is a selected reconstruction, not every Git commit or message. Consult source and repository history for deeper chronology.


| 9 Dec 2026 | Cristian approved a first private local evaluation batch limited to his direct first-person testimony records, with explicit exclusions and no external APIs; data remains ADMIN_PRIVADO. | `COMMS-2026-12-09-01` | Narrow permission only; exact local source-ID manifest/exclusion validation pending; no evaluation run evidenced. |
| 9 Dec 2026 | Founder stated $150 would be sent for the current month and described lawyer/company/shareholder/formal-role arrangements being prepared. | `COMMS-2026-12-09-01` | Payment receipt and executed legal documents not evidenced; do not infer employment or equity. |
| 9 Dec 2026 | Gili Eco Connect one-pager received and summarized as a separate founder initiative. | `SRC-02028` | Early concept only; not a Veridical Mind workstream or approved engagement. |

## 20 December 2026 — repository engineering continuation

- Core PR #61 merged at `ad06238d0eba1368e0ab82ca7b78a2d9177632cd`: session TTL and capacity configuration validation.
- Core PR #62 merged at `949be5e83325bc1e03b51b41a31a491a13f5d3ba`: Langfuse HTTPS destination URL validation; source/build copies synchronized.
- Core PR #63 merged at `9733e550983e4f2f463753f7a87a8a1af3660b7d`: embedded placeholder marker rejection in server identity mapping while preserving synthetic/fixture local identifiers.
- Core PR #64 merged at `0b6cb3b85cec683f5cf843f3d855206b3679a597`: bounded numeric configuration for ElevenLabs and LiveAvatar adapters. Final Core main passed 572 tests and Secret Scan.
- Investor Demos PR #17 merged at `1b663e4b2d8cefbf5928a2182fa1288c9d938a72`: active/terminal media-job health semantics and bounded retention.
- Investor Demos PR #18 merged at `0580bb9c32786604b3e5441ee88c727070277820`: default terminal retention capped by media TTL.
- Investor Demos PR #19 merged at `c23b194e370f89a7a4368d934796230e608a1b48`: fallback terminal-failure timestamps and retention regression test. Final Investor main passed 55 tests and Secret Scan.

Q36 source-owner disposition is received; Q43 independent-review materials remain pending. Source package/version/locator evidence, local Qdrant mapping and human-review completion remain blocked on private owner/local evidence. These code changes do not constitute FMT acceptance or external-beta readiness.

## 20 December 2026 — free-plan synthetic avatar smoke preparation

- Core PR #65 merged at `92ad41951f4155c20b35b620b1104a7eb2089df9`: dry-run-default LiveAvatar Free-plan public Sandbox smoke runner using generated non-speech PCM, explicit account Free-plan confirmation, 120-second session cap, no retries and no raw A/V file retention. Core PR checks passed with 576 tests and Secret Scan; the actual HeyGen smoke remains unexecuted pending local account/credential verification.
- Provider comparison documents identify MeloTTS as the first local bilingual synthetic TTS candidate, Kokoro as an English-only secondary candidate and Piper as pending license review. No model downloads or provider calls were performed.
- AWS Lightsail and Google Cloud Run were researched; hosting remains local, with no accounts, resources, purchases or deployments.

## 20 December 2026 — emergency shutdown, session and synthetic voice work

- Core PR #65 merged at `92ad41951f4155c20b35b620b1104a7eb2089df9`: opt-in, dry-run-default HeyGen LiveAvatar Free public Sandbox smoke harness using synthetic non-speech PCM, 120-second LITE cap and no A/V persistence.
- Core PR #66 merged at `16bdeb72ac415a30fe91249f96a480fd92357a14`: exact 500 ms/24,000-byte PCM16 chunk boundary.
- Core PR #67 merged at `9fc60989ecabc44020e3944b9fc4f859124211a8`: offline-only MeloTTS synthetic bilingual evaluation harness with reviewed and hash-pinned local model/encoder assets; no network downloads.
- Core PR #68 merged at `858288428a3e637f1f761c961dd0e68f68ca627d`: owner-controlled Core emergency shutdown and runbook. Final Core CI passed 591 tests and Secret Scan passed.
- Investor PR #20 merged at `f589f8a8b6c602c8b130439f2d98fb5a94349367`: one-hour default session, cookie-aligned expiry, memory-only transcript clear and active query/playback cancellation.
- Investor PR #21 merged at `cf5dba4da4766fe6f943d3b45b4395a1b1e98609`: latched Investor emergency shutdown, cancellation of in-flight Core/media work, in-memory session revocation and protected media deletion. Final Investor CI passed 61 tests and Secret Scan passed.

Hosting shortlist follows Cristian's owner decision: DigitalOcean Bangalore (BLR1) and AWS Lightsail Mumbai (ap-south-1). Research only; remain local and do not purchase. The previous Cloud Run comparison is retained as preliminary research, not one of the two owner-nominated options.

Q36 source-owner disposition received; Q43 independent review, approved first-person source package/version/locator manifest, local Qdrant mapping and human reviews remain outstanding. Frozen benchmark remains unchanged. No participant media upload, provider call, purchase or deployment occurred.

- Core PR #69 merged at `354123d768164d4ac04c2f555407de4b48314726`: latch `CORE_EMERGENCY_SHUTDOWN` until process restart; test that resetting the environment flag does not reopen data routes. Secret Scan passed; post-merge Core CI passed with 592 tests on `354123d768164d4ac04c2f555407de4b48314726`.

- Core PR #70 merged at `5fba234048aa517983777815392b87da228f80dc`: require immutable EN/ES model revision SHAs and validate BERT tokenizer/config/vocabulary files in the pinned offline cache. Core CI passed 594 tests and Secret Scan passed; post-merge workflows passed.
- Core PR #71 opened at head `efe74592aaf059d5870da3fb8eb421703a8c61cd`: add process peak RSS and per-language CUDA VRAM telemetry and require real BERT Masked-LM weight files or complete safe shard indexes. Secret Scan passed; Core CI was in progress. Not merged as of this entry.

- Core PR #71 merged at cab2e7d32db8b5cc9763c618470bc6ff13dc59da: process peak RSS/CUDA VRAM metrics and complete offline BERT masked-LM weight/shard validation. Core CI passed 599 tests; Secret Scan and post-merge Core CI passed.
- Core PR #72 opened at head 9177333a22e913914e651ccb226cf4a7832863ca: align operator config checker with generation disabled by default, fix 500 ms PCM documentation and tighten exact synthetic smoke payload assertion. Secret Scan passed; Core CI was still in progress.

## Core PR #72 merged at cff2eaf766fea20f32336cb07f14463096c6dd0e

Core PR #72 merged at cff2eaf766fea20f32336cb07f14463096c6dd0e: operator config checker defaults to generation off, PCM documentation corrected to 24,000 bytes/500 ms, and synthetic HeyGen smoke payload checks exact duration. Post-merge Core CI passed 601 tests and Secret Scan passed.
- Core PR #71 subsequently merged at cab2e7d32db8b5cc9763c618470bc6ff13dc59da; Core CI passed 599 tests and Secret Scan/post-merge CI passed.
- Core PR #72 merged at cff2eaf766fea20f32336cb07f14463096c6dd0e; generation-off config checker default, 24,000-byte/500 ms PCM docs and exact synthetic smoke payload tests. Final Core CI passed 601 tests and Secret Scan passed.

- 20 December 2026: reviewed the recorded 1 December Qdrant snapshot/restore check. Snapshot size and SHA-256 matched for both development collections, but isolated recovery failed with WAL deserialization errors. Recovery remains unverified; local snapshot artifacts, exact Qdrant version/image digest and logs are required. No source collection was modified.

- Core PR #73 merged at `75c866ef28971746f63f05ff5915c46413513ed9`: add Python/platform and installed runtime dependency versions to offline MeloTTS evaluation reports. PR-head and post-merge Core CI passed 602 tests; Secret Scan passed.
- Qdrant backup/restore status remains unresolved: 1 December snapshot checks matched size/SHA-256 for two development collections, but isolated restore failed with WAL deserialization errors. Recovery is not verified; no production backup/DR claim is supported.

- Core PR #74 merged at `47dd73fc80ba48b90ce68d1c7d318a4315f51626`: session-bound MRM trace deletion, session media-job removal, presentation session ownership checks and bounded tombstones for late query completion. Core CI passed 611 tests; Secret Scan passed.
- Investor PR #22 merged at `eaeb1e040f75f304c042a176eae933b72bfeabd2`: abort in-flight session queries on logout/expiry/shutdown; notify Core of session end and retry opaque-ID cleanup after transient errors. Investor CI passed 65 tests; Secret Scan passed.
- Both implementations remain process-local and single-instance; multi-replica deployment requires a separately reviewed shared-state/session ownership design.

- Core PR #76 merged at d333771ba2b79faadec6ff47313db6d46b61ef7e: dated external-beta NO-GO assessment and FMT schedule note updated to Cristian's 19 December owner direction. 31 December 2026 is withdrawn; P0 acceptance in January 2027 is first priority; no external-beta date is owner-approved.

## 22 December 2026 — new owner-authorized personal avatar workstream

Cristian authorized a real-time conversational avatar in parallel with P0, using only his own Spanish/English voice recordings and his own video footage. Initial internal users are Cristian and his mother; no public access, other users or external sharing. The avatar is restricted to the exact approved 38-record scope and existing A/B/C behaviour. The independent Q43/language reviewer remains separate.

The authorization narrowly supersedes the 19 December synthetic-only participant-media restrictions for Cristian's own media and stated internal avatar scope. It does not change the local/synthetic-only LLM rule, source-register/locator requirements, the 21 pending/excluded records, the no-clinical-claims rule or written approval requirements for new spend.

Yashas owns technical setup and integration for the agent, HeyGen and ElevenLabs. Work resumes the week of 4 January 2027; the first internal avatar demo target is 11–15 January (engineering target, not owner-confirmed). P0 owner disposition remains 31 January. See the dated communication, decision and January execution plan.

This is a documentation and authorization update only; no provider request, subscription, media upload, clone creation, source activation or demo is claimed.


## 23 December 2026 — Cristian account/source/Render follow-up

- Owner confirmed existing paid HeyGen and ElevenLabs accounts should be reused; Yashas will receive named invitations or scoped API access through the restricted Drive folder. No new accounts.
- Owner will upload the exact 38-record register to `VM P0 Review` before 4 January 2027 and asked Yashas to draft the 60 source-grounded A/B/C questions for review.
- Added a blank 60-case matrix allocation (20 each A/B/C; 30 EN/30 ES; 20 EN-question/ES-source slots), authoring protocol and execution checklist. No source-specific questions, IDs, locators or answer keys were fabricated before receipt of the approved register.
- Public provider documentation review identified separate LiveAvatar subscription/credits and the ElevenLabs Zero Retention restriction on voice-clone training. No account setup, purchase, clone or provider call occurred.
- Source-level Render audit found no Render API call in the inspected public site runtime. Owner and workflow hostnames differ. Live service status, stored data, other consumers and payer remain unverified pending read-only Render workspace access. No shutdown was performed.

## 22 December 2026 — Core PR #91–#93 and final synthetic Qdrant restore

- Core PR #91 preserved sanitized Docker controller exec diagnostics; PR #92 corrected controller script staging outside the `/work` tmpfs; PR #93 avoided unnecessary snapshot export after a successful synthetic restore. PR #93 is the current Core main merge commit `379492205e3827cff9e4101bf235a10d84a95312`.
- The final local synthetic Qdrant restore passed (run `20261222T100155Z-cc9d78e9`): Qdrant 1.19.1 source/target, green restored target, 3/3 points, dimension 8, Cosine, snapshot 8,539,136 bytes, SHA-256 `ef49c937575563e9773422a164a85b22e97a4a1dc2987f2f04fb775986e79c89`. Disposable containers/network cleaned; operator Qdrant not contacted. Historic private snapshot recovery and operational backup gates remain open.


## 23 December 2026 — all-repository PR closeout and issue tracking

- Core PR #94 merged to current main `e92913983378945f569a67722635c4bd613a923b`, refreshing Cristian's guarded custom LiveAvatar LITE preparation. Post-merge CI #359 passed 673 tests in 8.63 seconds; PowerShell parse and Secret Scan #388 passed. Stale Core draft PR #82 was closed as superseded.
- Public site PR #1 merged to `f7920f9edd588f3b31dcc7b5c0bc3e5d7716f0f9`; removed unused Render URL build variable and Vite local Core proxy, added PR CI and lint-before-deploy. Site CI #2 and Namecheap deployment #8 passed.
- Site install reported 14 npm audit advisories (10 moderate, 2 high, 2 critical); site issue #3 created for dependency-path triage.
- Investor Demos had no open PR and remains at `4ff68136758be7011ad08a9d12709d607677d0a8`; latest available CI reported 72/72 tests and Secret Scan passed.
- Knowledge Hub PR #41 merged at `d8c79034424b39dab8bda3b804d6529c30051ebf`.
- Verified zero open PRs across all four repositories. Created and assigned remaining work issues: Core #95–#98, Investor #26–#27, Site #2–#3 and Knowledge Hub #42.
- Canonical register: `09_TRACKING/2026-12-23_REPOSITORY_ISSUE_REGISTER.md`.

No owner account, private source, Render environment or budget data was accessed. No provider call, spend, media upload or Render shutdown occurred.


## 23 December 2026 — public-site npm advisory remediation

- The first updated Site CI reported 14 vulnerabilities: 10 moderate, 2 high and 2 critical. Diagnostic output identified vulnerable transitive packages, including `cross-spawn`, `minimatch`, `semver`, `source-map-js`, `zod`, the Vite stack and ESLint/TypeScript-ESLint dependencies.
- The site package lock was updated using non-forced npm audit remediation; root dependency ranges were not changed.
- Updated lock versions include Vite 8.4.5, cross-spawn 7.1.2, minimatch 11.0.22, semver 6.3.2, source-map-js 1.3.0, Zod 4.6.7, ESLint 10.17.0 and typescript-eslint 8.77.0.
- Post-merge `npm ci` and `npm audit --audit-level=low` both report zero vulnerabilities. Lint/build pass; Namecheap deployment run #9 succeeds.
- Site PR #4 merged at `9c8de8941433a29d0d8ad2eeb333618202d552c9`; site issue #3 closed. Production-domain and accessibility smoke remains tracked in issue #2.


## 23 December 2026 — Avatar Guard standalone smoke fix merged

- Reconciled the operator-provided Avatar Guard logs: 4/5 checks passed; the LiveAvatar Sandbox default dry-run failed at import time with `ModuleNotFoundError: No module named 'src'` when invoked directly from a temporary worktree.
- Created Core issue #100 and merged Core PR #101 at `a9aada47d21df3f6544ff419ea4cd21751d16f05`. The two-file change adds script-relative repository-root import setup and a subprocess regression test from outside the repository with `PYTHONPATH`/LiveAvatar variables cleared.
- Core PR CI #361 passed 674 tests in 9.62 seconds; PowerShell parser passed; Secret Scan #390 passed. Issue #100 auto-closed. No provider request, real participant media, account access, purchase or production setting was touched.


## 23 December 2026 — Core main post-merge verification

- Post-merge Core CI run #362 on `a9aada47d21df3f6544ff419ea4cd21751d16f05` passed 674 tests in 7.20 seconds; PowerShell parsing passed; post-merge Secret Scan #391 passed.
- The direct-file LiveAvatar Sandbox dry-run regression is covered on merged Core main. The real provider/avatar/browser integration remains separate and gated.
