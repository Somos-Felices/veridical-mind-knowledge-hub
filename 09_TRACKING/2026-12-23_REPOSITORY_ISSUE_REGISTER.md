# Repository closeout and issue register — 23 December 2026

**Snapshot:** 23 December 2026 (Asia/Kolkata)  
**Scope:** Core, Investor Demos, public website and Knowledge Hub.  
**Purpose:** One source-linked place to see active pull requests, current heads, CI state and the remaining work tracked as GitHub issues.

## 1. Repository closeout

| Repository | Default branch | Current head | Open PRs | Latest disposition |
|---|---|---|---:|---|
| `Somos-Felices/veridical-mind-core` | `main` | `a9aada47d21df3f6544ff419ea4cd21751d16f05` | 0 | PR #101 merged; PR #94 merged; old PR #82 closed as superseded |
| `Somos-Felices/veridical-mind-investor-demos` | `main` | `4ff68136758be7011ad08a9d12709d607677d0a8` | 0 | No unmerged PRs |
| `Somos-Felices/somos-felices-site` | `main` | `9c8de8941433a29d0d8ad2eeb333618202d552c9` | 0 | PRs #1 and #4 merged; CI, npm audit and Namecheap deploy passed |
| `Somos-Felices/veridical-mind-knowledge-hub` | `master` | current master (PR #45 merged) | 0 | PRs #41, #43, #44 and #45 merged; final Core CI evidence and issue register synchronized |

**Open pull requests across the four repositories after this closeout: zero.** Core PR #101's test-runner fix and this Knowledge Hub status synchronization are both merged.

### Pull-request dispositions

- Core PR #101 — [merged](https://github.com/Somos-Felices/veridical-mind-core/pull/101) at `a9aada47d21df3f6544ff419ea4cd21751d16f05`; resolves the Avatar Guard dry-run import failure by deriving the repo root from the script path, and adds an external-working-directory regression test with `PYTHONPATH` and LiveAvatar environment variables removed. PR CI #361 passed **674 tests in 9.62 seconds**, PowerShell parse passed, and Secret Scan #390 passed. Issue #100 closed automatically.
- Core PR #94 — [merged](https://github.com/Somos-Felices/veridical-mind-core/pull/94). Refreshes the Cristian custom LiveAvatar LITE configuration and readiness path directly onto current Core `main`. Post-merge Core CI run #359 passed **673 tests in 8.63 seconds**; PowerShell parse passed; Secret Scan run #388 passed.
- Core PR #82 — [closed as superseded](https://github.com/Somos-Felices/veridical-mind-core/pull/82). Its 12-file change set was refreshed onto current main and merged through PR #94. The old branch reference remains inactive; the available GitHub action set here supports closing the PR but does not expose branch deletion.
- Public site PR #1 — [merged](https://github.com/Somos-Felices/somos-felices-site/pull/1). Removes the unused Render build variable and local Core proxy, adds pull-request lint/build CI, updates README, and adds lint before FTPS deployment. Site CI run #2 and deploy run #8 succeeded.
- Public site PR #4 — [merged](https://github.com/Somos-Felices/somos-felices-site/pull/4). Updates the package lock to compatible patched dependency versions; post-merge Site CI run #8 and Namecheap deploy run #9 succeeded.
- Knowledge Hub PR #41 — [merged](https://github.com/Somos-Felices/veridical-mind-knowledge-hub/pull/41). Captures Cristian's 23 December account/source/Render follow-up and the initial P0/provider/Render preparation.
- Investor Demos had no open PRs during this audit.

Historical remote branches associated with earlier work are retained as inactive history; no active review request is attached to them. Do not treat a stale branch ref as a pending PR or merge-ready change.

## 2. CI and deployment evidence

### Core
- PR #94 refreshed branch CI: **673 passed**, PowerShell parser passed, full-history Secret Scan passed.
- Post-merge Core CI run #359 on the PR #94 merge head: **673 passed in 8.63 seconds**, PowerShell parse passed; Secret Scan #388 passed.
- Post-merge Core CI run #362 on current Core `main` (`a9aada47d21df3f6544ff419ea4cd21751d16f05`): **674 passed in 7.20 seconds**, PowerShell parse passed; Secret Scan #391 passed.

### Investor Demos
- Current main remains `4ff68136758be7011ad08a9d12709d607677d0a8`.
- Latest reviewed Investor CI baseline: **72/72 tests passed**; full-history Secret Scan passed.
- Production media adapter remains unregistered; current production media state is `provider_not_configured`.

### Public website
- Current main: `9c8de8941433a29d0d8ad2eeb333618202d552c9`.
- Site CI run #2 passed lint and TypeScript/Vite production build.
- Namecheap deploy run #8 passed, including FTPS deployment.
- Runtime is a static React site. The unused `VITE_API_BASE_URL` pointing at Render and unused local Vite `/api` proxy were removed.
- The initial `npm ci` reported 14 advisories (10 moderate, 2 high, 2 critical). The lockfile was updated without `--force`; `npm ci` and `npm audit --audit-level=low` now pass with **0 vulnerabilities**, followed by lint/build and successful Namecheap deployment.

### Knowledge Hub
- Current master has PR #41 and PR #43 merged, with later documentation-only closeout synchronizations also committed.
- The Hub remains documentation/memory infrastructure, not a runtime service.

## 3. Active GitHub issue register

### Core

| Issue | Workstream | State / dependency |
|---|---|---|
| [#100 — Avatar Guard smoke-script direct execution](https://github.com/Somos-Felices/veridical-mind-core/issues/100) | Test tooling | **CLOSED 23 Dec** — fixed in PR #101; external-CWD regression test and full Core CI passed |
| [#95 — P0 source register and 60-case acceptance](https://github.com/Somos-Felices/veridical-mind-core/issues/95) | P0 | Blocked on exact owner register/source content and restricted reviewer process; 60-slot allocation already prepared |
| [#96 — Complete Cristian avatar Core integration](https://github.com/Somos-Felices/veridical-mind-core/issues/96) | Voice/avatar | Core renderer/preparation layer is merged; live conversation route, Core TTS/render orchestration and failure/cancel E2E remain |
| [#97 — Qdrant private backup/recovery](https://github.com/Somos-Felices/veridical-mind-core/issues/97) | Operations | Synthetic restore passed; historic private snapshot recovery, encryption, ACL, schedule, retention and measured RPO/RTO remain |
| [#98 — Local bilingual TTS assets and evaluation](https://github.com/Somos-Felices/veridical-mind-core/issues/98) | Voice | Actual pinned EN/ES model assets, license review, offline execution and human listening/quality results remain |
| [#99 — Render Core service audit](https://github.com/Somos-Felices/veridical-mind-core/issues/99) | Operations | Read-only Render access required to inspect service, persistent data, other consumers and payer before any stop decision |

### Investor Demos

| Issue | Workstream | State / dependency |
|---|---|---|
| [#26 — Cristian/mother real-time browser path](https://github.com/Somos-Felices/veridical-mind-investor-demos/issues/26) | Voice/avatar | Production adapter, microphone/ASR, LiveKit transport, separate mother tester and live session controls remain |
| [#27 — External beta identity/durability/mobile gate](https://github.com/Somos-Felices/veridical-mind-investor-demos/issues/27) | Release/security | Individual accounts, admin MFA, roles, grants, durable shared state, deployment, privacy and physical-device acceptance remain |

### Public website

| Issue | Workstream | State / dependency |
|---|---|---|
| [#2 — Production deploy and responsive/accessibility smoke](https://github.com/Somos-Felices/somos-felices-site/issues/2) | Website | Deploy workflow passes; production/browser and accessibility smoke still needs recording |
| #3 — Triage npm advisories | Dependencies/security | **CLOSED 23 Dec** — lockfile updated to compatible patched versions; npm audit reports 0 vulnerabilities |

### Knowledge Hub

| Issue | Workstream | State / dependency |
|---|---|---|
| [#42 — Intake exact 38-record register and sync P0](https://github.com/Somos-Felices/veridical-mind-knowledge-hub/issues/42) | Documentation/governance | Triggered after the owner deposits the register in restricted Drive; no private source material belongs in Git |

## 4. Owner/access dependencies — not engineering tasks to fabricate

The following are still pending from Cristian or his restricted systems:

1. HeyGen and ElevenLabs named invitations (or scoped API key via restricted Drive) and actual workspace entitlements.
2. Exact 38-record approved source register and approved source artifacts/mappings in `VM P0 Review`.
3. Read-only Render workspace access to inspect service health, other consumers, persistent storage, logs and billing payer. The static-site code does not appear to call Render, but that does not prove no other service uses it.
4. Any incremental paid-plan/credit cost approval after exact account entitlements are inspected.

No new accounts were created, no password was requested, no provider keys were stored, no purchases/provider calls/media uploads occurred, and no Render service was stopped.

## 5. Release status

- P0: **OPEN** until the 38-record register, exact source mapping, frozen 60-case review/holdout, owner reviews, independent review and Cristian's written disposition are complete.
- Avatar: engineering preparation merged, but no live provider/avatar session is implemented or accepted.
- External beta: **NO-GO**. It remains separate from the 11–15 January internal avatar demo target.
- Budget: reconciled separately by Yashas; this register does not assert an unverified balance.

This register should be updated only when a dated repository, CI, owner, reviewer or operational artifact changes the evidence state.


## Resolved on 23 December 2026 — public-site dependency advisories

Public-site PR #4 merged to main at `9c8de8941433a29d0d8ad2eeb333618202d552c9`. The lockfile was refreshed with non-breaking compatible fixes (no `--force` and no direct package manifest changes). Post-fix `npm ci` and `npm audit --audit-level=low` both reported **0 vulnerabilities**; lint/build passed; Namecheap deployment run #9 succeeded. Site issue #3 is closed as completed. Site issue #2 remains open only for manual production-domain, responsive and accessibility smoke.


## Additional owner-dependent infrastructure item — Core #99

The Render service audit is now tracked in [Core #99](https://github.com/Somos-Felices/veridical-mind-core/issues/99). Static-site source review proves only that the public React site does not call Core at runtime. It does not prove that the Render service has no other callers, data or payer. Read-only Render workspace access remains required; no stop/delete action has been taken.


## 23 December 2026 — Avatar Guard follow-up defect and fix

The operator's Avatar Guard run on 22 December produced **4/5 PASS**: Core compilation, Core suite (651 on the older PR #82 worktree), whitespace check and Investor suite (72) passed. The only failure was the LiveAvatar Sandbox default dry-run, which raised `ModuleNotFoundError: No module named 'src'` when invoked by file path from a temporary worktree. This was an import-path defect, not a provider failure; no provider call was attempted.

- [Core issue #100](https://github.com/Somos-Felices/veridical-mind-core/issues/100) recorded the reproduction and is now **CLOSED**.
- [Core PR #101](https://github.com/Somos-Felices/veridical-mind-core/pull/101) merged at `a9aada47d21df3f6544ff419ea4cd21751d16f05`. It adds script-relative repository-root setup and a subprocess regression test launched from an external working directory with `PYTHONPATH`/LiveAvatar variables removed.
- Core CI #361 passed **674 tests in 9.62 seconds**, including the new direct-file smoke regression test; PowerShell parsing passed and Secret Scan #390 passed.
- Post-merge Core CI #362 on Core `main` also passed **674 tests in 7.20 seconds**, PowerShell parsing passed, and post-merge Secret Scan #391 passed. PR #94's separate 673-test evidence is for the earlier provider-configuration preparation.

The original stale PR #82 validation was not reused as proof of current-main behaviour; the refreshed PR #94 and separate PR #101 validations each ran on current-main-based branches.


## 23 December 2026 — latest Cristian clarification (supersedes earlier assumptions)

The later owner message is captured in 02_FOUNDER_COMMUNICATIONS/2026-12-23_CRISTIAN_LATEST_FOLLOWUP.md and 09_TRACKING/2026-12-23_CRISTIAN_FOLLOWUP_EXECUTION.md.

- **LiveAvatar:** first inspect the existing HeyGen plan and determine whether LiveAvatar has a free tier/trial for the first demo. The approximately US$50–80 remaining allocation does not cover the US$99 Essential option cited by the owner. Send an exact plan/cost before buying anything. At most one month, auto-renew off, and only after written approval. Do not assume Essential is necessary.
- **Voice:** Cristian will create and verify his own ElevenLabs Professional Voice Clone and share it. Yashas handles integration after access; Yashas must not create or verify the owner's clone.
- **Source register:** Cristian will upload the exact 38-record approved register to restricted VM P0 Review before 4 January. Source-grounded question wording and expected A/B/C labels cannot be finalized until the register and source content arrive.
- **Render:** Cristian will check whether the workspace is under his account and invite Yashas read-only if so. If Yashas created the service, inspect it directly. **No stop, suspend, deletion or removal** until service contents, dependencies, consumers and payer are verified and Cristian confirms the action.
- **Budget:** approximate remaining balance is US$50–80, not yet exact. Yashas owes the exact 4 January reconciliation with an expense breakdown and receipts/screenshots in the restricted Drive folder.

No new account, purchase, provider call, clone, media upload, register ingestion, Render shutdown or exact budget balance is claimed. January restart (week of 4 January), internal avatar demo target (11–15 January), and P0 owner-disposition target (31 January) remain unchanged. External beta remains unauthorized.



## 23 December 2026 — issue audit and budget issue added

After checking GitHub directly, the current active issue set is **10 open issues** and the four repositories have **0 open PRs**:

- Core: #95–#99 (5 open).
- Investor Demos: #26–#27 (2 open).
- Public site: #2 (1 open; #3 is closed).
- Knowledge Hub: #42 and [#46 — 4 January budget reconciliation](https://github.com/Somos-Felices/veridical-mind-knowledge-hub/issues/46) (2 open).

No duplicate mock-E2E issue was created because the existing Core and Investor test suites already cover most offline/mock lifecycle and A/B/C behavior. The production live path remains open under Core #96 and Investor #26. Core #96 and Investor #26 now have evidence-based comments describing what is already tested and what is still absent from production.

### Added preparation evidence

- [Public provider-plan research](09_TRACKING/2026-12-23_LIVEAVATAR_AND_ELEVENLABS_PUBLIC_PLAN_RESEARCH.md) documents current public LiveAvatar Free vs Essential plan boundaries and ElevenLabs PVC/ZRM limits.
- The owner's latest message was recorded in [the founder communication file](../02_FOUNDER_COMMUNICATIONS/2026-12-23_CRISTIAN_LATEST_FOLLOWUP.md).
- Budget reconciliation is now tracked explicitly in Hub issue #46; it is due 4 January and requires actual transfer/spend evidence and restricted-Drive receipts/screenshots. The approximate US$50–80 estimate is not an audited exact amount.

### Updated acceptance boundary

LiveAvatar Free can validate a short preset-avatar API path (10 credits/month; max one concurrent session; two-minute session cap; watermark). It does not provide the custom Cristian likeness. Essential is published at US$99/month and includes one 720p custom avatar; any paid one-month use requires exact account verification, itemized approval and auto-renew disabled. No provider activation or purchase is claimed.

Cristian will create and verify his Professional Voice Clone and share it. Private-source runtime TTS remains gated on actual ElevenLabs API permissions and a valid approved Zero Retention configuration; PVC creation/training itself is not ZRM-eligible.

Render remains read-only until the service/data/dependents/payer are established. Do not stop or delete anything before Cristian confirms the action. Source-specific 60-case drafting remains blocked on the approved register and source content. January dates remain 4 Jan restart, 11–15 Jan internal avatar target and 31 Jan P0 owner-disposition target. External beta remains NO-GO.
