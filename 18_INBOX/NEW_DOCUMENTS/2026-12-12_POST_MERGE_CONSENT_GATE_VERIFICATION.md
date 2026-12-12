# Post-merge consent-gate verification

**Date:** 12 December 2026  
**Founder instruction source:** `02_FOUNDER_COMMUNICATIONS/2026-12-12_CRISTIAN_FOLLOWUP_INSTRUCTIONS.md`

## Final merged repository revisions

- Core main: `41e3bbbf7ae1bc00c61689c0c531cd65c5eed68f`
- Investor main: `175ad27d6235e728c661342ac0db66ab43b2b565`
- Knowledge Hub master before this note: `e900f0d70cef40ab2d3eb8bdc4dd40a749d64c7c`

Core provider defaults-off changes (PR #41/#42) remain included in Core main:
- Ordinary Core runtime defaults to `LLM_PROVIDER=off`.
- Explicit `LLM_PROVIDER=off` takes precedence over the legacy deterministic test opt-in.
- Real-corpus OpenAI processing remains paused.
- OpenAI synthetic test use is a separate explicitly selected synthetic-fixture path.

## Individual written-consent enforcement

Investor PR #7 is merged at `175ad27d6235e728c661342ac0db66ab43b2b565`.

Core PR #44 is merged at `41e3bbbf7ae1bc00c61689c0c531cd65c5eed68f`.

Both applications use the same signed metadata-only consent register configuration. No consent entries, secret keys, or participant documents are included in either repository. A missing or invalid registry keeps the restricted identities unavailable. Media scopes are checked separately, and Core revalidates registry status during subsequent identity resolution/turn handling.

Post-merge Core CI reported **484 passing tests**. Core Secret Scan passed. Investor CI and Secret Scan passed on its merge commit.

The automated Codex review for Core PR #44 remained in a running state when the merge was performed; the merge decision used direct diff inspection and green full-suite/secret-scan checks. This distinction is retained rather than described as a completed clean Codex review.

## Consent and data boundaries

- No written consent was supplied for Karen, Demian or Marcela; no registry entries were created.
- All three remain blocked in production identity, query, ingestion and media paths unless their own written consent is individually verified and recorded with the relevant scopes.
- Synthetic test fixtures are synthetic only and are not participant consent or participant data.
- Ingestion enforcement identifies subjects from explicit `data_subject_refs`, canonical metadata refs, and recognizable source owner/author labels. Unknown aliases and arbitrary untagged content cannot be automatically classified. Such material remains quarantined/unprocessed pending human classification and consent verification.
- Existing stored data has not been retroactively scanned or migrated by the consent PRs.

## Local runtime status

The local operator reported:
- The ignored Core `.env` contains one `LLM_PROVIDER=off` entry, with other lines byte-preserved.
- A normal loopback Core process was started and later stopped.
- A readiness request was slow; a definitive final readiness assertion was not supplied in the local closeout.

Therefore the repository default is merged and CI-verified, but local Windows readiness/generation suppression should not be described as independently verified from the evidence available to this Hub update.

## Evaluation, billing and acceptance

- Q36: founder adjudication is that the subject is not established and B is correct. The latest `es-a-q36` and `en-a-q36` observed A results are classified as overclaims in the private review materials. Frozen labels remain unchanged.
- Q43 remains pending independent review.
- The latest frozen development evaluation is unchanged; no rerun or retuning was performed.
- Historical provider outcomes remain report-derived, not verified unique request counts. Actual account usage/tokens/spend still require the OpenAI account owner's Usage and Cost exports for 9–12 December.
- Independent answer/locator/language reviews, reviewer designation, confidentiality and secure-transfer arrangements, reviewer quote and spending approval, source register/sample sizing, and formal P0 acceptance criteria/disposition remain outstanding.

This update intentionally excludes formulas, thresholds, patent-sensitive details, source excerpts, raw testimony, prompts, private traces, consent documents, credentials and API account exports. The earlier technical handover PDF is not copied or linked.
