# Founder Instruction Register

This register captures operative founder instructions and permission boundaries. Historical instructions are preserved; a later instruction supersedes an earlier one only to the extent explicitly stated.

| Date | Instruction | Scope | Status | Evidence |
|---|---|---|---|---|
| 6 Dec 2026 | Keep the canonical pre-certification package staging-only; all records remain `ADMIN_PRIVADO`; no external API or third-party transfer. | Canonical package, local staging and processing boundary. | Binding; remains in force. | `SRC-00019`, `SRC-00089`–`SRC-00106`, prior WhatsApp source record. |
| 6 Dec 2026 | Preserve eight correction rows with NULL target BIO IDs as NULL. | Correction governance. | Binding; no inferred target mapping. | `SRC-00090`. |
| 6 Dec 2026 | Keep six Miami variants as unresolved questions, not confirmed corrections. | Variant/correction governance. | Binding; unresolved. | `SRC-00093`. |
| 6 Dec 2026 | Keep six editorially inferred correction links pending human review. | Correction-link governance. | Binding; review pending. | `SRC-00099`. |
| 6 Dec 2026 | Treat original ZIPs under `06_ARCHIVOS_ORIGINALES_NO_INGESTAR` and the R1 archive as audit copies, not additional ingestion targets. | Source ingestion. | Binding; remains in force. | `SRC-00107` and prior package instructions. |
| 9 Dec 2026 | Proceed with a first batch of Cristian's direct first-person testimony records for private local evaluation only. | Narrow source subset and one evaluation purpose. | Approved; record-level manifest and exclusions must be enforced before execution. | `COMMS-2026-12-09-01`; WhatsApp screenshot/transcription supplied by Yashas. |
| 9 Dec 2026 | Exclude the 11 inherited unvalidated records, sensitive information about children/family/other people, unresolved corrections and Miami variants from the approved batch. | Exclusions for the 9 Dec evaluation batch. | Binding for this batch. | `COMMS-2026-12-09-01`. |
| 9 Dec 2026 | Keep all material `ADMIN_PRIVADO`; use no external APIs. | Approved evaluation batch and existing canonical material. | Binding; no access-level promotion. | `COMMS-2026-12-09-01`. |

| 12 Dec 2026 | Set the default generator to off until explicit written approval; fail closed. | Core runtime default. | Binding; implementation tracked in Core PR #41 and must be verified locally after merge. | Verbatim record: `2026-12-12_CRISTIAN_FOLLOWUP_INSTRUCTIONS.md`. |
| 12 Dec 2026 | Keep formulas, thresholds and patent-sensitive details out of the Knowledge Hub and AI-tool sessions; do not circulate the project handover report. | Documentation and information-handling boundary. | Binding; sanitization review required. | Verbatim record: `2026-12-12_CRISTIAN_FOLLOWUP_INSTRUCTIONS.md`. |
| 12 Dec 2026 | Do not place any data or media for Karen, Demian or Marcela into any system without each person's written consent. | All source intake, corpus storage, identity configuration, AI processing and media workflows. | Binding; identities remain unonboarded until consent is recorded and enforced. | Verbatim record: `2026-12-12_CRISTIAN_FOLLOWUP_INSTRUCTIONS.md`. |
| 12 Dec 2026 | Provide the latest outputs for es-a-q36/en-a-q36, a report-by-report source inventory for all five evaluation reports, and the available account usage/token/spend audit. | P0 evidence and exposure audit. | Requested deliverables; local private reports and account-owner Usage export required. | Verbatim record: `2026-12-12_CRISTIAN_FOLLOWUP_INSTRUCTIONS.md`. |

## Interpretation rules

- The 9 Dec authorisation is not approval for all 150 records.
- It does not reclassify data, authorise external processing, or authorise production use.
- The approval is explicit for the category and purpose stated. The remaining prerequisite is local mapping and fail-closed enforcement of the eligible source IDs and exclusions.
- Any ambiguous record must be held out rather than inferred into the authorised batch.
- A later change to source scope, purpose, classification, provider or audience requires a separate explicit owner instruction.
- Raw `ADMIN_PRIVADO` content and excluded family/third-party details must not be copied into cloud AI workspaces or general Git documentation.

## 21 December 2026 — latest binding instructions

| Date | Instruction | Scope | Status |
|---|---|---|---|
| 21 Dec 2026 | Use only records in the forthcoming 38-record register (28 BIO, 10 testimonies); 21 pending, remainder excluded. This replaces prior five-record scope. | FMT P0 source scope. | Scope approved by count; exact register/source IDs pending. No record use before reconciliation. |
| 21 Dec 2026 | Cristian does 14 answer and 20 source/locator reviews; independent bilingual reviewer does Q43 and 14 language reviews after accepting written confidentiality terms. | P0 human reviews. | Pending reviewer identity/contact and terms. |
| 21 Dec 2026 | Review package, raw traces and source inventory only in restricted Drive under Cristian's account, shared to named emails. No attachments, GitHub, WhatsApp or AI tools. | Confidentiality and secure transfer. | Binding. |
| 21 Dec 2026 | Freeze approved P0 contract: 85% overall, A ≥80%, B/C ≥90%, zero expected-C false-safe, zero overclaims, full human review and A/B/C demonstration. | P0 acceptance. | Approved/frozen. |
| 21 Dec 2026 | Real-source Investor path only local/internal for Cristian using approved register until P0 accepted; synthetic fixtures for all other integration. | Product audience. | Approved in principle; disabled pending exact register and owner-only access guard. |
| 21 Dec 2026 | Show AI disclosure at start and throughout; expandable evidence references; explained C abstention; B separates established facts from missing facts. | Initial FMT UI. | Approved. |
| 21 Dec 2026 | Responsive mobile web only; no native app; iPhone Safari/Android Chrome; portrait first; accessible contrast, scalable text and labeled controls. | Mobile. | Approved; device acceptance tests pending. |
| 21 Dec 2026 | Spanish first, English second; natural Chilean Spanish target; long-term real-time avatar but first release text-first. | Voice/avatar. | Approved direction; provider/media remains gated. |
| 21 Dec 2026 | Karen, Demian and Marcela excluded from active work until FMT slice accepted. | Identity scope. | Binding. |
| 21 Dec 2026 | Session data 24h; aggregate audit 12 months; deletion within 7 days; backup 30 days; private restore only with written approval and reapply deletions/revocations after restore. | Privacy/operations. | Policy binding; technical verification pending. |
| 21 Dec 2026 | Backups local/encrypted; access only Cristian/Yashas; RPO 24h/RTO 48h; complete isolated restore rehearsal. | Backup. | Direction approved; rehearsal pending. |
| 21 Dec 2026 | Hosting/provider accounts under Veridical Mind SpA, credentials with Cristian; region pending legal check. | Hosting. | Binding direction; no purchase/provisioning. |
| 21 Dec 2026 | External beta needs individual accounts, admin-controlled invitations, admin MFA, roles, per-identity grants, expiry/revocation and admin audit; about ten initial users. | External beta. | Approved requirements; vendor selection remains unapproved. |
| 21 Dec 2026 | No spend without itemized written estimate and owner approval per item; monthly ceiling later. | Procurement. | Binding. |
| 21 Dec 2026 | Agreement milestone definitions match frozen P0 contract and include IP assignment. | Legal. | Pending counsel draft/execution. |
| 21 Dec 2026 | P0 disposition target 31 Jan 2027; no clinical claims until reviewer appointed. | Schedule/clinical scope. | Binding. |

## 22 December 2026 — avatar and voice authorization

| Date | Instruction | Scope | Status |
|---|---|---|---|
| 22 Dec 2026 | Use only Cristian's own Spanish/English voice recordings and his own video footage to create his voice clone and avatar. | Cristian's personal voice/avatar media. | Explicitly authorized for this purpose; no other person's media. No media has yet been uploaded or processed. |
| 22 Dec 2026 | Build a real-time conversational avatar in parallel with P0; answer only from the approved 38-record scope and preserve A/B/C. | Cristian/FMT internal avatar. | Authorized scope; exact source register/version/locator/Qdrant mapping still gates source use. |
| 22 Dec 2026 | Internal use only for Cristian and his mother; no external users or sharing. | Avatar audience. | Binding initial audience. Mother is first tester, not an independent P0 reviewer. |
| 22 Dec 2026 | Run evaluation questions through voice/video avatar, not text alone. | Avatar evaluation. | Authorized; preserve locked P0 holdout and keep expected answers/labels out of the agent. |
| 22 Dec 2026 | No new paid plans, credits or upgrades without written approval. | HeyGen, ElevenLabs, agent and related services. | Binding; 21 Dec itemized estimate and written owner approval per purchase also remain binding. |

The 22 December record supersedes the 19 December synthetic-only media restriction only for Cristian's own media and the stated Cristian-plus-mother internal avatar use. It does not authorize other participants, hosted LLM processing of private sources, external sharing, other identities or new paid spend without approval. See `2026-12-22_CRISTIAN_REALTIME_AVATAR_AUTHORIZATION.md`.
