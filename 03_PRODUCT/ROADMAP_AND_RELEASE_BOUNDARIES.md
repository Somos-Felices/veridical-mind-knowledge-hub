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

## Superseding owner direction — 21 December 2026

Cristian approved the sequence and set **31 January 2027** as the P0 disposition target. This is not an external-beta go-live date.

### P0
- Owner-approved/frozen contract: holdout accuracy ≥85%, A recall ≥80%, B/C recall ≥90%, zero expected-C false-safe, zero unsupported factual overclaims, zero runner errors, 100% required source/locator traceability, full human review and A/B/C demonstration.
- Approved scope is 38 first-person records (28 BIO, 10 testimonies); 21 pending review; remainder excluded. Exact register/IDs are pending. No source processing until record-level register/hash/version/locator reconciliation.
- Cristian conducts 14 answer and 20 source/locator reviews. Independent bilingual reviewer performs Q43 and 14 language reviews after accepting confidentiality terms.
- Restricted Drive under Cristian's account is the only permitted location for review materials, raw traces and source inventory. No email attachments, GitHub, WhatsApp or AI tools.
- Reviewer report first; Cristian's written email disposition last.

### Initial Cristian/FMT slice
- Approved as text-first with expandable citations, explanatory Category C abstention and explicit Category B separation of established and missing facts.
- Exact AI disclosure: “This is an AI representation of Cristian based on approved sources. It is not Cristian himself.”
- Real-source Investor journey is local/internal, Cristian-only, and only for records in the received register until P0 acceptance. Keep route disabled until register, manifest and owner-only access are verified. All other integration tests synthetic.
- Responsive web only; no native app. iPhone Safari and Android Chrome; portrait first. Landscape/tablet nice-to-have. Accessibility: readable contrast, scalable text, labeled controls.
- Spanish first, English second; natural Chilean Spanish target. Real-time conversational avatar is a later target; first slice text-first.
- Other identities remain inactive until Cristian/FMT acceptance.

### Privacy/operations
- Temporary session data ≤24h; aggregate audit 12 months; deletion requests ≤7 days; backups 30 days.
- Backups local/encrypted, access limited to Cristian and Yashas; RPO 24h/RTO 48h.
- Any private-source restore needs Cristian's written approval; reapply deletion/revocations after restore.
- Hosting region pending legal data-location review; future company infrastructure/provider accounts belong to Veridical Mind SpA and credentials to Cristian.
- No spending without itemized written estimate and per-item approval; monthly ceiling pending.

### Later external beta/legal gates
- Individual accounts, admin-managed invitations, administrator MFA, roles, per-identity grants, expiry/revocation and admin audit; initial cohort about 10. Identity provider/persistence vendor not chosen.
- Legal agreement must match the P0 acceptance contract and include IP assignment. No executed agreement is evidenced.
- No clinical reviewer named; no clinical claims until reviewer appointed and reviewed.
