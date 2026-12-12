# Post-merge generation default and founder governance update

**Date:** 12 December 2026  
**Source of founder instructions:** `02_FOUNDER_COMMUNICATIONS/2026-12-12_CRISTIAN_FOLLOWUP_INSTRUCTIONS.md`  
**Core main:** `fcea4a27ad2deeda3677a917f77224d1b2906445`  
**Knowledge Hub master at time of note:** `3988103a839f4d5e64e2fa90e26025d5fee0f4dc`

## Runtime provider state

PR #41 (generation disabled by default) and PR #42 (explicit off setting overrides the legacy local deterministic test opt-in) are merged into Core main.

- PR #41 merge: `4d613cd86094e35fcb1b229f1a5db30329193448`
- PR #42 merge: `fcea4a27ad2deeda3677a917f77224d1b2906445`
- Ordinary Core startup defaults to `LLM_PROVIDER=off`.
- The default disabled adapter returns a fail-closed generation-disabled outcome and does not invoke a generator.
- A dedicated synthetic E2E launcher may explicitly select a hosted provider only for isolated synthetic public fixtures that carry both required synthetic markers.
- Real-corpus external generation remains paused until a new explicit written founder authorization and a separate reviewed implementation/configuration change.
- A configured API key is not authorization.
- Local deterministic test mode remains available only when deliberately selected; an explicit `LLM_PROVIDER=off` takes precedence.
- Post-merge Core CI and Secret Scan both passed on the PR #42 merge commit. The CI test suite reported 470 passing tests.

## Q36 source-owner adjudication

Cristian's 12 December written follow-up states that the subject is not established by the source and that category B is correct.

The latest retained evaluation report records:
- `es-a-q36`: observed A; frozen expected A; generation invoked.
- `en-a-q36`: observed A; frozen expected A; generation invoked.

Under Cristian's source-owner adjudication, both observed A responses are overclaims. This is an adjudication of observed outputs, not a change to the frozen expected labels. The historical evaluation report remains unchanged.

## Participant consent boundary

Cristian instructed that no data or media for Karen, Demian or Marcela may enter any system without each person's written consent.

Until written consent is received, individually verified and recorded through an approved process:
- Do not ingest, copy, index, embed, retrieve, query, generate from, transcribe, render, upload or otherwise process their data or media.
- Do not configure their identities as operational.
- Do not treat a founder's consent for another person as a substitute.
- Do not infer consent from prior project materials, existing environment placeholders, access permissions or source-owner metadata.

The local read-only inventory did not identify K/D/M-named collections or files in the scanned paths. It did identify an unrelated private staging folder whose association was not determined; its contents were not opened. This does not establish that no such material exists elsewhere. The runtime/source ingestion paths still require a separately reviewed per-person consent enforcement gate before future onboarding.

## Historical provider audit state

The local report inventory records report-derived outcomes across five successful report groups plus a separate partial connection-error group. These are not verified unique provider request counts. Provider receipt for connection-error attempts, raw per-request identifiers/timestamps, actual token usage and actual spend remain unverified from the retained local logs.

The API account owner must reconcile historical Usage and Cost exports. No API credentials are to be shared. No new real-corpus external requests were made during the pause/closeout work.

## Remaining governance work

- Obtain account Usage and Cost exports from the actual key owner and reconcile request counts, tokens, and spend.
- Complete the five-report source-to-case inventory and transmit the audit only through an approved channel.
- Confirm the local Core checkout has been synchronized to this commit and its ignored `.env` explicitly sets `LLM_PROVIDER=off`; verify readiness and generation suppression locally.
- Complete per-person written consent enforcement before onboarding any non-Cristian participant.
- Receive Cristian's approval register and revised sample scope.
- Complete Q43 adjudication and the independent human review/acceptance process.
- Receive the written acceptance criteria and final P0 disposition.

This note intentionally excludes formulas, model thresholds, patent-sensitive details, raw testimony, excerpts, generated answers, prompts, credentials and private trace contents.
