# Founder direction update — LLM/provider choice

**Date recorded:** 9 December 2026 (Asia/Kolkata)
**Recorded by:** Yashas Sadananda, Technical Lead
**Evidence form:** Yashas's direct report in the current project coordination conversation.

## Direction relayed

Yashas reports that Cristian confirmed the team may use any suitable LLM/provider and proceed with the planned work without treating model-provider choice as a blocker. The team should select the practical provider for the P0 evaluation and continue execution.

## Operational interpretation

- The earlier provider restriction is superseded for the P0 evaluation work covered by this update.
- Keep the canonical data classified `ADMIN_PRIVADO`.
- Preserve original authorship, attribution, source/version links, corrections and uncertainty.
- Continue excluding ambiguous inherited/unvalidated records and sensitive third-party material unless their own rights/permissions are independently established.
- This update does not constitute production deployment, public demonstration, voice/likeness provider, or legal/IP approval.
- The synthetic OpenAI E2E is complete; the real-corpus evaluation still needs to be executed and evidenced.

## Related implementation evidence

- Core PR #7 squash merge: `fa05fb82c046d8f6f63020c5270f361008d8ee24`.
- Investor PR #4 merge: `9c7aa5e334351d778e103a272d7257e8d96e1fae`.
- Core CI and Secret Scan succeeded on the PR #7 merge commit.
- The isolated synthetic OpenAI E2E passed for two synthetic identities; no real private records were sent in that run.