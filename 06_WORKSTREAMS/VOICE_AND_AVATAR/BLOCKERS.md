# Voice and Avatar — Blockers and Exit Criteria

Participant voice/likeness consents; approved identity assets and corpus; provider selection and account terms; retention/training/data transfer review; owner-approved budget; server-side provider registration and secrets; live session; browser sync/interruption/cancellation/fallback tests; durable job/media state for multi-instance deployment.

## Next steps
For each identity, complete consent/rights and media inventory. Select a provider only after terms/retention/budget review. Configure server-only secrets/IDs, test A/B rendering and Category C no-media suppression, verify sync/interruption/cancel/failure and text fallback, then record owner acceptance.

Do not enable a person or media feature because the backend has a route or contract. Only the named consent, corpus, runtime and acceptance evidence can close these gates.

## 20 December 2026 — provider and hosting follow-through

- HeyGen smoke script is prepared in Core PR #65. Actual Free-plan run remains unverified because the repository cannot establish account plan/key status; run only after account UI confirms Free plan and a local key is configured. No footage or custom avatar is needed.
- Local bilingual TTS has not been installed or benchmarked. MeloTTS is the first evaluation candidate; exact weights/voice asset licenses and local runtime requirements still need inspection. No model download or provider call has been made.
- ElevenLabs ZRM entitlement is not evidenced. Official documentation restricts ZRM to select Enterprise customers, and voice-cloning endpoints themselves are not covered. Keep provider disabled until owner plan/terms/approval and Cristian's owner-managed clone setup are separately verified.
- Hosting remains local. AWS Lightsail and Google Cloud Run have been researched only; no region/account/plan is selected and no purchase or deployment is permitted.

## 20 December 2026 — harness ready; local/provider execution still blocked

- MeloTTS harness is merged and CI-tested with fake models. Actual local run remains blocked on a clean exact-source checkout, EN/ES model assets, license/terms review, BERT model licenses/revisions and existing offline cache. No weights have been downloaded; no quality/latency results exist.
- HeyGen public Sandbox smoke is merged but not run. Actual account Free-plan status/key unavailable in repository context.
- ElevenLabs ZRM entitlement and company account are not evidenced; Cristian owns creating/verifying his own clone. No Engineering clone upload.
- No hard monthly spend ceiling is set. Do not activate paid providers or cloud infrastructure.
- Hosting shortlist is DigitalOcean BLR1 and AWS Lightsail Mumbai; no option selected or purchased. Continue local.

## 20 December 2026 — updated offline TTS prerequisites

- Core PR #70 is merged. Local EN/ES model assets must have immutable commit revisions and their exact config/checkpoint hashes must match the human-reviewed manifest.
- The BERT cache must include matching immutable revisions, tokenizer/config/vocabulary files and actual Masked-LM weights (or a complete safe shard index with all shards). Core PR #71 adds this final weight-file gate but remains unmerged with CI in progress.
- The actual local run still requires the clean reviewed MeloTTS checkout, compatible dedicated Python environment, reviewed asset/model/encoder license and training terms, local checkpoints, and pre-existing offline BERT cache. No weights were downloaded.
- No latency/quality or human listening result exists. HeyGen live smoke and ElevenLabs remain gated as previously recorded.

## Superseding offline TTS status — 20 December 2026

- Core PR #70 is merged. Local EN/ES model assets must have immutable commit revisions and exact config/checkpoint hashes matching the human-reviewed manifest.
- Core PR #71 is merged. The BERT cache must include matching immutable revisions, tokenizer/config/vocabulary files and actual masked-LM weights or a complete safe shard index with all shards present. Malformed/path-traversing shard-index values fail closed. Core CI passed 599 tests and Secret Scan passed.
- The actual local run still requires the clean reviewed MeloTTS checkout, compatible dedicated Python environment, reviewed asset/model/encoder license and training terms, local checkpoints and pre-existing offline BERT cache. No weights were downloaded.
- No latency/quality or human-listening result exists. HeyGen live smoke and ElevenLabs remain gated as previously recorded.
- Core PR #72 remains open; it corrects the config checker, PCM documentation and smoke test to match the existing generation-off and 500 ms contracts. Latest Core CI is in progress.

## Core PR #72 now merged — external/local execution still outstanding

Core PR #72 merged at cff2eaf766fea20f32336cb07f14463096c6dd0e; Core main CI passed 601 tests and Secret Scan passed. This closes the operator config/default and PCM documentation/test inconsistencies. It does not resolve the live execution blockers: local MeloTTS weights/BERT cache and reviewed licenses, manual HeyGen Free-plan/account confirmation and API key, ElevenLabs ZRM/company-account approval, or Cristian's owner-only voice clone creation. No live provider call/model download occurred.
