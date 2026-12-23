# 23 December 2026 — Cristian follow-up execution checklist

**Owner:** Cristian José Núñez Gana  
**Technical lead:** Yashas Sadananda  
**Planning date:** 23 December 2026 (Asia/Kolkata)  
**Work resumes:** week commencing 4 January 2027  
**Internal avatar demo target:** 11–15 January 2027  
**P0 owner-disposition target:** 31 January 2027  
**Status:** Preparation checklist. It does not claim account access, source receipt, deployment access, live provider use or acceptance.

## What is now authorized

Cristian's 23 December message confirms that the existing paid HeyGen and ElevenLabs accounts should be used; no new accounts should be created. Yashas may accept named team invitations and inspect plan entitlements, provider capabilities, usage, cost and data-handling terms. Cristian will put the 38-record register in the restricted `VM P0 Review` Drive folder before 4 January. Yashas is to draft the 60 A/B/C evaluation questions from those approved records for Cristian's review. The Render service is to be investigated and stopped only if it is verified not to be needed.

This is not a blanket approval to buy upgrades, upload participant media, turn on hosted LLM processing for private source content, enable source flags, or shut down an unverified production service.

## Work that can be completed before 4 January without account or private-source access

| Work item | Preparation that can be done now | Completion gate |
|---|---|---|
| Provider capability research | Compare public LiveAvatar and ElevenLabs feature/plan documentation; map required features to current Core adapters | Actual plan, seat, workspace/API and retention entitlements confirmed in the owner accounts |
| Provider architecture | Keep Core as the only answer/evidence authority; LiveAvatar LITE as presentation; use a separately authorized TTS path; Category C stops before TTS/video | Account credentials, voice and custom-avatar IDs, private-source data rules and browser transport pass review |
| Cost preparation | Identify published plan prices, credits, custom-avatar add-ons and overage rules | Current owner-account entitlements and an itemized incremental-cost request; no spend without written approval |
| P0 case matrix | Create 60 slots with frozen category/query-language quotas and required source-evidence fields | Actual approved records and owner-adjudicated case content; holdout partition/seed locked before calibration |
| Render audit | Inspect current GitHub site and app configuration, identify URL/config discrepancies and a safe inspection checklist | Read-only Render access; verify service, disks/databases, logs, users/consumers and billing before stop/delete |
| Knowledge Hub | Record owner's new direction, research, dependencies and status | Commit documentation-only update and preserve all unverified states |

## P0 60-case allocation

The 60 rows are allocated to meet the frozen contract: 20 expected A, 20 expected B and 20 expected C; 30 English and 30 Spanish questions. Ten cases per expected category use English questions and ten use Spanish questions. Among the 30 English-question cases, 20 slots are explicitly reserved for English questions grounded in Spanish-language approved sources, satisfying the minimum cross-language requirement. The remaining English-question slots are available for source language selected from the actual register.

The worksheet does not contain invented question wording, source IDs, locators, answer keys or evidence facets. Those fields must be populated only after the exact 38-record register and source content are received. The holdout field is intentionally blank until the cases are owner-adjudicated and a stratified partition is locked before calibration.

## Provider integration critical path

1. Accept only the named invitations. Do not use Cristian's account password.
2. Record the exact HeyGen workspace plan and whether it permits members; separately identify whether LiveAvatar has its own account/subscription and whether an appropriate custom-avatar slot and LITE API access exist.
3. Confirm LiveAvatar minutes/credits, session caps, custom-avatar creation flow, consent method, retention/deletion, API key scope, overage settings and all incremental costs.
4. Confirm the ElevenLabs seat type (Full or Basic), shared voice access, API permissions, model/latency/usage limits, PVC/IVC availability and whether an approved Zero Retention Mode entitlement exists.
5. Preserve the Core adapter's fail-closed ZRM requirement. The fact that the account has a paid plan or a clone can be created does not establish that source-grounded answer text can be sent through a ZRM-eligible TTS request.
6. Before creating a voice clone, document the exact owner consent, provider terms and retention associated with clone training. The provider's documented ZRM exclusions for voice cloning must be treated separately from the authorization to use Cristian's own recordings.
7. Keep custom LiveAvatar, TTS and all real-provider flags off until approvals and server-side credentials are in place. Never put a provider key into the frontend or Git.
8. Build and test the controlled Core → answerability A/B/C → TTS → LiveAvatar LITE pipeline. Category C must suppress both TTS and video.
9. Complete the missing live browser pieces: microphone capture, local/on-device speech recognition path, LiveKit/video playback transport, session binding, interrupt/cancel/logout cleanup and a distinct least-privilege mother tester identity.
10. Run only the approved internal demonstration; measure user-visible audio/video latency, sync error, drops, interruptions and failure fallback. No external audience.

## Render service audit sequence

1. Obtain read-only Render workspace access for `yxshas565@gmail.com`.
2. Verify the exact hostname(s), service name/type/region/owner, repository/ref/deploy history, current health and last traffic.
3. Inspect environment-variable *names* and references only. Do not copy secret values into the Hub.
4. Inspect attached persistent disks and mount paths, managed Postgres/Key Value services, volumes, backup/snapshot state and any external Qdrant endpoint.
5. Identify inbound routes, dependent clients, cron/background workers, third-party webhooks and any other consumer.
6. Inspect account/workspace billing and the actual payer; do not infer billing from an application owner or domain.
7. Establish a backup/rollback path and obtain owner confirmation if any dependency or stored data remains.
8. Only then stop the service if the evidence shows no remaining requirement. Prefer reversible suspend/stop before destructive deletion. Delete attached data/services only with separate explicit approval.

## Current outcomes / non-outcomes

- Existing paid provider accounts: owner-confirmed, not yet independently inspected.
- Current feature entitlements and incremental cost: unknown until invitations.
- Source register: expected before 4 January, not yet available in this workspace.
- 60-case allocation: prepared; source-specific questions and expected evidence are not yet drafted.
- Render static-site dependency: no API request found in the currently inspected site source; service liveness, data, dependents and payer remain unknown.
- Budget: handled separately by Yashas; no balance recorded here.
- No purchase, provider call, avatar clone, participant-media upload, Render shutdown, real-source query or P0 pass is claimed.
