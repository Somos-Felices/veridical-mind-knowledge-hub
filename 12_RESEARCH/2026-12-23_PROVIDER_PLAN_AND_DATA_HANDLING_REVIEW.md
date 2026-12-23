# Provider plan and data-handling review — 23 December 2026

**Research date:** 23 December 2026  
**Source class:** Public official provider pricing/help/API documentation.  
**Account status:** Cristian states the existing HeyGen and ElevenLabs accounts are paid and will invite Yashas. Actual account plan names, seat entitlements, balances, API privileges, retention contracts and usage must be inspected after the invitations. Public pricing is not proof of the account's actual subscription.

## 1. Key distinction: HeyGen Video and LiveAvatar are separate

HeyGen's normal creator/video subscription does not automatically grant LiveAvatar credits, API credentials, custom LiveAvatar capacity or real-time session usage. LiveAvatar is a separate subscription/credit product, although the same HeyGen identity may be used to access its dashboard. LiveAvatar credits are separate from standard HeyGen API/video credits.

Official sources:
- LiveAvatar pricing: https://www.liveavatar.com/pricing
- LiveAvatar plans and getting started: https://help.heygen.com/en/articles/10035615-how-to-get-started-with-liveavatar
- LiveAvatar standalone subscription explanation: https://help.heygen.com/en/articles/12758516-introducing-liveavatar
- LiveAvatar FAQ: https://help.heygen.com/en/articles/12758866-liveavatar-faq
- Standard HeyGen pricing: https://www.heygen.com/en-in/pricing

### LiveAvatar public plan matrix

| LiveAvatar tier | Published monthly price | Credits | LITE minutes included | Session cap | Custom avatar |
|---|---:|---:|---:|---:|---|
| Free | $0 | 10 | 10 | 2 minutes | Public/preset avatar only; sandbox is available |
| Essential | $99 | 1,100 | 1,100 | 20 minutes | One 720p custom avatar included |
| Business | $475 | 6,000 | 6,000 | 60 minutes | One 1080p custom avatar included |
| Enterprise | Custom; published starting budget $24,000/year | Contract-defined | Contract-defined | Custom | Custom |

LITE uses one LiveAvatar credit per streaming minute; FULL uses two credits per minute. LITE means we bring the agent, speech recognition/voice and LLM; it is the path compatible with keeping Veridical Mind Core authoritative. FULL includes a managed agent stack and is not the intended architecture. LiveAvatar's current published pricing indicates Essential and Business overage of $0.095 and $0.09 per credit respectively when overage is enabled. Overage is off by default according to the current FAQ; it should remain off. Essential includes a custom 720p slot, Business one 1080p slot; additional 720p/1080p avatar slots are published at $49/month each. Verify the currently displayed account quote and add-on availability before planning around any feature.

The LiveAvatar Free plan now advertises API access and 10 monthly credits, but the session cap is two minutes and it is not the intended custom-avatar production path. Sandbox mode can be used for a short synthetic technical check without consuming paid credits. A paid regular HeyGen subscription must not be treated as a LiveAvatar paid plan.

### Normal HeyGen workspace seats

The current public standard HeyGen pricing page lists Business at $149/month and team members at $20 per seat/month. Business includes shared workspace and member invitation. Creator/Pro are not the standard shared-workspace tier. This is relevant only if Cristian's existing standard HeyGen plan is not already able to add Yashas. Do not upgrade; inspect the existing plan and invite path first.

## 2. Intended LiveAvatar implementation

- Use LiveAvatar LITE only. Keep the Core as the sole answer/evidence authority.
- Core determines A/B/C before audio or video work.
- A and B may proceed to the approved TTS/presentation path with their required qualifications and sources.
- C must abstain before TTS/video; no provider request or media asset may be created for Category C.
- LiveAvatar receives approved audio and is only the audiovisual rendering layer; it does not formulate a factual answer.
- The app needs session-authenticated browser transport, user microphone capture, speech recognition, interruption/cancellation and LiveKit/video handling. Existing protected media storage and buffered player are not by themselves a completed live conversational transport.

## 3. ElevenLabs plans, seats and voice cloning

Official sources:
- Pricing: https://elevenlabs.io/pricing
- Workspace members and seat types: https://elevenlabs.io/docs/overview/administration/workspaces/members
- Workspaces and sharing: https://elevenlabs.io/docs/overview/administration/workspaces/overview
- API keys: https://elevenlabs.io/docs/overview/administration/workspaces/api-keys
- Service accounts: https://elevenlabs.io/docs/overview/administration/workspaces/service-accounts
- Voice clone workflow: https://elevenlabs.io/docs/eleven-creative/voices/voice-cloning
- Zero Retention Mode: https://elevenlabs.io/docs/eleven-api/resources/zero-retention-mode

The current public monthly pricing page lists Starter $6, Creator $22, Pro $99, Scale $299 and Business $990, with Enterprise custom-priced (taxes/fees may apply). Starter includes Instant Voice Cloning; Creator and above include Professional Voice Cloning; Pro includes 44.1 kHz PCM API output; Scale includes service-account API keys and three PVC slots. The public seat documentation says self-serve plans include up to 11 Full Seats (including the owner) and 20 Basic Seats. A Full Seat gives full ElevenAPI and creative features; a Basic Seat can access ElevenAPI and shared resources, with limited ElevenCreative use. The named user API key feature requires a Full Seat. Service accounts are recommended for production backend use and require a multi-seat workspace/admin access; confirm actual workspace settings and access with Cristian.

A key restriction: ElevenLabs requires the voice owner to complete and verify their own Professional Voice Clone process. Cristian must create and verify his own PVC under his own account. An authorized engineer cannot create the PVC as if they were Cristian.

## 4. Critical Zero Retention Mode limitation

This affects the current Core integration design.

ElevenLabs documentation states that Zero Retention Mode is available only to selected Enterprise customers. Eligible TTS API endpoints support per-request `enable_logging=false` when the workspace has ZRM access. The Core adapter currently requires its `ELEVENLABS_ZERO_RETENTION_APPROVED=true` gate before using the provider.

Voice cloning itself is explicitly **not** ZRM-eligible:
- Instant Voice Cloning retains the audio samples and clone because the stored clone is needed for speech generation.
- Professional Voice Cloning also retains its training samples/model for the same reason.
- TTS requests can be ZRM-eligible for customers who have been granted ZRM, but setting `enable_logging=false` without an approved eligible Enterprise workspace is not sufficient.
- The provider UI is not covered by API Zero Retention Mode.

Therefore two separate processing steps must be approved and documented:
1. **Clone creation:** Cristian uploads his own recording and creates/verifies his own voice clone; agree the provider's retention/deletion terms for the stored voice model and source recording. ZRM does not remove this requirement.
2. **Runtime TTS:** The current Core adapter requires an eligible ZRM-approved workspace and uses the TTS streaming API with `enable_logging=false`. Do not bypass the code gate or send private source-derived answer text to a non-ZRM endpoint.

The account being paid, a PVC feature being listed, or an `enable_logging=false` parameter being present is not evidence of ZRM access.

## 5. Spend and account controls

- Use Cristian's existing paid accounts and the named team invitations. Do not create new personal or project accounts.
- Never request or use his password. Prefer named member/seat access; use only a scoped key when invited membership cannot provide required server access.
- Do not copy API keys, invite tokens or secret values into GitHub, Hub documents, chat or reports.
- Do not enable auto-renew, auto-reload, LiveAvatar overage or credit purchases without explicit approval.
- Provide the owner an itemized request showing provider, exact plan/add-on, incremental cost, credit/minute assumptions, use case, retention/training terms, data residency, deletion terms and why the current paid plan is insufficient.
- No purchase or provider call has been made by this research.

## 6. Engineering fit and remaining work

Existing Core code includes provider-neutral audio/video contracts, an ElevenLabs streaming TTS adapter with a ZRM approval gate, and a LiveAvatar LITE renderer. Core PR #94 is now merged on current main and prepares a separate custom-Cristian LITE path behind owner/provider gates. All provider flags remain off. The older draft PR #82 is closed as superseded. Post-merge Core CI passed 673 tests; PowerShell parsing and full-history Secret Scan also passed. This is preparation code, not a live-provider integration.

The production Investor application still registers no media provider. Its media response is `provider_not_configured`; existing media storage/player support buffered authenticated assets, not a full live conversation. Missing engineering includes the real media provider registration and Core authorization endpoint, local/on-device speech recognition/mic capture, browser LiveKit transport, owner-and-mother-specific authentication, turn interruption/cancel/logout handling in the live path, and a bilingual end-to-end measurement/acceptance run.

No actual plan, seat, custom avatar, voice ID, provider key, provider request, clone, media upload or live session has been verified. The 11–15 January demo remains an engineering target, not a guarantee.


## 7. 23 December implementation closeout

- Core PR #94 merged on current Core main; old PR #82 closed as superseded. The custom-Cristian LITE configuration/readiness path is in main, with disabled defaults. No provider account was accessed, no credentials/IDs were entered, and no provider call/media upload/custom avatar was performed.
- The public static site was reviewed and its unused Render build variable and local Core proxy were removed in PR #1. This proves only that the public site runtime does not call Render; Render service dependencies, storage and billing still require the read-only audit in Core issue #99.
- Site PR #4 patched the lockfile with compatible, non-forced dependency fixes. Post-merge `npm ci` and `npm audit --audit-level=low` both reported zero vulnerabilities; lint/build and Namecheap deployment passed. Site issue #3 is closed; issue #2 remains for manual production/accessibility smoke.
- The live Investor provider remains unregistered and responds with `provider_not_configured`. Required Core route orchestration, production media provider registration, microphone/ASR, browser LiveKit transport, separate mother tester and live E2E remain tracked in Core #96 and Investor #26.
