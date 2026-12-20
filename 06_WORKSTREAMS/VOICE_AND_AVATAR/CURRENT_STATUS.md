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

## 20 December 2026 — local synthetic TTS harness and avatar shutdown boundary

- Core PR #67 now provides an offline-only MeloTTS harness for the fixed synthetic 20-English/20-Spanish prompt set. It does not download weights or BERT models; local execution requires a clean exact upstream checkout, reviewed license/terms, matching EN/ES config/checkpoint hashes and pinned local BERT cache. CI tests use fake models only.
- No model weights were downloaded and no local Windows inference or listening review has been run. No latency/quality score is claimed.
- Core PR #65 remains the dry-run-default HeyGen Free public Sandbox smoke runner. It has not been executed against the provider because account Free-plan status and a local key are not present in repository context.
- ElevenLabs remains disabled. Cristian owns creating and verifying his own clone; Engineering has not uploaded voice or footage.
- Core PR #68 adds request-level emergency shutdown. Investor PR #21 adds a latched emergency shutdown that cancels process-local sessions/jobs and deletes protected media. Cristian controls shutdown and written restart authorization.

## 20 December 2026 — local evaluation harness and owner gates

Core PR #67 provides the offline synthetic MeloTTS runner; it is CI-tested but not run against real local model assets. Execution requires the clean reviewed upstream checkout, reviewed engine/model/BERT licenses and terms, local SHA-matching EN/ES checkpoints/configs, pinned offline BERT cache and speaker keys. The 40 prompts are synthetic; no private testimony, provider, or model-download path is used. No audio quality or latency result is claimed.

Core PR #65 is the dry-run-default public HeyGen Sandbox smoke. It remains unexecuted against the live provider pending manual Free-plan/account verification and a local API credential. Engineering has not uploaded footage or created a participant clone. ElevenLabs remains disabled pending ZRM entitlement and written provider scope; Cristian personally owns his own clone creation and verification.

Core PR #69 and Investor PR #21 provide latched emergency shutdown controls. Cristian owns shutdown and written restart approval.

## 20 December 2026 — local TTS cache and measurement status

Core PR #70 merged: immutable EN/ES model commit revisions and BERT tokenizer file validation are now enforced by the offline MeloTTS runner. Core PR #71 is open, not merged; it adds process RSS and CUDA VRAM telemetry and validates local BERT masked-LM weights or safe complete shards. Secret Scan passed on the PR #71 head; Core CI is still in progress. No local model/encoder files have been downloaded or evaluated, and no latency/quality figures are claimed.

## Superseding local TTS status — 20 December 2026

Core PR #71 merged at cab2e7d32db8b5cc9763c618470bc6ff13dc59da. The local evaluation reports process peak RSS and per-language CUDA VRAM peaks. It validates that pinned BERT snapshots contain tokenizer/config assets and actual masked-LM weight files or complete safe shards. Core CI passed 599 tests and Secret Scan passed. It has not been run with real model assets; no quality/latency or human-listening result is claimed.

Core PR #72 remains open, not merged. It aligns the operator config checker with generation-off-by-default and corrects the 500 ms PCM ceiling. Latest head 9177333a22e913914e651ccb226cf4a7832863ca; Secret Scan passed, Core CI in progress.

## Superseding provider/tooling status — 20 December 2026

Core PR #72 is now merged at cff2eaf766fea20f32336cb07f14463096c6dd0e. The operational checker follows generation-off-by-default and the synthetic avatar smoke test asserts the exact 500 ms PCM signal size. Core main CI passed 601 tests and Secret Scan passed. The local MeloTTS harness remains unexecuted with real weights; the HeyGen Free public Sandbox smoke remains unexecuted against a live account. No quality/latency score or provider acceptance result exists.
