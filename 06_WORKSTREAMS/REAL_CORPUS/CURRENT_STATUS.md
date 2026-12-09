# Real Corpus and Canonical Staging — Current Status

**Snapshot date:** 9 December 2026.

A 150-record canonical BIO/testimony staging result is reported locally by Yashas on 8 Dec, with security/regression tests reportedly passing. On 9 Dec, Cristian approved a narrow first batch for private local evaluation: his direct first-person testimony records only, excluding the 11 inherited unvalidated records, sensitive child/family/third-party material, unresolved corrections and Miami variants. All records remain ADMIN_PRIVADO; no external APIs. This GitHub review did not inspect the local staging database or independently run the staging acceptance suite. The exact local eligible-source manifest and exclusion evidence are not yet recorded, and no evaluation run is evidenced.

## Implementation map
Core provides source manifest validation, source registry, immutable versioning, UDV creation, metadata/locator preservation, Qdrant ingestion and corpus-filtered retrieval. The 6 Dec canonical package lists 104 BIOs and 46 testimonies plus correction, question, variant, validation and traceability files. The 8 Dec communication reports those 150 records reconciled and locally retrievable in isolated staging.

## Verification boundary
SRC-00019 canonical pre-certification package; SRC-00089 BIO_CANONICO_104; SRC-00090 CORRECCIONES_15_PRECERT; SRC-00091 PREGUNTAS_14_ESTADOS_PROPUESTOS; SRC-00092 TESTIMONIOS_46_PRESERVADOS; SRC-00093 VARIANTES_MIAMI_6; SRC-00094 source hashes; SRC-00097 blockers; SRC-00098 validation; SRC-00099 correction review; SRC-00100 traceability; SRC-00107 R1 original audit copy; WhatsApp messages dated 6 and 8 Dec.


## 9 Dec approval status

The owner permission gate is resolved for the stated narrow category and purpose. The next gate is local record selection and verification against the exclusions; ambiguous records must not enter the batch. This is not approval for all 150 records, corpus promotion, production use or external processing.


 
## Later 9 December V5 execution update

The V5 Windows operator run has now completed locally. The 150-point private PRECERT collection has 104 BIO + 46 testimony records; the identical repeat import remained at 150. The run reports package integrity, source ablation, synthetic revocation fixture, negative Investor retrieval, correction/variant preservation and Core/Investor count invariants passing; zero external API/provider calls. Evidence is operator-reported local runtime output, not independently executed by this Hub.

The 20-case/43-facet A/B/C diagnostic matched 17/20 (85%; macro-F1 0.8564), with zero expected-C false-safes and three mismatches. Q40 manager-identity now returns C/no-generation in this exact local path. Revocation remains synthetic-only; positive Investor E2E remains unrun. Overall P0 is not formally accepted. See `09_TRACKING/2026-12-09_PRECERT_V5_LOCAL_EXECUTION_AND_P0_CLOSURE.md`.
