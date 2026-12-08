# Core Engineering and Evidence-Governed Engine — Overview

## Purpose
The shared FastAPI/Python Core is the system authority for source-governance validation, server-side identity/corpus resolution, retrieval, evidence/answerability decision, generation permission, MRM trace and downstream media authorisation. The application must not bypass Core to answer or choose a corpus.

## Implementation map
The inspected request path is FastAPI -> IdentityResolver / request validation -> QueryService -> local embedding -> Qdrant retrieval -> IR ranking -> answerability/MCG -> GenerationGateway or deterministic RPA -> MRM trace -> response serialization. Relevant code: src/main.py; src/micd/corpus.py, source_registry.py, corpus_ingestor.py; src/mrec/embeddings.py, retriever.py, ir.py; src/mcg/classifier.py, answerability.py, gateway.py, evaluation.py; src/service/query_service.py; src/mrm/logger.py; src/avatar/contracts.py, orchestrator.py, jobs.py.

## Current state
The Core is implemented with source ingestion/governance, UDV records, Qdrant retrieval, IR, A/B/C answerability gate, RPA, MRM trace and provider-neutral avatar contracts. The 6 Dec project baseline reported 272 passing tests; this repository review did not rerun the local suite. Real approved-corpus E2E, live generation and production readiness remain separate unaccepted gates.

## Evidence quality
Core main head inspected at 1d66a757. Files inspected include docs/ARCHITECTURE.md, BACKEND_READINESS.md, MANUAL_INGESTION.md, DEPLOYMENT.md, PROVIDER_OPERATIONS.md, SECURITY.md, source_registry.py, retriever.py, ir.py, classifier.py, gateway.py, query_service.py, logger.py and avatar contract/orchestrator paths. Tests include source-registry, ingestion validation, retrieval isolation and Category C suppression. Historical 4 Dec acceptance report says Core 263 tests and Investor 30; 6 Dec context later reports 272/33. These are dated reports, not fresh results.
