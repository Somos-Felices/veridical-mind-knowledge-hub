# Voice and Avatar — Evidence Index

## Implementation
Core src/avatar includes contracts, orchestrator, session, jobs, readiness, audio, provider adapters and synchronization contracts. Investor defines session-protected media paths, expiry/size controls, playback acknowledgements and browser adapter logic. Commits 1d66a757 (Core) and 7cc5b7d5 (Investor) record provider/avatar/job lifecycle contract work. The Investor production entrypoint does not register a production provider adapter.

## History and source evidence
Core commits 1d66a757 and related contract docs; Investor commit 7cc5b7d5; Core docs BACKEND_READINESS.md and PROVIDER_OPERATIONS.md; Investor docs AVATAR_MEDIA_CONTRACT.md; browser avatar-client.mjs; synthetic adapter tests. Earlier prototype audit and 15 Oct producer spec are historical.

## Remaining gaps
No live provider call or real participant synchronized playback is evidenced in the Hub. Prior prerecorded fictional prototype is not a real-time conversational path. Consent and media permission are per participant and cannot be inferred from having a recording.
