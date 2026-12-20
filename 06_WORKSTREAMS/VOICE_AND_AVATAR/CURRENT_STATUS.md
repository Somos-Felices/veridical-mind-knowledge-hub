# Voice and Avatar — Current Status

**Snapshot:** 20 December 2026.

Provider-neutral contracts, job lifecycle and synthetic adapters exist. The Investor application documentation states its production entrypoint currently has no media provider registered and returns media unavailable/provider_not_configured. Live paid-provider E2E and synchronized browser conversation are not verified or accepted.

## Verification boundary
Core commits 1d66a757 and related contract docs; Investor commit 7cc5b7d5; Core docs BACKEND_READINESS.md and PROVIDER_OPERATIONS.md; Investor docs AVATAR_MEDIA_CONTRACT.md; browser avatar-client.mjs; synthetic adapter tests. Earlier prototype audit and 15 Oct producer spec are historical.

## 20 December 2026 — owner-directed provider comparison and free public-avatar spike

Cristian's 19 December direction is being implemented narrowly:
- Local TTS comparison is documented. MeloTTS is the first local bilingual English/Spanish candidate for a synthetic-only evaluation; Kokoro is a secondary English candidate; Piper is held pending GPL engine and per-voice dataset-license review.
- ElevenLabs remains disabled. ZRM is only available to select Enterprise accounts; `enable_logging=false` is not proof of entitlement. Cristian owns creation and verification of his own clone. Engineering has not uploaded voice recordings or private source text.
- HeyGen LiveAvatar Free permits a short public-avatar integration test. Core PR #65 merged at `92ad41951f4155c20b35b620b1104a7eb2089df9` (Core CI: 576 passed; Secret Scan passed on the PR head) and adds an opt-in smoke script for the fixed public Sandbox avatar, LITE mode, synthetic non-speech PCM, 120-second cap, no retries and no raw A/V file retention. Dry-run is the default.
- No external provider request has been made. The smoke script has not been executed because no API credential/account-plan state is available in repository context. It requires manual confirmation that the account is on the Free plan before `--execute`.

The local TTS comparison has not yet been run on the local Windows runtime; no model weights were downloaded. No quality/latency figures are claimed. The Investor production entrypoint continues to have no enabled media provider.
