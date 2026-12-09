# Data Governance and Canonical Source Lifecycle — Overview

## Purpose
Control every transition from original source to approved evidence: source identity/version, provenance, rights, sensitivity, owner approval, identity/corpus binding, exact locators, claim relations, transformation history, correction, revocation and supersession.

## Implementation map
Core code: src/micd/corpus.py defines source/claim/locator/manifest schemas and statuses; src/micd/source_registry.py centralises fail-closed eligibility; src/micd/corpus_ingestor.py validates manifest and lifecycle before versioning/chunking/Qdrant write. The 6 Dec canonical package exposes BIO, testimony, correction, question, variant, source-hash, module, QA, traceability and schema artifacts under SRC-00089 through SRC-00106.

## Current state
The 6 Dec canonical package is inventoried and its schemas/manifest/validation artefacts are catalogued. The 8 Dec WhatsApp message reports that 104 BIO + 46 testimony records were locally reconciled and retrievable in isolated staging, with security/regression checks reported passing. This status is engineering-reported; the local staging database was not available for independent inspection in this GitHub review.

## Evidence quality
SRC-00019 package; SRC-00089 BIO_CANONICO_104; SRC-00090 CORRECCIONES_15_PRECERT; SRC-00091 PREGUNTAS_14_ESTADOS_PROPUESTOS; SRC-00092 TESTIMONIOS_46_PRESERVADOS; SRC-00093 VARIANTES_MIAMI_6; SRC-00094 original hashes; SRC-00095 modules; SRC-00096 privacy proposal not approved; SRC-00097 blockers; SRC-00098 validation; SRC-00099 correction-link review; SRC-00100 BIO traceability; SRC-00101–SRC-00106 schemas/specs; WhatsApp export records 6 Dec instructions and 8 Dec staging report.


## 9 December permission update

On 9 Dec, Cristian authorised a first private local evaluation batch limited to his direct first-person testimony records. The 11 inherited unvalidated records, sensitive information concerning children/family/other people, unresolved corrections and Miami variants are explicitly excluded. All material remains `ADMIN_PRIVADO`; no external APIs or third-party transfer. The local staging database and raw records were not inspected in this documentation update. Exact local record mapping and exclusion enforcement remain prerequisites. Evidence: `COMMS-2026-12-09-01`.
