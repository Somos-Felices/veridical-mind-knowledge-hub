# Participant-consent and local closeout status

**Date:** 12 December 2026  
**Founder instruction source:** `02_FOUNDER_COMMUNICATIONS/2026-12-12_CRISTIAN_FOLLOWUP_INSTRUCTIONS.md`  
**Core main at this update:** `fcea4a27ad2deeda3677a917f77224d1b2906445`  
**Investor main:** `175ad27d6235e728c661342ac0db66ab43b2b565`  
**Hub master before this note:** `5ab8585c4891e835e33de28a415abb00dd9efd18`

## Provider posture

- Core PR #41 and PR #42 are merged. Core defaults to `LLM_PROVIDER=off`; explicit off has precedence over the legacy deterministic test-only switch.
- Core CI on the PR #42 merge reported 470 passing tests; Secret Scan passed.
- The local operator reported the ignored Core `.env` contains one `LLM_PROVIDER=off` entry and all other lines were byte-preserved. A local process restart was performed; a slow readiness probe was not captured as a completed final assertion. This remains local evidence, not independently reproduced by Hub.
- No new real-corpus OpenAI requests were made during the subsequent closeout.
- Synthetic tests are separate and may use synthetic fixtures only.

## Participant written-consent boundary

Cristian instructed that no data or media for Karen, Demian or Marcela may enter any system without each individual's own written consent.

Investor PR #7 is merged at `175ad27d6235e728c661342ac0db66ab43b2b565`. The application now uses a signed metadata-only consent registry and blocks restricted identities without a valid individual grant. It rechecks scope before media operations. Investor CI and Secret Scan passed.

Core PR #44 is open pending automated code review. It adds the matching signed metadata-only registry check to Core identity/query, media and ingestion paths. At the time of this note:
- Core CI passed with 484 tests.
- Core Secret Scan passed.
- Codex review was still running; the PR is therefore not merged or accepted as complete.

No consent entries, keys or participant materials have been created or included. With no verified registry, Karen, Demian and Marcela remain blocked. Their written consent must be individually obtained and verified before any onboarding.

Known limitation: Core's ingestion guard can recognize explicit data-subject references, canonical subject references, and clear source-owner/author name matches. It cannot automatically identify every unknown alias or arbitrary untagged content. Ambiguous or unclassified material must remain isolated and unprocessed. Existing stored material has not been retroactively scanned or migrated by these PRs.

## Evaluation and audit status

Cristian's Q36 source-owner direction is that the subject is not established and B is correct. The latest report's `es-a-q36` and `en-a-q36` observed A outputs are therefore classified as overclaims in the private review materials. The frozen historical A/A labels have not been changed.

Q43 remains pending independent adjudication. The latest development report remains historical development evidence, not independent acceptance.

Historical OpenAI audit evidence remains limited:
- 70 report-derived successful generation outcomes across five report inventories.
- 14 additional connection-error attempts with unknown provider receipt/transmission.
- These counts do not prove unique provider calls.
- Provider request IDs, independently verified per-request timestamps, token usage and actual spend are not retained in raw Gateway/MRM records.
- Account-owner Usage and Cost exports for 9–12 December are still required to establish actual usage and spend.

## Knowledge Hub handling

The Hub stores versioned project memory and source-of-truth records, but it does not automatically capture every conversation. Updates and local indexing require deliberate ingestion. The local operator preserved the older dirty Hub checkout and its modified index files; a clean worktree at the prior Hub master validated, while ingest was skipped pending protected-content clearance.

This note deliberately excludes formulas, model thresholds, patent-sensitive details, source excerpts, raw testimony, prompts, private traces, consent documents, credentials and account exports. The circulated technical handover PDF is not copied into the Hub.

## Remaining formal acceptance dependencies

- Complete Core PR #44 review and merge only if review and CI remain clean.
- Verify the merged Core consent behavior in the operator's local Windows runtime.
- Individually obtain and verify written consent before any K/D/M data or media is admitted.
- Complete the report-by-report source inventory and reconcile account Usage/Cost exports.
- Complete independent answer, locator and language reviews using the final founder-approved sample.
- Complete Q43 adjudication, reviewer/confidentiality/secure-transfer/budget decisions, and the formal P0 acceptance criteria and disposition.

Engineering completion does not itself constitute formal P0 acceptance.
