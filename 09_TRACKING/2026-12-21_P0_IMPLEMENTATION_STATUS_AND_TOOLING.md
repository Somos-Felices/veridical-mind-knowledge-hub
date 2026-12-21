# P0 implementation status — 21 December 2026

**Authority:** Cristian's owner response supplied by Yashas in the project conversation on 21 December 2026, current GitHub default branches and recorded GitHub Actions results.  
**Status:** Engineering controls and documentation updated; P0 evidence collection and acceptance remain OPEN.  
**No private evidence:** This file contains no owner source register, source excerpt, case question, answer, locator, trace or reviewer material.

## Repository state

| Repository | Default branch / commit | Current status |
|---|---|---|
| Core | main / b6103d3b1cfd24c288b0f6b98ced91e50d4f4d82 | PRs #77–#81 merged. PR #80 head CI: 634 tests; PR #81 head CI: 638 tests. Full-history Secret Scan passed on both. |
| Investor Demos | main / 247f65c2afb267fa75c51776ab8342acf39c9b79 | PR #23 and PR #24 merged. PR #24 head Investor CI: 71 tests; full-history Secret Scan passed. Local owner auth code exists but is disabled by default. |
| Knowledge Hub | master / 835cb3164d5a659cb05e4d0c6a666f0479045a79 | PRs #28–#30 merged owner response, contract and implementation snapshot. This PR updates the snapshot for later Core/Investor engineering. |

## Changes now in Core / Investor / Hub

### Core PR #77 — merged

- Partial-evidence B responses are required to distinguish established facts from facts not established by the evidence.
- Added deterministic English/Spanish response-language routing and Spanish Category C refusal behavior.
- Added optional daily aggregate audit archival with 365-day pruning; no raw questions, answers, evidence text or session identifiers are added to those aggregate records.
- Retention/deletion and local backup/restore runbooks now reflect the 21 Dec owner requirements: temporary session state ≤24 hours, aggregate audit retention 12 months, deletion requests ≤7 days, local backups retained 30 days, restore requires Cristian's written approval, and deletions/revocations are reapplied after restore.
- Added supplemental synthetic Chilean-Spanish voice prompts; no Cristian voice clone was produced and no paid provider was activated.

### Investor Demos PR #23 — merged

- Added the exact owner-approved AI-representation disclosure at entry and in the interface.
- Added A/B/C display, partial/insufficient evidence notices, expandable source references and source/locator metadata presentation.
- Added responsive and keyboard-focus behavior, plus English/Spanish interface labels for the evidence state.
- Generic app access is still not proof of Cristian's identity. Do not expose the 38-record private register through the shared demo code or a public route.

### Core PR #78 — merged

Branch: codex/approved-p0-evaluation-tooling-20261221  
PR: https://github.com/Somos-Felices/veridical-mind-core/pull/78  
Squash merge to main: 0dd37be8fd23a92d34991957ccecd62d47a98c64  
Validated PR head: 9492688a44f22d74665ab588e9c1f3381726a02d.

The PR adds:
- Strict manifest validation for exactly 38 source records (28 BIO / 10 TESTIMONY), owner-supplied source-line hashes and locators, unique Qdrant point mappings, and explicit CANONICAL_BIO / PRESERVED_TESTIMONIAL source typing.
- Strict validation of the 60 adjudicated-case layout (20 A / 20 B / 20 C, 30 EN / 30 ES, at least 20 EN-question / ES-source).
- A seeded, immutable stratified holdout lock. Default: 30 cases (10 per category), exceeding the 20% minimum and leaving 30 calibration cases; 12 is still the minimum allowed size. The lock and all raw evaluation files must remain under the git-ignored private path/restricted Drive.
- Private-only materialization of the holdout and export of its NLI facets without exposing expected support labels to the runtime scorer.
- A P0 mode in the local runner that applies the frozen 85% accuracy / 80% A recall / 90% B and C recall floors. C cases search the complete approved 38-record scope, rather than being restricted to an empty expected-citation list.
- A fail-closed source mapping and BIO/testimony type check in the owner-evaluation retriever/authorization path.
- Synthetic unit fixtures only. No owner register, case catalog, holdout IDs, source text, or actual evaluation report is included in GitHub.

Validation on the PR head: Core CI passed 623 tests plus dependency, Python compilation and diff checks (run #293); full-history Secret Scan passed (run #320). The PR was then squash-merged. These checks validate repository code and synthetic fixtures only; no local Qdrant or owner-source run is claimed.

### Additional merged engineering — 21 December 2026

#### Core PR #79 — exact source-version and locator binding
PR: https://github.com/Somos-Felices/veridical-mind-core/pull/79  
Merge: `dab3a0450570e77e9a49c6c9b3a668bf5c06b9c1`.

Each approved source-line hash is now bound to its exact source version, canonical document/point-source IDs and approved locator IDs. Live Qdrant payload validation and the local authorization preflight verify those mappings. The P0 report audit checks the returned source document, point-source ID, version and locator IDs against the approved register and case-adjudicated citation set. Synthetic tests only; no private Qdrant points were accessed or changed.

#### Core PR #80 — dedicated local Cristian/FMT query route
PR: https://github.com/Somos-Felices/veridical-mind-core/pull/80  
Merge: `0e2844b3cb9d63077ffb0db09af299908ddafaa5`. Validated PR head `75867a00f028f89868cb6ad1edfa77128ee618aa`: Core CI passed 634 tests (run #298); full-history Secret Scan passed (run #326).

A separate `POST /investor-demo/fmt-owner/query` route now exists, distinct from the generic synthetic-only endpoint. It requires loopback access, the Investor bearer token, an exact owner scope ID, an enabled owner manifest gate, the verified 38-record source map, matching local corpus/collection, and a successful live Qdrant owner-scope check of purpose-bound markers, private pending status, exact versions/locators and lifecycle tombstones. It requires local Ollama; hosted LLMs and external telemetry are rejected. It is text-only, returns the exact scope echo and media unavailable state. Every example gate remains false/blank. No real source was queried or authorized.
Runbook: Core `docs/FMT_LOCAL_OWNER_ONLY_ROUTE.md`.

#### Investor PR #24 — separate local owner authentication
PR: https://github.com/Somos-Felices/veridical-mind-investor-demos/pull/24  
Merge: `247f65c2afb267fa75c51776ab8342acf39c9b79`. Validated PR head `63a0c3c6fb39de7d142c73b2be29e0c2ccf6e233`: Investor CI passed 71 tests (run #69); full-history Secret Scan passed (run #101).

Investor now requires a second distinct 32+ byte owner credential for Cristian, delivered only by a loopback sign-in after the internal demo session. It uses a separate short-lived HttpOnly/SameSite cookie. Cristian query and media/job/ack/read paths require the owner session; shared demo code alone cannot query Cristian. The browser never stores owner credentials. Investor passes the fixed owner scope ID to Core and rejects a response without the exact scope echo. Karen, Demian and Marcela remain gated until `FMT_FIRST_SLICE_ACCEPTED=true` and individual verification/consent passes. All example owner credentials/flags remain blank/false.

This is an internal local owner gate, not an external-beta OIDC/MFA identity system.

#### Core PR #81 — complete P0 audit report and B structure
PR: https://github.com/Somos-Felices/veridical-mind-core/pull/81  
Merge: `b6103d3b1cfd24c288b0f6b98ced91e50d4f4d82`. Validated PR head `91d741f5fd95cd1d46b8ec1d6777bbbc9577b545`: Core CI passed 638 tests (run #302); full-history Secret Scan passed (run #330).

P0 aggregate audit now reports accuracy and category recall numerators/denominators, per-class precision/recall/F1, macro-F1, full confusion matrix, EN/ES subgroup results, sanitized human-review counts, traceability and safety violation counts. It requires the local Ollama provider and checks that expected-B answers contain both exact language-specific section headings. Core's B prompt explicitly prescribes those English/Spanish headings. No raw case text or reviewer notes are included in the aggregate audit output.

## Not completed — evidence or external access required

1. **Owner source register:** exact 38 approved record IDs, versions, line hashes, locator IDs and point mappings are not yet delivered. The 21 pending owner-review records and excluded records remain out of scope. No source is selected by inferring from counts.
2. **60-case benchmark:** actual owner-adjudicated questions/facets, expected categories and evidence mappings are not present. The repository contains tooling only, not a fabricated benchmark.
3. **Local Qdrant:** no staging collection, local environment file, live point data, or user-machine filesystem was accessed. Exact source-version/locator preflight tooling is implemented, but it has not been run. The owner-evaluation preflight/apply process, local-only run, source/locator trace check and actual holdout audit have not been run.
4. **Human review:** Cristian's 14 answer reviews and 20 locator reviews remain outstanding. Independent reviewer name/contact and written confidentiality terms are pending; Q43 and 14 language reviews remain outstanding. The review package stays only in Cristian's restricted project Drive folder shared to named emails.
5. **Owner acceptance:** A/B/C demonstration and the independent report are prerequisites. Cristian retains final authority and must accept in writing. The 31 January 2027 P0 disposition target is not a beta-release date.
6. **Owner-only Investor access:** the separate Core/Investor owner-only code boundary is merged but disabled by default. The exact register and Qdrant source/version/locator mapping remain missing; no source points have been authorized and no real-source request has been tested. The existing shared access code cannot establish the viewer is Cristian. Secure owner identity/session enforcement and local end-to-end verification remain necessary before actual source use.
7. **Restore rehearsal:** cannot be certified without the local encrypted backup artifact, local ACL/encryption evidence, matching Qdrant version/image and isolated restore environment. The historic WAL restore failure is not resolved by documentation or CI.
8. **Hosting, voice and avatar:** hosting region awaits legal review. Provider accounts/purchases remain unapproved. Synthetic voice/avatar spikes only; no participant media or voice cloning. Clinical claims remain prohibited pending a named reviewer.
9. **External beta:** no external rollout. Individual accounts, admin-managed invitations, admin MFA, identity-specific grants, expiry/revocation and audit must be implemented and tested before a later owner-approved beta.

## Operating rule

Until the owner register and restricted review channel arrive, continue only synthetic/local code changes and documentation. Do not access or place private evaluation material in GitHub, AI tools, email attachments or WhatsApp. Do not activate hosted LLM processing, spend money, provision hosting, onboard other identities or deploy an external beta.
