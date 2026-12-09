# Real Corpus and Canonical Staging — Overview

## Purpose
Move from dry-run and source-ready implementation to controlled, owner-approved, source-traceable real-corpus evaluation. The workstream must distinguish raw audit copies, canonical structured derivatives, private staging and production-approved corpora.

## Implementation
Core provides source manifest validation, source registry, immutable versioning, UDV creation, metadata/locator preservation, Qdrant ingestion and corpus-filtered retrieval. The 6 Dec canonical package lists 104 BIOs and 46 testimonies plus correction, question, variant, validation and traceability files. The 8 Dec communication reports those 150 records reconciled and locally retrievable in isolated staging.

## Current status
A 150-record canonical BIO/testimony staging result is reported locally by Yashas on 8 Dec, with security/regression tests reportedly passing. On 9 Dec, Cristian authorised a first evaluation batch limited to his direct first-person testimony records for private local evaluation. This GitHub review did not inspect the local staging database or independently run the staging acceptance suite. The approved category still needs exact local source-ID mapping and exclusion enforcement before any run.

## Evidence quality
SRC-00019 canonical pre-certification package; SRC-00089 BIO_CANONICO_104; SRC-00090 CORRECCIONES_15_PRECERT; SRC-00091 PREGUNTAS_14_ESTADOS_PROPUESTOS; SRC-00092 TESTIMONIOS_46_PRESERVADOS; SRC-00093 VARIANTES_MIAMI_6; SRC-00094 source hashes; SRC-00097 blockers; SRC-00098 validation; SRC-00099 correction review; SRC-00100 traceability; SRC-00107 R1 original audit copy; WhatsApp messages dated 6 and 8 Dec.


## 9 December owner decision

The permitted first evaluation batch is limited to Cristian's direct first-person testimony records. Exclude the 11 inherited unvalidated records, sensitive material concerning children/family/other people, unresolved corrections and Miami variants. Keep all material `ADMIN_PRIVADO` and local-only; no external APIs. The owner decision is documented in `COMMS-2026-12-09-01`. No evaluation run or real-corpus acceptance is evidenced by this Hub update.
