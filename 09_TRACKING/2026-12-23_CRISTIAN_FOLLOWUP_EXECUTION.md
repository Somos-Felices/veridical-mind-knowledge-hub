# 23 December 2026 — Cristian follow-up execution checklist

**Owner:** Cristian José Núñez Gana  
**Technical lead:** Yashas Sadananda  
**Planning date:** 23 December 2026 (Asia/Kolkata)  
**Work resumes:** week commencing 4 January 2027  
**Internal avatar demo target:** 11–15 January 2027  
**P0 owner-disposition target:** 31 January 2027  
**Status:** Preparation checklist. It does not claim account access, source receipt, deployment access, live provider use or acceptance.

## What is now authorized

Cristian's 23 December messages confirm that the existing paid HeyGen and ElevenLabs accounts should be used; no new accounts should be created. Yashas may accept named team invitations and inspect plan entitlements, provider capabilities, usage, cost and data-handling terms. The latest clarification is to first inspect the existing HeyGen plan and check whether LiveAvatar has a free tier or trial suitable for the first demo. The owner says approximately US$50–80 remains; a US$99 Essential plan is outside that balance. If a paid plan is needed, send the exact plan and price before purchase. The owner authorizes at most one month with auto-renew off, subject to the required approval. Cristian will create and verify his own ElevenLabs Professional Voice Clone and share it. Cristian will put the 38-record register in the restricted VM P0 Review Drive folder before 4 January. Yashas is to draft the 60 A/B/C evaluation questions from those approved records for Cristian's review. The Render service is to be investigated read-only and stopped only after its purpose, data, dependencies, consumers and payer are verified and the owner confirms the action.

This is not a blanket approval to buy upgrades, upload participant media, turn on hosted LLM processing for private source content, enable source flags, or shut down an unverified production service.

## Work that can be completed before 4 January without account or private-source access

| Work item | Preparation that can be done now | Completion gate |
|---|---|---|
| Provider capability research | Compare public LiveAvatar and ElevenLabs feature/plan documentation; map required features to current Core adapters | Actual HeyGen plan, LiveAvatar free/trial and LITE API entitlements, seat/workspace/API access and retention confirmed in the owner accounts |
| Provider architecture | Keep Core as the only answer/evidence authority; LiveAvatar LITE as presentation; use separately authorized TTS; Category C stops before TTS/video | Account access, Cristian-created/verified voice and avatar IDs, private-source data rules and browser transport pass review |
| Cost preparation | Identify published plan prices, credits, custom-avatar add-ons and overage rules | Current owner-account entitlements and an itemized incremental-cost request; no spend until owner approval; at most one month with auto-renew off if approved |
| P0 case matrix | Create 60 slots with frozen category/query-language quotas and required source-evidence fields | Exact approved records/source content and owner-adjudicated case content; holdout partition/seed locked before calibration |
| Render audit | Inspect current GitHub site and app configuration, identify URL/config discrepancies and a safe read-only inspection checklist | Owner's read-only Render invitation or direct inspection of a workspace created by Yashas; verify service, disks/databases, logs/traffic, consumers and payer before any stop proposal |
| Knowledge Hub | Record owner's latest direction, research, dependencies and status | Dated communication record, updated checklist and repository issue register; preserve all unverified states |

## P0 60-case allocation

The 60 rows are allocated to meet the frozen contract: 20 expected A, 20 expected B and 20 expected C; 30 English and 30 Spanish questions. Ten cases per expected category use English questions and ten use Spanish questions. Among the 30 English-question cases, 20 slots are explicitly reserved for English questions grounded in Spanish-language approved sources, satisfying the minimum cross-language requirement. The remaining English-question slots are available for source language selected from the actual register.

The worksheet does not contain invented question wording, source IDs, locators, answer keys or evidence facets. Those fields must be populated only after the exact 38-record register and source content are received. The holdout field is intentionally blank until the cases are owner-adjudicated and a stratified partition is locked before calibration.

## Provider integration critical path

1. Accept only named invitations or scoped access from the owner. Do not use Cristian's account password.
2. Inspect the existing HeyGen plan and determine whether LiveAvatar is included, separately billed, or has an applicable free tier/trial. Record exact LITE API access, custom-avatar requirements, credits/minutes, session caps, renewal/overage rules and data retention.
3. If a paid plan is required, send the exact plan and incremental price to Cristian first. Do not buy until approved; the approved ceiling is at most one month, with auto-renew disabled. The US$99 Essential price cited by the owner exceeds the stated approximate remaining US$50–80.
4. Cristian personally creates and verifies his Professional Voice Clone in ElevenLabs and shares it. Verify the shared voice identity/permissions, applicable model/API access, limits, clone data flow and retention. Do not create/verify the clone for him.
5. Preserve Core's fail-closed Zero Retention Mode requirement. The fact that an account is paid or a clone exists does not establish that private source-grounded answer text can be sent through a ZRM-eligible TTS request.
6. Review provider data terms, retention and deletion before transferring any voice/video. Use only Cristian's authorized material for this internal demo. No other person's media.
7. Keep custom LiveAvatar, TTS and all real-provider flags off until approvals and server-side credentials are in place. Never put a provider key into the frontend or Git.
8. Build and test the controlled Core → answerability A/B/C → TTS → LiveAvatar LITE pipeline. Category C must suppress both TTS and video.
9. Complete the missing live browser pieces: microphone capture, local/on-device speech recognition path, LiveKit/video playback transport, session binding, interrupt/cancel/logout cleanup and a distinct least-privilege mother tester identity.
10. Run only the approved internal demonstration; measure user-visible audio/video latency, sync error, drops, interruptions and failure fallback. No external audience.

## Render service audit sequence

1. Cristian will check whether the Render workspace is under his account and invite Yashas with read access if so. If Yashas created the workspace/service, Yashas should inspect it directly.
2. Verify exact hostname(s), service name/type/region/owner, repository/ref/deploy history, current health and last traffic.
3. Inspect environment-variable names and references only. Do not copy secret values into the Hub.
4. Inspect attached persistent disks and mount paths, managed Postgres/Key Value services, volumes, backup/snapshot state and any external Qdrant endpoint.
5. Identify inbound routes, dependent clients, cron/background workers, third-party webhooks and any other consumer.
6. Inspect account/workspace billing and the actual payer; do not infer billing from an application owner or domain.
7. Establish a backup/rollback path and present the evidence to the owner.
8. Do not stop, suspend, delete, or remove anything until service purpose, contents, dependencies, consumers and payer are confirmed and Cristian explicitly confirms the action. If confirmed unused, prefer a reversible stop before destructive deletion; deletion of attached data/services requires separate explicit approval.

## Budget reconciliation

The working estimate supplied by Cristian is approximately US$50–80 remaining. This is not an audited exact amount. On 4 January, Yashas must reconcile actual transfers and expenditure, produce the exact remaining figure and a short expense-by-expense breakdown, and place receipts/screenshots in the restricted Drive folder. Do not present an exact number before reconciling the source records.

## Current outcomes / non-outcomes

- Existing paid HeyGen and ElevenLabs accounts: owner-confirmed; actual plan entitlements/invitations not yet independently inspected.
- LiveAvatar free tier/trial and current HeyGen-plan inclusion: research/verification item; no entitlement conclusion is claimed here.
- Incremental paid cost: unknown until the owner account is inspected; no purchase authorized without exact quote and owner approval.
- Cristian's Professional Voice Clone: Cristian will create and verify it; Yashas is awaiting shared access.
- Source register: expected from owner before 4 January, not yet available in this workspace.
- 60-case allocation: prepared; source-specific questions and expected evidence/categories are not drafted yet because the approved records/source contents are unavailable.
- Render static-site dependency: no API request found in the currently inspected site source; service liveness, data, dependents and payer remain unknown. Do not stop anything before confirmation.
- Budget: approximate US$50–80 remains according to Cristian; exact reconciliation plus receipts/screenshots is due from Yashas on 4 January.
- No purchase, provider call, avatar clone by Yashas, participant-media upload, Render shutdown, real-source query or P0 pass is claimed.

## Latest owner message record

The latest 23 December clarification is recorded in 02_FOUNDER_COMMUNICATIONS/2026-12-23_CRISTIAN_LATEST_FOLLOWUP.md. It supersedes any earlier assumption that a US$99 LiveAvatar Essential plan should be purchased by default, and explicitly assigns Professional Voice Clone creation/verification to Cristian. It also confirms that Render must remain untouched until its contents and dependencies are verified and the owner confirms next steps.


## Cross-links after 23 December audit

- Current public plan research: 09_TRACKING/2026-12-23_LIVEAVATAR_AND_ELEVENLABS_PUBLIC_PLAN_RESEARCH.md.
- Budget/receipts reconciliation: Knowledge Hub issue #46, due 4 January 2027.
- Current repository issue/PR audit: 09_TRACKING/2026-12-23_REPOSITORY_ISSUE_REGISTER.md.
