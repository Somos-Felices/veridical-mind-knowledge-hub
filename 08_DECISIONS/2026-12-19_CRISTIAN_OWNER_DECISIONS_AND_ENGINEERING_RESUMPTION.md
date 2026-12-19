# Veridical Mind — Owner Decisions and Engineering Resumption

**Record date:** 19 December 2026 (Asia/Kolkata)  
**Authority:** Cristian's latest owner reply, relayed by Yashas on 19 December 2026.  
**Status:** Owner decisions recorded; engineering execution resumed under the gates below.  
**Scope:** Delivery planning, engineering controls, operations and the Cristian/FMT first vertical slice.  
**Confidentiality:** This document contains no patent comparison, patent memo, September independent technical proposal, proprietary patent mechanism details, participant raw source material, credentials or raw media.

## 1. Authority and supersession

Cristian's 19 December decisions are the current product/delivery direction for this workstream and supersede conflicting earlier plans. The 31 December 2026 beta date is explicitly withdrawn as unrealistic. One complete Cristian/FMT vertical slice must precede replication to the other identities. There are no current changes to biography, first-person representation or language.

Earlier records remain historical. Do not rewrite their original dates or claim that the newly proposed dates have been owner-approved. P0 acceptance and external release approvals remain distinct gates.

## 2. Owner-confirmed decisions (19 December 2026)

| ID | Area | Owner decision | Implementation boundary |
|---|---|---|---|
| VM-OWN-01 | Delivery sequence | One complete vertical slice first, then replicate. Cristian/FMT first. | No parallel rollout of four production identities ahead of accepted FMT slice. |
| VM-OWN-02 | Release schedule | 31 Dec beta date is no longer realistic. Engineering must propose revised dates based on P0 acceptance in January. | All dates below are engineering proposals only; Cristian has not approved them as commitments. |
| VM-OWN-03 | Identity/content | No changes to biography, first-person representation or language for now. | No editorial rewrites, new biographical claims or language changes in first slice. |
| VM-OWN-04 | LLM/data processing | Local/synthetic only until separate written approval. Future production account is company-owned by Veridical Mind SpA, approved first-person text only, hard cap and per-request logging. | Keep Core generation disabled by default. No real-corpus OpenAI or other hosted LLM processing. No API key or manifest flag can override this. |
| VM-OWN-05 | Voice | Evaluate ElevenLabs against local option. Cristian's voice first; Cristian creates and verifies his own clone. | No participant uploads or clone generation by engineering. No paid subscription. |
| VM-OWN-06 | Avatar | Free-plan HeyGen spike approved with provider test avatars and synthetic data only. | No participant footage, likeness uploads or purchases. |
| VM-OWN-07 | Access | Shared access code is accepted for internal demos. External beta requires individual accounts, roles, stronger admin authentication, per-avatar permissions, session expiry and revocation. | Do not expose shared-code internal demo as external beta. External identity/auth model is a build gate. |
| VM-OWN-08 | Hosting | Remain local. Engineering to prepare two hosting options with region, monthly cost and security notes. No purchase. | No cloud provisioning, subscriptions or migration. Cost estimates are indicative until re-quoted and approved. |
| VM-OWN-09 | Memory/privacy | Session-only; no cross-session personal memory; no raw audio/video retention; minimal audit logs; deletion on request. | Session-scoped data is cleared on logout/expiry; telemetry must not contain raw personal content. Backup and deletion interaction must be documented before deployment. |
| VM-OWN-10 | Clinical review | Cristian will name an FMT reviewer. Until appointed, no medical or clinical claims anywhere in the experience. | Prohibit medical/treatment/diagnostic/prevention claims and clinical efficacy implications. Reviewer appointment is not assumed. |
| VM-OWN-11 | Spending | No purchases without written purchase request specifying provider, plan, cost and data terms, followed by Cristian's written approval. Auto-renew and auto-reload off. Cristian will set monthly ceiling. | No paid plans, provider credits, cloud, domains or other project purchase without recorded approval. |
| VM-OWN-12 | Operations | Cristian owns approvals, participant revocations and emergency shutdown. Technical operations, monitoring and backups belong to Yashas. | Technical lead may take immediate temporary containment action during a suspected exposure; only Cristian approves restart/return to service. |

## 3. Non-negotiable processing gates

### 3.1 LLM and data

- Default runtime setting: `LLM_PROVIDER=off`.
- Local inference may be evaluated only on local resources and with the approved source scope.
- Hosted generation remains limited to isolated synthetic public test fixtures until Cristian issues separate explicit written approval.
- Future hosted production processing is limited to approved first-person text. No raw audio, video, non-approved corpora, other participants' content or inferred permissions.
- Future company-owned account must be under Veridical Mind SpA, not a personal account.
- Before activation, the written authorization must identify provider/account, exact corpus and source set, processing purpose, region/data terms, monthly hard cap, per-request log fields, retention/deletion and operator.
- Implement the authorization in reviewed code/configuration and tests. A secret/key, metadata flag, prior approval or engineering recommendation does not grant permission.

Per-request logging should be metadata-only: internal request/correlation ID, timestamp, provider/model, approved source-set reference, outcome, latency, usage units/cost where returned and cap decision. Never log API keys, raw prompt/response, raw source excerpts or participant audio/video. Provider request ID can be stored where returned, but must not be invented where unavailable.

### 3.2 Voice and avatar

- Voice work now is a comparative technical evaluation: ElevenLabs versus a local model, documented on synthetic/safe test material until Cristian creates and verifies his own clone.
- No paid ElevenLabs plan, Professional Voice Clone creation by an operator, or participant media upload is authorized.
- HeyGen free-plan spike is limited to provider test avatars and synthetic data. Check current free-plan quotas/terms at the time of use; no plan upgrade or paid credit.
- The production answer remains owned by Core. A media adapter may present only the approved Core answer; it must not answer independently or bypass Category C suppression.
- Media remains unavailable in production until provider choice, terms, consent, adapter integration and acceptance are separately approved.

### 3.3 Access, memory and deletion

- Internal demo can continue using the existing shared access-code model with short-lived signed sessions.
- External beta requires individual users, explicit roles, strong admin authentication, per-avatar authorization, session expiry, server-side revocation and audit of administrative actions.
- No cross-session personal memory. Session data must be scoped to the session and removed at logout/expiry.
- Do not persist raw audio/video. Minimal audit must omit raw queries, full answers, raw evidence and credentials.
- Deletion on request must cover active application stores, derived/cached records, provider copies where any are ever approved, and documented backup expiry/purge procedures. Do not claim a deletion is complete until each applicable layer is verified.

### 3.4 Clinical-claim guard

Until Cristian names the clinical reviewer and the review is complete:
- No medical, clinical, diagnostic, therapeutic, prevention, disease-treatment or clinical-effectiveness claims.
- No claims that FMT treats, cures, prevents or improves Alzheimer's or any other disease.
- FMT may only be described in non-clinical, source-grounded terms consistent with approved first-person material.
- When a question requests clinical advice or an unsupported clinical claim, the product must refuse/abstain safely rather than generate one.

## 4. Proposed engineering schedule — not owner-approved dates

The dates below are engineering planning proposals, conditional on P0 acceptance in January and timely availability of owner/reviewer inputs. They are not external release commitments.

| Proposed target | Work package | Exit evidence |
|---|---|---|
| 15 Jan 2027 | P0 human review and owner disposition | Independent Q43 adjudication; outstanding answer/source/locator/language reviews; documented acceptance or explicit list of remaining failures. |
| 29 Jan 2027 | P0 accepted baseline + FMT input freeze | Cristian's written P0 disposition; approved FMT first-person text/source manifest; biography/language unchanged; clinical claims disabled. |
| 26 Feb 2027 | FMT local text vertical slice | Local-only Core retrieval, provenance/locator checks, A/B/C behaviour, Category C suppression, session controls and end-to-end synthetic regression. Real corpus only if source permissions and owner approval are established. |
| 19 Mar 2027 | Provider evaluations | ElevenLabs versus local voice comparison; Cristian creates/verifies his own clone outside engineering control; HeyGen free test-avatar spike on synthetic data. No purchase or participant media transfer. |
| 9 Apr 2027 | FMT internal integration candidate | Core-to-Investor complete for approved text path, minimal audit, session-only behaviour, deletion and operational runbook tests. Media remains a separate gate. |
| 30 Jun 2027 | External-beta readiness candidate | Individual auth/roles, stronger admin auth, per-avatar controls, session revocation, hosting/security/privacy controls and formal owner go/no-go. |

If P0 acceptance moves, all downstream targets move. The external beta is not released on a calendar date alone. Each release requires the evidence, data permissions, security and owner approval specified above.

## 5. First FMT vertical slice — implementation scope

The first vertical slice should be delivered in this order:

1. P0 acceptance record and frozen baseline; do not retune or relabel the frozen evaluation set.
2. Approved Cristian first-person text package and exact corpus/source/locator manifest. Existing source data cannot be treated as approved solely because it is locally available or staged.
3. Local ingestion validation, immutable source versions, exact locator and claim/source provenance; source revocation/supersession must fail closed.
4. Server-side Cristian identity-to-corpus mapping, with no client-selected corpus or source.
5. Retrieval and Category A/B/C; Category C must physically suppress generation and any TTS/avatar call.
6. No medical/clinical claims. Preserve current biography, first-person voice and language.
7. Investor internal demo path with current shared code, short-lived session, server-side API key and no cross-session memory.
8. Synthetic-only media provider spikes; production media response remains unavailable until separately authorized.
9. Integration regression, security tests, restore/deletion checks and owner demonstration.

Do not load a new corpus or grant identity permissions to make a test pass. If owner-approved first-person text/manifest is not available or validated, keep the FMT factual cases blocked and continue only on synthetic or local non-production fixtures.

## 6. Technical operations, incident and shutdown

**Decision ownership**
- Cristian: source and participant approvals, participant revocation, emergency shutdown, purchase approval, clinical reviewer appointment and written restart authorization.
- Yashas: technical operations, monitoring, backup/restore execution, security remediation and incident evidence record.

**Incident triggers**
- Unauthorized identity/corpus access or cross-avatar evidence.
- Revoked participant material still retrievable or playable.
- Private material sent to an unapproved external provider.
- Exposed credentials, suspicious access, unexpected data retention or integrity failure.
- Raw audio/video stored contrary to policy.
- Any unsupported medical/clinical claim.

**Immediate containment**
1. Disable affected identity or ingress; if scope is uncertain, disable the whole affected application path.
2. Set Core generation to `off`; disable media adapters/jobs.
3. Revoke active sessions and block new logins.
4. Rotate suspected credentials and remove compromised provider access.
5. Isolate affected services/storage; preserve minimal evidence and do not destroy data during investigation.
6. Notify Cristian with UTC time, affected system/identity, observed impact, containment and decision needed.

**Evidence and privacy**
- Record incident ID, UTC timestamps, affected service/identity/corpus, request IDs where available, actions, decisions and resolution.
- Do not record passwords, API keys, raw prompts/responses, personal source excerpts, raw audio/video or transcript content in incident logs.

**Backups and restoration**
- Encrypt and access-restrict backups. Back up only approved application configuration and approved source data.
- No session memory, raw audio/video or unrestricted personal conversation logs in backups.
- Record backup timestamp and verify integrity.
- Before restoring, reapply source/participant revocations and deletions so removed material cannot reappear.
- Run restore, auth, corpus-isolation, revocation and regression checks before service recovery.

**Restart**
- Technical lead demonstrates cause containment, credential rotation, permission/source revalidation, deletion/revocation checks and passing relevant tests.
- Cristian must provide written restart approval. If uncertain, keep the affected capability disabled.

## 7. Hosting options — research only, no purchase

Two indicative single-server options have been identified for later evaluation. These are not production architecture quotations and must be refreshed at purchase time.

| Option | Region | Base instance | Indicative monthly compute | Security notes |
|---|---|---|---:|---|
| DigitalOcean Droplet | Bangalore (BLR1) | 4 vCPU, 8 GB RAM, 160 GB SSD, 5 TB transfer | USD 48/month | VPC/private networking and stateful Cloud Firewall are available. Put the public app behind TLS ingress; keep Core/Qdrant private, restrict admin access, configure host firewall/egress, encrypted backups and monitoring. |
| AWS Lightsail Linux instance | Mumbai (ap-south-1) | 2 vCPU, 8 GB RAM, 160 GB SSD, 2.5 TB transfer in Mumbai | USD 44/month | Lightsail firewall for inbound controls; outbound traffic is allowed by default so enforce egress controls at host/network level. Use private service binding, TLS, secret handling and encrypted snapshots. |

INR illustrations should use the FX rate on the estimate date, with taxes and backup/snapshot costs separately stated. Price/region availability, quotas, data processing terms and backup costs must be rechecked from vendor pricing and terms when Cristian requests a purchase. Neither option has been provisioned or purchased. No participant data may be transferred as part of this research.

## 8. Budget and purchase workflow

A purchase request must include:
- Provider and exact plan/product.
- Purpose and milestone.
- Exact monthly and one-time cost, taxes and usage/overage charges.
- Region and data location.
- Data types and processing purpose.
- Retention, training use, subprocessors and deletion terms.
- Credentials/account owner.
- Hard cap and expected request/usage volume.
- Auto-renew and auto-reload disabled.
- Rollback/cancellation path.

Cristian's written approval and monthly ceiling are required before procurement or activation.

## 9. Current code/repository baseline (19 December review)

- Core main reviewed at `dd3f2c98b4bce674a47550e1a66f1ab5d517543e`. Generation provider factory defaults to `off`; Core provider pause permits hosted generation only for isolated synthetic public E2E fixtures. The owner-evaluation runner explicitly blocks real-corpus OpenAI. Do not weaken these guards.
- Investor main reviewed at `175ad27d6235e728c661342ac0db66ab43b2b565`. Internal shared-code authentication, signed HttpOnly session and rate limits exist. The app still reports media unavailable/provider_not_configured. External-beta individual users/roles/admin authentication are not established by the reviewed app configuration.
- Latest reported validation before this update: Core 485 tests; Investor 41 tests; isolated synthetic E2E passed. Those prior results are not a new test run from this document.
- No approved Cristian investor source manifest/material is present in the Core setup snapshot. Existing development Qdrant collection is not an approved investor corpus.
- Production deployment and live avatar readiness are not established.

## 10. Next engineering actions and stop conditions

**Proceed now**
- Maintain `LLM_PROVIDER=off` for normal Core operation.
- Complete P0 handoff preparation and keep evaluation set frozen.
- Improve and test local/synthetic FMT vertical slice without changing identity content or using unapproved source material.
- Evaluate architecture and test provider contracts without sending participant material or buying plans.
- Implement session-only data handling and operational controls within local development scope.
- Prepare code, tests and docs for external-beta authentication, but do not expose the shared-code route as external beta.

**Stop and request owner action**
- Missing approved Cristian text/corpus/source-locator manifest.
- Any proposal to process real corpus through OpenAI/other hosted LLM.
- Any participant voice/likeness recording upload or clone creation by engineering.
- Any paid provider, hosting, media or subscription.
- Clinical/medical claims before reviewer appointment.
- Any production deployment, external invitation, or real-identity activation without its owner-approved gates.

## 11. Confidentiality

This operational decision record intentionally excludes patent-related analysis. The separate technical comparison, confidential specification and September independent proposal remain unchanged and must not be copied into this Hub, linked into general engineering documentation, shared with collaborators or used as inputs to unrelated development work. Any future legal request is to be handled separately and only through the owner-authorized lawyer communication path.
