# P0 implementation status — 21 December 2026

**Authority:** Cristian's owner response supplied by Yashas in the project conversation on 21 December 2026, current GitHub default branches and recorded GitHub Actions results.  
**Status:** Engineering controls and documentation updated; P0 evidence collection and acceptance remain OPEN.  
**No private evidence:** This file contains no owner source register, source excerpt, case question, answer, locator, trace or reviewer material.

## Repository state

| Repository | Default branch / commit | Current status |
|---|---|---|
| Core | main / 0dd37be8fd23a92d34991957ccecd62d47a98c64 | PR #77 and PR #78 merged. PR #78 head Core CI passed (623 tests, run #293); full-history Secret Scan passed (run #320). |
| Investor Demos | main / 0d19c17877861281d163d04581f730bc85f9f141 | PR #23 merged. Application CI and Secret Scan passed. Real-source owner-only path remains disabled/not authorized in code for actual corpus use. |
| Knowledge Hub | master / 00aab2d0b8872b769966b6cbd7114d56e9106787 | PR #28 recorded the owner response/contract; PR #29 merged the current status and P0 implementation snapshot. |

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

## Not completed — evidence or external access required

1. **Owner source register:** exact 38 approved record IDs, versions, line hashes, locator IDs and point mappings are not yet delivered. The 21 pending owner-review records and excluded records remain out of scope. No source is selected by inferring from counts.
2. **60-case benchmark:** actual owner-adjudicated questions/facets, expected categories and evidence mappings are not present. The repository contains tooling only, not a fabricated benchmark.
3. **Local Qdrant:** no staging collection, local environment file, live point data, or user-machine filesystem was accessed. The owner-evaluation preflight/apply process, local-only run, source/locator trace check and actual holdout audit have not been run.
4. **Human review:** Cristian's 14 answer reviews and 20 locator reviews remain outstanding. Independent reviewer name/contact and written confidentiality terms are pending; Q43 and 14 language reviews remain outstanding. The review package stays only in Cristian's restricted project Drive folder shared to named emails.
5. **Owner acceptance:** A/B/C demonstration and the independent report are prerequisites. Cristian retains final authority and must accept in writing. The 31 January 2027 P0 disposition target is not a beta-release date.
6. **Owner-only Investor access:** no real-source path is enabled. The existing shared access code cannot establish the viewer is Cristian. Secure owner identity/session enforcement and local end-to-end verification remain necessary before actual source use.
7. **Restore rehearsal:** cannot be certified without the local encrypted backup artifact, local ACL/encryption evidence, matching Qdrant version/image and isolated restore environment. The historic WAL restore failure is not resolved by documentation or CI.
8. **Hosting, voice and avatar:** hosting region awaits legal review. Provider accounts/purchases remain unapproved. Synthetic voice/avatar spikes only; no participant media or voice cloning. Clinical claims remain prohibited pending a named reviewer.
9. **External beta:** no external rollout. Individual accounts, admin-managed invitations, admin MFA, identity-specific grants, expiry/revocation and audit must be implemented and tested before a later owner-approved beta.

## Operating rule

Until the owner register and restricted review channel arrive, continue only synthetic/local code changes and documentation. Do not access or place private evaluation material in GitHub, AI tools, email attachments or WhatsApp. Do not activate hosted LLM processing, spend money, provision hosting, onboard other identities or deploy an external beta.
