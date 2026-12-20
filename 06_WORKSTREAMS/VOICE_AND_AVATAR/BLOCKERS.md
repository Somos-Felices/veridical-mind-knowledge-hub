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

## Current voice/avatar blockers — 20 December 2026

- MeloTTS local execution still requires a clean exact upstream checkout, dedicated compatible Python environment, reviewed engine/model/BERT license and training terms, EN/ES model assets with matching SHA-256 and immutable commit revisions, and a complete existing offline BERT cache including masked-LM weights/shards. The harness has not been run locally and no model weights were downloaded.
- HeyGen LiveAvatar Free Sandbox smoke remains unexecuted: manually confirm the account is on the Free plan and configure the local API credential before running the opt-in script. No footage or custom avatar.
- ElevenLabs remains disabled; ZRM entitlement is not evidenced. Cristian owns creating/verifying his own clone. No participant recording upload or Engineering clone creation.
- No hard monthly spending ceiling is set. No paid provider or cloud infrastructure can be activated without a written provider/plan/cost/data-terms request and Cristian's approval.
- Hosting remains local. DigitalOcean BLR1 and AWS Lightsail Mumbai are research-only; no option selected, no company account/resource created.
- FMT source package/version/hashes/locators and local Qdrant mapping remain outstanding. Q36 disposition received; independent Q43 reviewer/secure worksheet and human reviews remain pending.

## Session cleanup completed — 20 December 2026

Core PR #74 and Investor PR #22 are merged. Logout, expiry and emergency shutdown now abort in-flight Investor queries, revoke the session, remove protected media and session jobs, and request Core deletion of session-bound MRM traces/vectors/source references. Late query completion is blocked by Core tombstones; retries retain only opaque session IDs. Core CI: 611 passed; Investor CI: 65 passed; both Secret Scans passed.

Remaining blockers are unchanged: local MeloTTS model/BERT assets, compatible runtime and license/terms review are still needed for a real local run; HeyGen Free-plan/account and local API credential confirmation are still needed for Sandbox smoke; ElevenLabs/ZRM entitlement, company account, hard spend ceiling and explicit approval remain outstanding. No live provider call, model download or participant recording upload has occurred. Single-instance process-local state remains a deployment constraint.
