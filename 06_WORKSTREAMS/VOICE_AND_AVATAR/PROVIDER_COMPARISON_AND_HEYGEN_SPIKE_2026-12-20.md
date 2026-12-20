# Voice provider comparison and HeyGen Free-plan spike

**Research date:** 20 December 2026  
**Scope:** Synthetic-only technical evaluation. No account was created, no media was uploaded, no paid service was activated, and no provider request was made during this research.

## Owner direction translated into engineering scope

Cristian's 19 December direction is:
- Compare ElevenLabs with local TTS alternatives.
- Cristian creates and verifies his own voice clone; engineering does not upload participant audio or create clones.
- Test HeyGen LiveAvatar only on the Free plan, with synthetic data and a public avatar.
- No paid subscriptions, purchases, participant footage or custom avatar training.
- Continue to keep hosting local and only research possible later hosting options.

The existing Core adapters already support ElevenLabs streaming TTS and LiveAvatar LITE with the fixed public Sandbox avatar. Core PR #65 merged at `92ad41951f4155c20b35b620b1104a7eb2089df9` with 576 passing Core tests and a passing Secret Scan on the PR head. It adds a no-network-by-default, synthetic-only LiveAvatar smoke runner. The smoke runner has a dry-run default and will only execute after a separate explicit flag and local free-plan confirmation.

## TTS comparison

| Option | Deployment / language fit | Licensing and privacy notes | Current assessment |
|---|---|---|---|
| MeloTTS | Local inference; English variants include Indian English and Spanish; project states CPU real-time inference is possible. | Repository code is MIT-licensed. Verify the exact selected model weights, voices and training-data/model-card conditions separately. | Best first candidate for a local bilingual English/Spanish technical comparison. Not integrated or benchmarked yet. |
| Kokoro-82M | Open-weight 82M-parameter TTS model; model card identifies English. | Model card states Apache-2.0. Verify each exact voice/model asset before shipping. | Lightweight secondary English-only comparison, not a full bilingual solution by itself. |
| Piper (OHF-Voice successor) | Local ONNX TTS; broad language/voice catalogue depends on the voice asset. | Current engine is GPL-3.0-or-later. Voice model and training-dataset license chains are separate and can be restrictive; the project publishes a commercial-use eligibility list. | Do not select as the default company integration until counsel reviews the engine and the exact model's full training chain. |
| ElevenLabs | Hosted TTS, streaming PCM adapter already exists. | Zero Retention Mode is restricted to select Enterprise customers. TTS API requests use `enable_logging=false`; an account without ZRM entitlement is rejected. Voice-cloning endpoints are not ZRM-eligible because cloning requires storing training samples/model assets. | Keep disabled. Cristian's own clone creation/verification is an owner action. Before any TTS request, confirm the company/owner account's ZRM entitlement, written provider approval, exact plan/data terms and hard spend ceiling. |

### Findings that materially affect the choice

**ElevenLabs ZRM is not a simple environment flag.** Official documentation says ZRM is available only to selected Enterprise customers; `enable_logging=false` on an account without ZRM entitlement is rejected. The feature covers eligible TTS request/response traffic, but Instant and Professional Voice Cloning are explicitly not covered because the service must retain the voice samples and trained clone. Therefore:
- Do not infer ZRM entitlement from `ELEVENLABS_ZERO_RETENTION_APPROVED=true`.
- Do not ask engineering to upload or create Cristian's voice clone.
- Cristian must create and verify his own clone directly, then separately provide an approved voice identifier and written provider/data-scope approval before an adapter can be enabled.
- Keep private source text and participant A/V out of the provider until the distinct owner approval exists.

**MeloTTS is the leading local candidate, not an approved production model.** The upstream project advertises English (including Indian English) and Spanish voices and CPU real-time inference, and the repository code is MIT-licensed. Those claims are not our measured result. Before integration, select the exact model/voice assets and inspect their licenses, download size, runtime dependencies, sample rate, memory, CPU latency, pronunciation, quality and commercial distribution conditions. No model weights have been downloaded as part of this research.

**Piper is not automatically the low-risk option.** The maintained OHF successor identifies GPL-3.0-or-later for the engine and separately requires a voice-by-voice review of the model card and training chain. The older `rhasspy/piper` repository is archived. Do not adopt based on the old repository's MIT label or treat the engine license as the voice model license.

### Synthetic voice evaluation protocol

When local execution is available, run a fixed synthetic-only test set:
1. 20 short English prompts (including Indian English pronunciation) and 20 Spanish prompts, none derived from private testimony.
2. MeloTTS as primary local candidate; Kokoro as English comparator; ElevenLabs only after ZRM entitlement and provider approval are independently evidenced.
3. Measure cold-start time, warm p50/p95 generation latency, real-time factor, peak RAM/VRAM, output sample rate, interruptions/cancellation, and normalized audio duration.
4. Human-listen to synthetic outputs for intelligibility, pronunciation, naturalness and language consistency. Do not clone a person's voice or use private text.
5. Convert only after output validation to Core's required mono PCM16 24 kHz chunks. Do not write audio outputs or traces into Git; use a git-ignored local test directory and delete artifacts after review.

No local benchmark, model installation, voice score or latency result is claimed yet.

## HeyGen LiveAvatar Free-plan spike

The official LiveAvatar Help Center documents a Free plan with access to public avatars, a 2-minute maximum session, one concurrent session, and approximately 10 minutes of LITE streaming test allowance (5 minutes for Full mode). LITE supplies the avatar layer while Core supplies LLM and voice. The same documentation says LITE does not retain session data; confirm current plan terms and privacy details again before the test.

Core's existing LiveAvatar LITE adapter already:
- Pins the official public Sandbox avatar ID.
- Sends `is_sandbox=true`.
- Accepts PCM16 mono 24 kHz audio.
- Applies a 120-second session cap and cancellation cleanup.

Core PR #65 adds `scripts/smoke_liveavatar_public_sandbox.py`:
- Dry-run by default; a live request requires `--execute`.
- Requires `LIVEAVATAR_FREE_SANDBOX_CONFIRMED=true` after checking the actual account is on the Free plan.
- Requires provider readiness, the recorded 19 December owner-direction reference and the fixed Sandbox avatar.
- Generates a deterministic, non-speech PCM tone in memory; no identity, answer text, voice recording, image or video file is read.
- Uses LITE, caps the session at 120 seconds, disables retries, counts at most one received video frame, and writes no raw A/V to disk.
- Prints a sanitized result only.

This is an integration smoke test, not proof of speech quality or a participant-specific avatar. It has not been executed against HeyGen: the repository does not contain provider credentials or account-plan evidence. Do not set the confirmation flag until the Free-plan status is verified in the account UI. Do not use custom-avatar creation, participant footage, a paid plan or API credit purchases.

The standard HeyGen video-generation API is separate from LiveAvatar: API credit purchases have a $5 minimum and there is no general video-generation sandbox/free-credit allowance. The API help page separately lists three one-time free text-to-speech generations; that limited TTS allowance is not a LiveAvatar streaming credit. Do not confuse either API product with the documented LiveAvatar Free integration allowance.

## Decision / release boundary

- Keep ElevenLabs, custom avatar creation and participant-specific media disabled.
- First local voice candidate: MeloTTS, subject to local installation, exact model/voice license review and synthetic quality/latency testing.
- HeyGen public Sandbox: eligible for one Free-plan, synthetic-only LITE smoke after the account is manually verified.
- No purchase, subscription, provider credit top-up, participant upload, clone upload or deployment is authorized by this research.
- No real participant content, biographies, language, first-person text or FMT source material was changed.

## Official references

- MeloTTS project / language support / repository license: https://github.com/myshell-ai/MeloTTS
- Kokoro-82M model card: https://huggingface.co/hexgrad/Kokoro-82M
- Piper successor: https://github.com/OHF-Voice/piper1-gpl
- Piper voice licensing: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/LICENSING.md
- Piper commercial-use voice list: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md
- ElevenLabs Zero Retention Mode: https://elevenlabs.io/docs/eleven-api/resources/zero-retention-mode
- HeyGen LiveAvatar Free plan and LITE privacy/pricing: https://help.heygen.com/en/articles/10035615-how-to-get-started-with-liveavatar
- HeyGen API credits (separate product): https://help.heygen.com/en/articles/10060327-heygen-api-pricing-credits-explained

**All web facts checked 20 December 2026; verify plans, prices and terms again before any later account action.**

## Core offline MeloTTS evaluation harness — merged 20 December 2026

Core PR #67 adds a local-only evaluation runner using the tracked synthetic prompt set (20 EN and 20 ES). The harness:
- Dry-run by default; requires `--execute`.
- Requires a clean local MeloTTS Git checkout at the exact reviewed upstream commit and canonical origin.
- Requires pre-existing EN/ES model config/checkpoints whose SHA-256 values match a human-reviewed license/terms record.
- Requires pinned local BERT cache snapshots and `refs/main` commits matching the reviewed record; Hugging Face/Transformers offline flags are enabled before model import.
- Saves summary metrics locally under ignored `.local/`; optional WAVs are synthetic-only and opt-in.

The harness passed mocked Core CI as part of PR #67; after PR #69, final Core main passed 592 tests. No MeloTTS weights or BERT assets were downloaded, and no local Windows inference/listening result exists. Do not claim quality or latency until the real local run and human listening review are performed. No private testimony/participant text is permitted in the prompt set.

Core PR #65's HeyGen public Sandbox smoke remains separate: dry-run by default, explicit Free-plan confirmation, synthetic non-speech PCM, LITE, 120-second cap, no retries and no A/V file persistence. It has not been executed against a live account.

Core PR #68 adds the owner-controlled emergency route block. Investor PR #21 provides the latched cross-service application shutdown; both remain governed by Cristian's written restart authority.

## Follow-up hardening — PRs #70 and #71

Core PR #70 is merged at `5fba234048aa517983777815392b87da228f80dc`. In addition to checking tokenizer config, vocabulary and exact BERT snapshot revisions, the runner now requires immutable commit SHAs for the EN/ES model artifacts.

Core PR #71 is open and not yet merged. It adds process-wide peak RSS reporting (bytes), CUDA peak allocated/reserved VRAM per language, and requires actual BERT masked-LM weights in each offline snapshot. It accepts either a standard `model.safetensors` / `pytorch_model.bin` file or a complete shard index whose named shards exist inside the snapshot; malformed/path-traversing shard names fail closed. PR-head Secret Scan passed; Core CI is still in progress.

No real local model inference or human listening has been performed. These code guards and metrics do not constitute a model-quality result.

## Follow-up hardening — PRs #70–#72

Core PR #70 merged at 5fba234048aa517983777815392b87da228f80dc: immutable EN/ES model commit SHAs and pinned offline BERT tokenizer/config/vocabulary validation.

Core PR #71 merged at cab2e7d32db8b5cc9763c618470bc6ff13dc59da: whole-process peak RSS and per-language CUDA peak allocated/reserved VRAM metrics; BERT snapshots must also contain actual masked-LM weights (model.safetensors or pytorch_model.bin) or a complete safe shard index with all named files present. Malformed and path-traversing shard-index values fail closed. Core CI passed 599 tests; Secret Scan and post-merge Core CI passed.

Core PR #72 remains open, not merged. It aligns operational config checking with LLM_PROVIDER=off, corrects the documented 24,000-byte/500 ms PCM cap and tightens the synthetic smoke payload assertion. Secret Scan passed; Core CI in progress.

No real local model inference or human listening has been performed. These code guards and metrics do not constitute a model-quality result.

## Core PR #72 merged — config and PCM contract alignment

Core PR #72 merged at cff2eaf766fea20f32336cb07f14463096c6dd0e. The operator's config checker now defaults to LLM_PROVIDER=off, and the backend readiness documentation plus synthetic HeyGen test now use the exact 24,000-byte/500 ms PCM limit. Core post-merge CI passed 601 tests and Secret Scan passed. No provider call or local model evaluation was performed by this PR.
