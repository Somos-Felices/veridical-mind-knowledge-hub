# Core Engineering and Evidence-Governed Engine — Blockers and Dependencies

**Updated:** 23 December 2026.

## Engineering gates

1. Re-run the repository-owned synthetic OpenAI Investor/Core E2E from the current Core main on the local Windows machine with loopback Qdrant. The previous pass predates PR #35/#36.
2. Complete local report-integrity verification for the existing purpose-bound owner-evaluation report and confirm the private worksheet remains available for human answer/source/locator review.
3. For any fresh real-corpus OpenAI evaluation, verify the exact existing owner-evaluation scope manifest has `allow_external_provider=true`, a non-empty provider approval reference, and point-level purpose markers that match. Stop if any field or latest owner direction is conflicting. Never edit source permissions or manifests to force the run.
4. Do not run real-corpus material through Investor routes: those routes are synthetic-only.

## Owner / human gates

- Q36 source-owner/curator adjudication against the original available source material.
- Independent reviewer designated by Cristian; confidentiality terms; founder-designated secure channel; actual quote and written spending approval before any engagement.
- A separate development set using distinct source records. Any source beyond the exact first approved five-line set needs written approval first. Do not reuse the frozen 20-case evaluation as an independent holdout.
- Independently labelled acceptance holdout, written P0 milestone definitions and Cristian's formal acceptance/disposition.
- Positive real-corpus Investor access remains prohibited until source permissions and Investor audience permissions are separately recorded.

## Evidence discipline

The 18/20 result is a development result, not an independent acceptance pass. No threshold tuning, label changes, source-scope expansion or metadata promotion is permitted to make acceptance appear complete. No full P0 acceptance or production readiness is claimed until each gate has dated evidence.


## 23 December 2026 — active GitHub issue references

- [Core #95](https://github.com/Somos-Felices/veridical-mind-core/issues/95): exact 38-record register and source/version/hash/locator/Qdrant mapping, frozen 60-case benchmark/holdout, owner and independent reviews, final P0 disposition.
- [Core #96](https://github.com/Somos-Felices/veridical-mind-core/issues/96): Core owner session route, TTS/LITE pipeline, A/B/C media suppression and cancellation/failure integration tests.
- [Core #97](https://github.com/Somos-Felices/veridical-mind-core/issues/97): historical private Qdrant restore and backup encryption/ACL/schedule/retention/RPO/RTO.
- [Core #98](https://github.com/Somos-Felices/veridical-mind-core/issues/98): local bilingual TTS assets, licensing, offline execution and human quality review.

Core PR #94 has merged on current main; the older draft PR #82 is closed as superseded. Current main passed 673 tests, PowerShell parse and Secret Scan. No private sources or provider sessions were used.


## 23 December 2026 — repository issue closeout

- [Core #95](https://github.com/Somos-Felices/veridical-mind-core/issues/95) — source register and P0 60-case acceptance.
- [Core #96](https://github.com/Somos-Felices/veridical-mind-core/issues/96) — live Cristian avatar Core integration.
- [Core #97](https://github.com/Somos-Felices/veridical-mind-core/issues/97) — Qdrant private restore and operational backups.
- [Core #98](https://github.com/Somos-Felices/veridical-mind-core/issues/98) — offline bilingual TTS assets/license/quality review.
- [Core #99](https://github.com/Somos-Felices/veridical-mind-core/issues/99) — Render service data/dependency/billing audit before any stop decision.

Core PR #94 is merged on current main; old draft PR #82 is closed as superseded. Core post-merge CI passed 673 tests; PowerShell parse and Secret Scan passed. P0 remains OPEN. No private-source run or provider call is claimed.
