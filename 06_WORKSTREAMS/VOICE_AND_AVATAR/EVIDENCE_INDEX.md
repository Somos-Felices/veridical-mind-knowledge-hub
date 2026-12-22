# Voice and Avatar — Evidence Index

## Implementation
Core src/avatar includes contracts, orchestrator, session, jobs, readiness, audio, provider adapters and synchronization contracts. Investor defines session-protected media paths, expiry/size controls, playback acknowledgements and browser adapter logic. Commits 1d66a757 (Core) and 7cc5b7d5 (Investor) record provider/avatar/job lifecycle contract work. The Investor production entrypoint does not register a production provider adapter.

## History and source evidence
Core commits 1d66a757 and related contract docs; Investor commit 7cc5b7d5; Core docs BACKEND_READINESS.md and PROVIDER_OPERATIONS.md; Investor docs AVATAR_MEDIA_CONTRACT.md; browser avatar-client.mjs; synthetic adapter tests. Earlier prototype audit and 15 Oct producer spec are historical.

## Remaining gaps
No live provider call or real participant synchronized playback is evidenced in the Hub. Prior prerecorded fictional prototype is not a real-time conversational path. Consent and media permission are per participant and cannot be inferred from having a recording.

## 22 December 2026 — new owner authorization and execution plan

- `02_FOUNDER_COMMUNICATIONS/2026-12-22_CRISTIAN_REALTIME_AVATAR_AUTHORIZATION.md`: recipient-provided owner message; narrow media authorization and internal audience.
- `08_DECISIONS/2026-12-22_REALTIME_AVATAR_AND_VOICE_WORKSTREAM.md`: operative decision, supersession boundary, roles, provider/budget gates and target dates.
- `09_TRACKING/2026-12-22_JANUARY_P0_AND_AVATAR_EXECUTION_PLAN.md`: current engineering baseline, remaining work and January targets.

These are authorization/planning records only. They do not establish live provider integration, account entitlement, clone creation, participant-media upload, real-source retrieval, demo completion or acceptance. No live HeyGen or ElevenLabs request is evidenced as of 22 December.
