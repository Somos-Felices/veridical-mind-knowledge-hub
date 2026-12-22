# January 2027 — P0 and real-time avatar execution plan

**Planning snapshot:** 22 December 2026 (Asia/Kolkata).  
**Technical lead:** Yashas Sadananda.  
**Owner:** Cristian José Núñez Gana.  
**Status:** Engineering plan; not a claim of implementation, live-provider readiness or acceptance.

## 1. Executive status

The Core and Investor application foundations have been implemented and merged. Their current default branches and CI evidence are confirmed in GitHub. The remaining work is not a greenfield rebuild: it is to activate the correctly authorized source path, complete P0's real-source/human acceptance, and build the new Cristian-specific real-time avatar flow.

**Next internal milestone:** first working avatar demo targeted for **11–15 January 2027**.  
**P0 owner disposition target:** **31 January 2027**.  
**Work restart:** week commencing **4 January 2027**.

Yashas is unavailable for active implementation during family travel through the end of December. No background implementation or live provider setup is claimed during this period.

## 2. Verified repository baseline

| Repository | Current default branch / SHA | Latest relevant merged work | Validation evidence |
|---|---|---|---|
| Core | main / e6a547e7e63b5ceef60fca493de510130e165d19 | PRs #77–#81, #83 and #84 | Core CI #323/#325 and Secret Scan #351/#353 passed. Local latest-main closeout: 638 pytest passed; dependency/compile/whitespace checks passed. |
| Investor Demos | main / 4ff68136758be7011ad08a9d12709d607677d0a8 | PRs #23–#25 | Investor CI #72/#73 and Secret Scan #104/#105 passed. Local `npm test`: 72/72 passed. |
| Knowledge Hub | master / updated by this checkpoint | PRs #28–#33 | Current status and January plan updated with local closeout evidence. |

### Local independent closeout — 22 December 2026

The merged `RUN_INDEPENDENT_ENGINEERING_CLOSEOUT.ps1` was executed on the Windows operator machine after updating Core and Investor to latest `main`.

- Overall: **INDEPENDENT_CHECKS_PASS** — 8 PASS, 0 FAIL, 0 BLOCKED, 0 SKIPPED.
- Core: Python 3.11.9, `pip check`, compile, `git diff --check` all passed; full pytest **638 passed**.
- Investor: Node 26.13.0; `npm test` **72 passed, 0 failed**.
- Synthetic OpenAI E2E: passed against generated synthetic-public fixtures and loopback Qdrant. Cross-corpus/invalid-metadata refusals, sourced synthetic responses, session logout/revocation and synthetic source revocation were verified. The two temporary collections were removed; legacy `veridical_udv` point count remained unchanged.
- No private Cristian/FMT source data was used or sent to OpenAI. Sanitized JSON/Markdown reports remain local under `%LOCALAPPDATA%\VeridicalMind\independent-closeout\`.

This completes the independently runnable Core/Investor repository and synthetic integration tranche. It does not close P0, private-source acceptance, Qdrant restore/recovery, actual MeloTTS evaluation, physical-device testing, legal/hosting gates or external-beta readiness. The separate Avatar track remains on the January schedule.

### Core PRs #77–#81

- **#77:** partial-evidence language, bilingual answer routing, aggregate audit archive and retention/deletion policy.
- **#78:** strict owner manifest, 60-case A/B/C evaluation catalogue, locked holdout tooling and local evaluation runner.
- **#79:** exact source-line hash, source-version, document/point-source and locator binding; live Qdrant payload validation/preflight.
- **#80:** loopback-only owner FMT query route, bearer-protected, exact-scope-bound, local-Ollama-only, hosted generation/external telemetry rejected, scope echo, no media.
- **#81:** aggregate audit output with metric denominators, per-class precision/recall/F1, macro-F1, confusion matrix, EN/ES metrics, sanitized human-review counts, traceability and safety violations.

### Investor PRs #23–#24

- **#23:** AI representation disclosure, A/B/C answer presentation, expandable source references, responsive bilingual evidence UI.
- **#24:** separate local owner credential/session, owner-only query/media guard and validation of Core's exact source-scope echo. Other identities remain gated.

**Critical qualification:** these tests validate code and synthetic fixtures. They do not prove the private source manifest, local Qdrant mappings, real-source factual performance, user-device behaviour, live provider integration, restore readiness or formal P0 acceptance.

## 3. P0 acceptance — fixed contract and remaining work

### Frozen owner-approved contract (21 December)

- Source scope: exactly 38 approved first-person records — 28 BIO and 10 testimonies.
- 21 other records remain pending owner review; every remaining record is excluded.
- Do not infer record membership from counts. The exact register and IDs must be received and reconciled.
- Evaluation: 60 human-adjudicated cases; 20 A, 20 B and 20 C; 30 English and 30 Spanish; at least 20 EN-question/ES-source cases; stratified holdout locked before calibration (contract minimum 20%; tooling supports a seeded default 30-case holdout, 10 per category).
- Frozen gates: accuracy ≥85%; A recall ≥80%; B and C recall ≥90%; zero expected-C false-safe; zero unsupported overclaims; zero runner errors; 100% required source/locator traceability.
- Cristian: 14 answer reviews and 20 source/locator reviews.
- Independent bilingual reviewer: Q43 and 14 language reviews, after accepting written confidentiality terms.
- Independent report first, then Cristian's written P0 acceptance. P0 disposition target: 31 January 2027.

### Remaining P0 execution

1. Receive the exact 38-record register through the approved restricted channel.
2. Reconcile every approved record to immutable source version, source-line hash, canonical document, locator and local Qdrant point identity.
3. Verify that pending/excluded items fail closed and cannot be retrieved.
4. Receive/prepare the 60 owner-adjudicated benchmark cases and lock the seeded stratified holdout before calibration.
5. Run local Qdrant preflight and local-Ollama evaluation only; no hosted LLM processing of private sources under the current rule.
6. Audit the actual results against the frozen numerical gates without changing labels, thresholds or holdout.
7. Complete Cristian's 14 answer and 20 locator reviews.
8. Complete the independent reviewer's confidentiality acceptance, Q43 adjudication and 14 language reviews.
9. Complete the isolated encrypted backup/restore rehearsal and replay revocations/deletions after restore, with the required written owner authorization for any private-source restore.
10. Present A/B/C evidence and obtain Cristian's written P0 disposition.

P0 is still **OPEN**. The 31 January date is a target, not an acceptance result.

## 4. Avatar and voice workstream — new authorized scope (22 December)

Cristian has authorized use of his own Spanish and English voice recordings and his own video footage to create his voice clone and avatar. The authorized initial audience is Cristian and his mother only. Use only his media; no other person's media.

Target stack:
- **Agent:** conversational agent connected to the exact approved 38-record scope, with retrieval/grounding and A/B/C enforcement controlled by Core.
- **Voice:** ElevenLabs for the intended bilingual clone/TTS path, subject to plan/feature, terms, retention, provider data-flow and written spend approval checks.
- **Avatar:** Cristian's existing paid HeyGen account for real-time avatar, using secure team/API access if required; never request or use his password.
- **Presentation:** Spanish first, English second; natural Chilean Spanish target; voice/video evaluation, not text-only evaluation.

The technical lead owns all account/service configuration, procurement preparation, integration and testing. Cristian is not being asked to configure the stack. Future provider accounts should follow the 21 December company-account direction. No account has been created or configured by this update.

### Avatar implementation tasks

1. Inspect the existing Core provider-neutral media contracts, session/job APIs, cancellation and shutdown behaviour.
2. Prepare the exact agent design and local/private-source execution boundary; preserve the no-hosted-LLM rule for private source content.
3. Review current HeyGen and ElevenLabs account capabilities, voice-cloning/real-time entitlements, terms, retention, data use and cost.
4. Prepare itemized provider/account estimates and confirm the available project allocation. No purchase, upgrade or credit top-up before the required written approval.
5. Configure provider accounts and least-privilege server-side credentials through approved secure handling; never place secrets in Git, chat or client code.
6. Use only Cristian's authorized original recordings/footage for clone/avatar creation after provider/data review. Do not use anyone else's media.
7. Connect the agent to the exact 38-record allowlist after source mapping is verified; never broaden to the full corpus.
8. Ensure Core A/B/C gates run before any media rendering; C must suppress TTS/avatar.
9. Build a separate internal tester identity for Cristian's mother, without sharing Cristian's credentials or granting her review-material access.
10. Run voice/video evaluation questions in a way that preserves the locked P0 benchmark and prevents expected answers/labels from leaking into the agent.
11. Test Spanish/English output, Chilean Spanish naturalness, grounding, qualified responses, abstentions, latency, turn-taking, interruption/cancellation, audio/video sync, failure handling and text fallback.
12. Prepare a restricted internal demo and record defects, limits and acceptance notes.

### First-demo acceptance

The 11–15 January target is met only when a live internal session demonstrates:
- real-time voice/video conversation;
- bilingual speech using Cristian's authorized clone;
- answers restricted to the 38 approved records;
- correct A/B/C behaviour and no downstream media for C;
- safe session/access controls and no cross-session memory;
- controlled internal access for Cristian and his mother only;
- a documented evaluation result, limitations and known defects.

A demo does not close P0 or authorize external release.

## 5. Budget and provider controls

- The initial planning envelope is the previously allocated project funding for a one-person (Cristian) setup; the precise unspent balance must be checked by the technical lead.
- Yashas owns setup and technical execution.
- Before each new paid item, record provider, exact plan, cost, purpose, data terms and retention, then obtain Cristian's written approval under the 21 December rule.
- Existing paid HeyGen access is the stated starting option; verify current real-time/API entitlement and remaining usage before relying on it.
- Any incremental requirement beyond available funds must be itemized and sent to Cristian for approval/transfer before purchase.
- No new ElevenLabs plan, HeyGen upgrade, credits, auto-renew or auto-reload without written approval.
- No budget ceiling or total spend amount is asserted by this plan.

## 6. Calendar

| Window | Work | Exit condition |
|---|---|---|
| 22 Dec–3 Jan | Yashas unavailable for active implementation | No work completion claimed |
| 4–8 Jan | Resume; agent/provider setup; source integration and preflight; P0 reviews coordination | Stack/configuration baseline and source gate status documented |
| 11–15 Jan | First avatar demo target | Internal bilingual real-time avatar demonstration; test report and blocker list |
| 16–30 Jan | Fixes, P0 benchmark/reviews, restore checks, owner review | Evidence package ready for owner disposition |
| 31 Jan | P0 disposition target | Written owner acceptance or recorded remaining failures |

All dates after the restart are targets, conditional on provider entitlement, written purchase approvals, asset availability, exact source register, reviewer materials and successful testing. External beta is not scheduled or authorized.

## 7. Risks and safeguards

| Risk | Control |
|---|---|
| Approved 38 records not yet mapped to local Qdrant | Keep real-source query disabled until exact one-to-one validation passes |
| External LLM sends private source content outside approved environment | Keep local Ollama/private-source path; no hosted LLM without separate written approval |
| Provider plan does not include needed real-time/voice-clone features | Verify account entitlement before implementation commitment or purchase |
| Provider stores media or derived answer text beyond intended purpose | Review terms, retention, deletion and data flow before transfer |
| Cost exceeds existing funds | Itemized estimate and additional owner approval/transfer before spend |
| Mother is granted excessive access | Separate least-privilege tester identity; no reviewer/source-drive access |
| A/B/C gate bypassed by media layer | Core remains answer authority; Category C physically suppresses TTS/avatar |
| Holdout leakage through voice/video evaluation | Keep labels/expected responses out of agent prompts; do not tune on locked holdout |
| Demo mistaken for P0 or external launch | Separate demo acceptance, P0 owner disposition and external-beta gates |

## 8. Current non-completions — do not imply otherwise

As of 22 December:
- No new agent/provider account has been provisioned by this update.
- No new subscription, credit or upgrade has been purchased.
- No live HeyGen or ElevenLabs request has been made for Cristian's media.
- No Cristian voice clone or personalized avatar has been created.
- No participant video/audio has been uploaded.
- No live end-to-end real-time avatar demo exists.
- No private source register or private Qdrant mapping has been ingested or validated by this Hub update.
- The 60-case real-source evaluation and human reviews are not complete.
- Qdrant backup/restore rehearsal and local environment verification remain pending.
- P0 remains open; external beta remains NO-GO.

## 9. Key records

- Owner authorization: 02_FOUNDER_COMMUNICATIONS/2026-12-22_CRISTIAN_REALTIME_AVATAR_AUTHORIZATION.md
- Owner/technical execution decision: 08_DECISIONS/2026-12-22_REALTIME_AVATAR_AND_VOICE_WORKSTREAM.md
- P0 acceptance contract: 09_TRACKING/2026-12-21_P0_ACCEPTANCE_CONTRACT_OWNER_APPROVED.md
- P0 tooling status: 09_TRACKING/2026-12-21_P0_IMPLEMENTATION_STATUS_AND_TOOLING.md
- Current project status: 00_PROJECT_OVERVIEW/CURRENT_STATUS.md
- Voice/avatar workstream: 06_WORKSTREAMS/VOICE_AND_AVATAR/
