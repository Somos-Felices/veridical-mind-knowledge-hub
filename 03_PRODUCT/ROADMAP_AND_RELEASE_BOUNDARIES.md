# Roadmap and Release Boundaries

The 28 November End-to-End Development Plan sequences baseline lock, infrastructure, participant consent/onboarding, corpus engineering, real-corpus Core vertical slice, application/multi-avatar orchestration, voice integration, visual avatar, four-identity end-to-end acceptance, deployment/beta readiness and release decision.

A 30 November blueprint also records a 31 December beta-ready-candidate ambition, while the 28 November plan targets a February 2027 controlled POC (15 February provisional). These are different release classes. Neither equals a public production launch or SLA. The current controlling date needs an explicit owner decision.

## Latest dependency-led priorities
1. Obtain approval for the defined canonical source subset for private local answer evaluation.
2. Keep all records ADMIN_PRIVADO, preserve NULL correction targets, unresolved Miami variants and pending inferred correction links.
3. Capture reproducible staging evidence (manifest digest, run, Core commit, runtime and collection/point counts) without exposing personal content.
4. Run real-evidence supported/qualified/abstain evaluation locally with no external API.
5. Complete per-identity consent, source/corpus, media and isolation validation.
6. Complete provider/data-retention review and live browser E2E.
7. Close hosting, processor, retention/deletion, backup/restore and incident gates before beta/production claims.

## Superseding owner direction — 19 December 2026

Cristian withdrew the 31 December 2026 beta-ready target as unrealistic. First complete the Cristian/FMT vertical slice and P0 owner/human acceptance in January 2027; downstream work depends on that acceptance and on approved source availability. There is no owner-approved external-beta date. Dates in proposals or earlier blueprints are planning candidates only, not commitments or launch authorization. The proposed 30 June 2027 external-beta candidate must not be treated as an approved go-live date.

Current engineering readiness is NO-GO for external beta. The frozen 20-case result remains 18/20, accuracy 0.9000, macro-F1 0.9028 and Category A recall 0.7143; it is not passed under the proposed 0.90 per-class recall floor. Human answer/source/locator/language review, Q43 independent adjudication, exact approved source/version/locator mapping, written P0 disposition, Qdrant restore acceptance, external identity/admin controls, backup/incident readiness and provider/cost approvals remain gates. See [Core's 20 December beta-readiness assessment](https://github.com/Somos-Felices/veridical-mind-core/blob/main/docs/BETA_READINESS_ASSESSMENT_2026-12-20.md).

Do not infer approval from a merged PR, green CI, a target date, or an enabled feature flag.