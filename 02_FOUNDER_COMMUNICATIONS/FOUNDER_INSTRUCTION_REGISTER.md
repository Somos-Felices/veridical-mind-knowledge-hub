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

## Interpretation rules

- The 9 Dec authorisation is not approval for all 150 records.
- It does not reclassify data, authorise external processing, or authorise production use.
- The approval is explicit for the category and purpose stated. The remaining prerequisite is local mapping and fail-closed enforcement of the eligible source IDs and exclusions.
- Any ambiguous record must be held out rather than inferred into the authorised batch.
- A later change to source scope, purpose, classification, provider or audience requires a separate explicit owner instruction.
- Raw `ADMIN_PRIVADO` content and excluded family/third-party details must not be copied into cloud AI workspaces or general Git documentation.
