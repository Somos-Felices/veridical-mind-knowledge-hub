# LiveAvatar and ElevenLabs public entitlement research — 23 December 2026

**Purpose:** Prepare the 4 January account inspection and avoid spending against an assumed entitlement.  
**Evidence type:** Current public provider documentation only. This does not verify the private HeyGen/LiveAvatar or ElevenLabs workspace.

## LiveAvatar — public plan facts

The official LiveAvatar plan page and HeyGen Help Center describe LiveAvatar as a separate platform with its own plans, credits, avatars and API keys. A HeyGen login can be reused, but HeyGen subscriptions/credits/avatars are not automatically transferred into LiveAvatar.

### Free tier

- US$0; 10 LiveAvatar credits per month.
- Full API/integration access.
- Preset avatar library; watermark included.
- Maximum one concurrent session.
- Maximum two minutes per session.
- LiveAvatar LITE consumes one credit per minute; the free tier therefore supplies up to about 10 LITE streaming minutes per month. This is a small integration/demo test allocation, not sustained use.
- Free is suitable to verify a constrained API/LITE flow using a preset avatar. It does **not** establish access to a custom Cristian likeness.

### Essential

- US$99 per month.
- 1,100 credits per month.
- Includes one 720p custom avatar.
- Watermark removed.
- Unlimited concurrency and up to 20 minutes per session.
- Essential is the first published tier that includes a custom avatar. Additional custom-avatar slots are listed separately at US$49/month each.
- LiveAvatar's paid monthly subscription is separate from ordinary HeyGen Creator/Pro/Business entitlements. HeyGen API credits do not pay for LiveAvatar streaming.

### Decision for this project

1. First test whether the existing owner's LiveAvatar Free tier can support a **preset-avatar-only** integration smoke test, using synthetic content and the default dry-run until plan access is verified.
2. The Free tier cannot be treated as approval or entitlement for Cristian's custom avatar. The owner-created avatar requirement appears to need Essential at US$99/month.
3. The owner's stated remaining allocation is approximately US$50–80, so Essential exceeds the stated available balance by approximately US$19–49 before taxes/fees. Do not purchase it automatically.
4. Send Cristian the exact plan/price and confirm written approval for at most one month with auto-renew disabled before any paid activation.
5. Check whether the account already has any eligible existing credit, trial, legacy entitlement or custom-avatar allowance before requesting incremental spend.

## ElevenLabs — public plan and privacy facts

- Current public ElevenCreative pricing lists Professional Voice Cloning from the Creator tier (published monthly price US$22; first-month promotion may vary), with higher tiers also including it. Starter advertises Instant Voice Cloning, not Professional Voice Cloning.
- ElevenAPI has a separate public pricing/usage page. Its Free tier includes a limited API character allocation, but Voice Library voices are not available through the API on Free. Do not assume that a creative-plan subscription, team seat, API entitlement and a shared PVC are interchangeable; verify the actual workspace/voice/API permissions after the owner invites Yashas.
- ElevenLabs Zero Retention Mode is documented as a feature for select Enterprise customers. It is not a default entitlement for ordinary paid plans.
- ElevenLabs explicitly lists both Instant Voice Cloning and Professional Voice Cloning as **not eligible** for Zero Retention because clone training requires storage. That does not automatically rule out a separately approved runtime TTS request under ZRM, but clone creation/training and generated speech are separate data flows.
- Cristian will create and verify his own Professional Voice Clone and share it. Yashas should inspect the shared voice ID/access and plan/API capabilities; no cloning on Cristian's behalf.
- Until the actual account's ZRM/API/voice permissions and data-retention terms are confirmed, do not send private FMT source-grounded text or private source-derived prompts to ElevenLabs. Keep adapter gates closed; use only synthetic fixtures for technical tests.

## Official sources reviewed

- LiveAvatar plans/pricing: https://www.liveavatar.com/
- HeyGen Help Center — LiveAvatar getting started and Free plan: https://help.heygen.com/en/articles/10035615-how-to-get-started-with-liveavatar
- HeyGen Help Center — LiveAvatar FAQ and separation from HeyGen subscriptions: https://help.heygen.com/en/articles/12758866-liveavatar-faq
- ElevenLabs current pricing: https://elevenlabs.io/pricing
- ElevenAPI pricing: https://elevenlabs.io/pricing/api
- ElevenLabs Zero Retention Mode eligibility and product exclusions: https://elevenlabs.io/docs/eleven-api/resources/zero-retention-mode

## Unverified account-specific items

- Exact HeyGen account plan, seat limits, API keys/permissions and any legacy entitlements.
- Exact LiveAvatar workspace state, Free credits, trial/credit balance, LITE API key scope and custom-avatar eligibility.
- Exact ElevenLabs subscription/seat, API access, shared voice permissions and PVC status.
- Workspace data-retention settings, ZRM access, and any additional cost or tax.

These require owner account access; public pages cannot substitute for account inspection.
