# Voice and Avatar — Blockers and Exit Criteria

**Updated:** 23 December 2026. Current code state: Core PR #94 merged; Investor production media provider remains unregistered. The earlier historical blocker notes below remain as dated context.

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

## 22 December 2026 — updated blockers for authorized personal avatar

The media-permission blocker is cleared only for Cristian's own Spanish/English voice recordings and his own video footage, for the stated avatar/clone purpose and internal testing with Cristian and his mother. It remains a hard blocker for every other person's media and all other identities.

Remaining blockers before live avatar operation:
- No agent/provider stack has yet been provisioned or integrated.
- Existing HeyGen account feature/API entitlement and usage limits must be verified before relying on it.
- ElevenLabs plan/clone entitlement, data-processing/retention terms and cost must be checked before activation or media transfer.
- The 21 December company-account and credential-control direction must be reconciled with use of the existing HeyGen workspace; never request a password.
- Actual remaining balance of previously allocated project funding is not established. Prepare per-item cost/terms estimates; obtain Cristian's written approval before any new paid plan, credits, upgrade or purchase. Request additional transfer only if approved scope exceeds available allocation.
- Exact approved 38-record register, record IDs, source versions, source-line hashes, locator IDs and local Qdrant point mapping remain outstanding.
- Private-source local-only LLM rule remains binding; no hosted LLM use without separate written approval.
- Mother tester account/identity is not configured; implement a separate least-privilege internal tester path, not shared credentials or access to the restricted review folder.
- Real-time session, speech/audio handling, synchronized video, interruption, cancellation, fallback, privacy and deletion acceptance tests remain to be run.
- No live provider request, participant-media upload, clone creation or real-time demo has occurred.

The 11–15 January 2027 demo is an engineering target only. It does not replace P0 acceptance, which remains targeted for 31 January.


## 23 December 2026 — merged Core preparation and remaining issue links

Core PR #94 is now merged on current main, refreshing the custom Cristian LiveAvatar LITE configuration/readiness path. The old draft PR #82 is closed as superseded. This does not enable a provider or constitute live-avatar integration.

- [Core #96](https://github.com/Somos-Felices/veridical-mind-core/issues/96): Core session route and A/B/C → TTS → LITE orchestration.
- [Investor #26](https://github.com/Somos-Felices/veridical-mind-investor-demos/issues/26): production media adapter, microphone/ASR, LiveKit browser transport and two-person session controls.
- [Core #98](https://github.com/Somos-Felices/veridical-mind-core/issues/98): offline bilingual TTS asset/license/quality evaluation.

Account entitlement, scoped access, custom avatar and owner-created voice clone remain separate account/owner dependencies. No key, clone, media upload, provider call or purchase has occurred.


## Current blockers and owner gates — 23 December 2026

1. **Provider access/entitlements:** accept named invitations to the existing paid accounts and inspect actual seats, API, LiveAvatar-specific subscription/credits/custom-avatar slot, usage limits and overage settings. Do not infer LiveAvatar rights from standard HeyGen paid status.
2. **Voice clone and runtime retention:** Cristian creates/verifies his own PVC. The voice clone storage/training terms are a separate approval; cloning is not ZRM-eligible. Keep Core TTS closed until actual eligible Enterprise ZRM access and runtime API processing terms are verified.
3. **Avatar creation:** Cristian operates the LiveAvatar custom video-creation and live-consent flow himself. Return only the resulting avatar ID through the restricted channel; no IDs/keys in Git or browser.
4. **Engineering:** Core #96 / Investor #26 remain open for Core session route/provider orchestration, mic/ASR, LiveKit browser transport, separate mother tester, session lifecycle and synchronized A/V E2E. Core #98 tracks local bilingual TTS evaluation.
5. **Source and P0:** exact approved 38-record register and local point/locator mapping are pending. Do not query private sources or use hosted LLM/TTS for private-source-derived text under the current local-only policy. P0 remains independently open.
6. **Cost:** itemize any incremental plan/credit/add-on/overage and data terms; obtain Cristian's written approval before purchase. No spend is authorized by the paid-account confirmation alone.

No participant upload, clone creation, provider request, paid upgrade, or live avatar demo has occurred. The first internal demo target of 11–15 January is not a guarantee or release approval.
