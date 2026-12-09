# Data Governance and Canonical Source Lifecycle — Evidence Index

## Implementation and architecture
Core code: src/micd/corpus.py defines source/claim/locator/manifest schemas and statuses; src/micd/source_registry.py centralises fail-closed eligibility; src/micd/corpus_ingestor.py validates manifest and lifecycle before versioning/chunking/Qdrant write. The 6 Dec canonical package exposes BIO, testimony, correction, question, variant, source-hash, module, QA, traceability and schema artifacts under SRC-00089 through SRC-00106.

## Historical development
On 6 Dec Cristian provided the canonical pre-certification package: 104 BIOs, 46 testimonies, 15 corrections, 14 question states and six Miami variants plus governance/validation/traceability/schema files. The owner instructed staging only, ADMIN_PRIVADO, no external API/third-party transfer, audit-only ZIP originals and preservation of unresolved correction/question states. Yashas reported archive integrity, SHA-256 and schema validation. On 8 Dec 18:09 he reported 150 records reconciled/preserved/retrievable in isolated staging, with owner approval for local answer-evaluation subset still pending.

## Evidence and test scope
SRC-00019 package; SRC-00089 BIO_CANONICO_104; SRC-00090 CORRECCIONES_15_PRECERT; SRC-00091 PREGUNTAS_14_ESTADOS_PROPUESTOS; SRC-00092 TESTIMONIOS_46_PRESERVADOS; SRC-00093 VARIANTES_MIAMI_6; SRC-00094 original hashes; SRC-00095 modules; SRC-00096 privacy proposal not approved; SRC-00097 blockers; SRC-00098 validation; SRC-00099 correction-link review; SRC-00100 BIO traceability; SRC-00101–SRC-00106 schemas/specs; WhatsApp export records 6 Dec instructions and 8 Dec staging report.

## Coverage gaps
This GitHub review has package inventory, extracted project history and the owner/engineering reports, not the local ADMIN_PRIVADO staging database or raw data. No 150-row record-level contents are added to Git. Do not infer that validation of package schemas proves evidence accuracy or owner approval.


## 9 Dec 2026 owner-authorisation evidence

`COMMS-2026-12-09-01` records Cristian's explicit approval for a first private local evaluation batch limited to his direct first-person testimony records, with the stated exclusions and no external APIs. The source evidence was provided as WhatsApp screenshots and a transcription by Yashas; raw screenshots and raw voice notes are not committed.

**Not yet evidenced:** exact local source-ID manifest, excluded-set counts/checks, isolation/network verification, evaluation run ID, traces or accepted answer-quality results. This communication authorises the narrow purpose; it does not prove execution or acceptance.
