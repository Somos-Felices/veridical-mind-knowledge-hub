# Testing and Runtime Evidence

## Reported baselines (not rerun here)
- The 6 Dec Knowledge Hub context reports Core 272 tests and Investor 33 tests.
- A 4 Dec Engineering Acceptance Report lists Core 263 and Investor 30; synthetic Core/Investor subprocess E2E was blocked on HTTP health.
- Historical Sprint 1 reports 71 tests, 8 public-source documents, 24 UDVs and six queries that all reached Category B under development configuration.

These counts cover different revisions/scopes and must not be collapsed into one result. This Hub review did not run the local application suites.

## What automated tests exercise
Core suites cover source governance, ingestion validation, retrieval filtering/isolation, MCG classification, Category C suppression, MRM and provider contracts. Investor tests cover auth/session, limits, proxying, sanitisation and mocked media adapter behaviour.

## What they do not establish
- Owner approval of personal/canonical sources.
- Real-corpus factual accuracy or claim/locator support.
- Live OpenAI generation.
- Participant voice/likeness permission.
- Live provider-backed synchronized browser playback.
- Production hosting, privacy/processor contracts, retention/deletion and backup/restore.
- Formal owner acceptance of each phase.

A valid acceptance record states commit, command, environment, corpus manifest/version, test count, real vs synthetic data and provider calls, with limitations.

## 22 December 2026 — latest merged Core/Investor validation snapshot

Live default-branch refs were checked:
- Core main: `b6103d3b1cfd24c288b0f6b98ced91e50d4f4d82`.
- Investor main: `247f65c2afb267fa75c51776ab8342acf39c9b79`.

Core PRs #77–#81 are merged. PR #80 validated head passed 634 tests; PR #81 validated head passed 638 tests; Secret Scan passed on both. The PR series adds bilingual/partial-evidence handling, strict 38-record/60-case P0 tooling, exact evidence-to-Qdrant mapping, local owner-only FMT query route and full aggregate audit metrics.

Investor PRs #23–#24 are merged. PR #24 validated head passed 71 tests and Secret Scan. The PR series adds exact representation disclosure, A/B/C/source-reference UI and a separate local Cristian owner credential/session with exact Core scope-echo validation.

Qualification: these are GitHub PR-head CI results and synthetic-fixture coverage. No private source or local Qdrant was accessed in this GitHub check. No local Windows evaluation, live provider request, owner-media upload, voice clone, personalized avatar, Qdrant restore rehearsal or formal P0 acceptance is claimed.


## 23 December 2026 — latest merged-main evidence

| Repository | Commit | Verification | Result |
|---|---|---|---|
| Core | `e92913983378945f569a67722635c4bd613a923b` | Core CI #359 | **673 tests passed in 8.63 seconds** |
| Core | same | PowerShell parse / Secret Scan #388 | Passed |
| Investor Demos | `4ff68136758be7011ad08a9d12709d607677d0a8` | Latest reviewed application CI / Secret Scan | **72/72 tests passed**; scan passed |
| Public site | `9c8de8941433a29d0d8ad2eeb333618202d552c9` | Site CI #8 | `npm ci`, `npm audit --audit-level=low`, lint and production build passed; **0 vulnerabilities** |
| Public site | same | Namecheap deploy #9 | FTPS deployment succeeded |
| Knowledge Hub | `master` | PR #41/#43 and subsequent doc sync | Documentation-only; no runtime suite is configured/claimed |

### Verification boundaries

- Core tests are repository CI tests and synthetic fixtures. They do not establish the 38-record owner source mapping, real FMT accuracy, provider entitlement, or P0 acceptance.
- Investor tests use mocked media/provider paths. The production media provider remains unregistered and reports `provider_not_configured`.
- The public site has no automated component-test suite; Site CI runs dependency audit, lint and build. Manual production-domain, responsive and accessibility smoke is still open in site issue #2.
- The successful synthetic Qdrant restore on 22 Dec does not close historical private backup recovery; see Core issue #97.
- No live provider request, private-source operation, owner media upload, Render stop, or external beta was performed in these CI checks.

Active issues are cross-referenced in `09_TRACKING/2026-12-23_REPOSITORY_ISSUE_REGISTER.md`.
