# Current Project Status — Evidence Snapshot

**Snapshot date:** 19 December 2026 (Asia/Kolkata).  
**Authority:** Cristian's latest explicit owner decisions relayed on 19 December; current main-branch code; dated validation results.  
**Evidence qualification:** This is a reviewed repository/status snapshot, not a live deployment check. No Windows runtime, private environment secrets, local Qdrant data or participant-source files were accessed in this GitHub review.

## Current owner direction

Cristian's 19 December decisions are controlling for current implementation and supersede conflicting older release/provider plans:
- One complete Cristian/FMT vertical slice first, then replicate.
- The 31 December 2026 beta date is withdrawn as unrealistic.
- No changes to biography, first-person representation or language.
- Local/synthetic LLM processing only pending separate written approval. Future production provider account must be company-owned (Veridical Mind SpA), approved first-person text only, with hard cap and per-request logging.
- Evaluate ElevenLabs versus local voice. Cristian creates and verifies his own voice clone first; paid subscriptions remain on hold.
- Free HeyGen test-avatar spike only, synthetic data only. No participant footage or purchases.
- Shared access code is internal demo only. External beta needs individual accounts, roles, stronger admin auth, per-avatar permissions, session expiry and revocation.
- Stay local; research hosting options only.
- Session-only memory; no cross-session personal memory, raw audio/video retention, minimal audit logs and deletion on request.
- No medical/clinical claims until Cristian appoints the FMT reviewer.
- No purchases without a written provider/plan/cost/data-terms request and written approval; auto-renew and auto-reload off.
- Cristian owns permissions, participant revocation and emergency shutdown. Yashas owns technical operations, monitoring and backups.

See `08_DECISIONS/2026-12-19_CRISTIAN_OWNER_DECISIONS_AND_ENGINEERING_RESUMPTION.md`.

## Current repositories and engineering baseline

| Repository | Default branch / SHA | Reviewed state |
|---|---|---|
| Core | `main` / `dd3f2c98b4bce674a47550e1a66f1ab5d517543e` | 19 Dec review confirms provider factory defaults to `LLM_PROVIDER=off`, Category C suppression and a hosted-provider pause for real corpus. |
| Investor Demos | `main` / `175ad27d6235e728c661342ac0db66ab43b2b565` | 19 Dec review confirms shared-code internal demo, signed session cookie/rate limiting and media unavailable/provider_not_configured. |
| Knowledge Hub | `master` | Owner decision record authored on `codex/owner-decisions-resume-20261219`; not yet merged. |

Previously reported latest tests: Core 485 passed, Investor 41 passed, synthetic E2E passed. These are prior results, not a new test run from this GitHub review. The synthetic E2E tests plumbing and synthetic data only; it does not prove FMT corpus correctness, external-beta readiness or live media.

## P0 and FMT state

P0 formal acceptance remains **OPEN** pending independent adjudication and human validation. The FMT 20-case factual catalogue in Core remains `EVIDENCE_DEPENDENCY_UNAVAILABLE` because approved FMT source/version/locator references are absent. The synthetic adversarial suite is useful control evidence but does not count as FMT factual acceptance. Do not alter frozen labels, thresholds or evaluation data to force a pass.

The owner-evaluation script explicitly blocks real-corpus OpenAI processing under the current pause. Do not enable OpenAI for real first-person material, even where historic scope artifacts contain purpose-bound metadata. Local-only processing is the current route once the exact permitted source files, manifest and point mapping can be verified.

## Current FMT slice status

**Ready to implement on synthetic/local fixtures:** local pipeline, source governance, server-side identity routing, Category A/B/C control, Category C suppression, synthetic adversarial validation, internal demo session path, minimal audit and provider-neutral media contracts.

**Blocked by owner/source evidence:** production FMT factual acceptance until approved first-person source package and exact locators are available; any clinical claims until reviewer is named; provider-backed voice/avatar using participant assets; hosted LLM until separate written approval; external beta until individual-account/roles/admin/per-avatar/expiry/revocation requirements pass.

## Current operations

- Keep normal Core generation off.
- Remain local; no cloud resource provisioning or provider subscription.
- Maintain current internal demo as internal-only.
- No cross-session personal memory or raw A/V retention.
- Implement/verify deletion, backup and restore interactions before external beta.
- Emergency containment may disable an affected service/identity; restart requires Cristian's written approval.
- The incident/shutdown procedure is in the 19 December owner-decision record.

## Proposed engineering dates (not approved commitments)

| Target | Milestone |
|---|---|
| 15 Jan 2027 | P0 human review and owner disposition proposal |
| 29 Jan 2027 | P0 accepted baseline + approved FMT text/source freeze proposal |
| 26 Feb 2027 | Local FMT text vertical-slice proposal |
| 19 Mar 2027 | Synthetic/local voice and avatar evaluations |
| 9 Apr 2027 | FMT internal integration candidate |
| 30 Jun 2027 | External-beta readiness candidate |

All downstream dates depend on P0 acceptance in January, source availability, owner and reviewer response, and passing the corresponding acceptance gates. The dates are engineering proposals and have not been confirmed by Cristian.

## Historical snapshots

Older dated content below is retained as history and must not be treated as the current state where it conflicts with the 19 December owner update or current main-branch code.


## 19 December 2026 — PRs merged and CI verified

The continuation documentation has now been merged into the two application repositories:
- Core PR #46 merged to `main`: `f1dd1421ac7093a355a18786797e560c47d356c5`. Core CI and Secret Scan both passed on the PR head.
- Investor Demos PR #8 merged to `main`: `16af617ebd5e4e4c6e6985dfc06bd2cdf143b885`. Investor Application CI and Secret Scan both passed on the PR head.
- Knowledge Hub PR #19 was already merged to `master`.

These are documentation-only application PRs. Passing CI verifies repository checks, not local Qdrant factual FMT acceptance, external-beta readiness, production deployment or provider approval. No runtime tests against private local assets were possible through GitHub.
