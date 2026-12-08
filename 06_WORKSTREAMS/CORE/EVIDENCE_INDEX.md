# Core Engineering and Evidence-Governed Engine — Evidence Index

## Implementation and architecture
The inspected request path is FastAPI -> IdentityResolver / request validation -> QueryService -> local embedding -> Qdrant retrieval -> IR ranking -> answerability/MCG -> GenerationGateway or deterministic RPA -> MRM trace -> response serialization. Relevant code: src/main.py; src/micd/corpus.py, source_registry.py, corpus_ingestor.py; src/mrec/embeddings.py, retriever.py, ir.py; src/mcg/classifier.py, answerability.py, gateway.py, evaluation.py; src/service/query_service.py; src/mrm/logger.py; src/avatar/contracts.py, orchestrator.py, jobs.py.

## Historical development
The Sep 19-26 discussions framed evidence sufficiency before generation. Yashas delivered an independent proposal before receiving the founder's confidential specification. The protected founder memo then supplied the specific patented mechanism for implementation. Gate 1 Core/Investor integration was recorded on 29 Oct for synthetic POC. The 6 Dec blueprint and assessment consolidated the current architecture. Core commit 1d66a757 on 4 Dec completed provider/avatar/job lifecycle contract work.

## Evidence and test scope
Core main head inspected at 1d66a757. Files inspected include docs/ARCHITECTURE.md, BACKEND_READINESS.md, MANUAL_INGESTION.md, DEPLOYMENT.md, PROVIDER_OPERATIONS.md, SECURITY.md, source_registry.py, retriever.py, ir.py, classifier.py, gateway.py, query_service.py, logger.py and avatar contract/orchestrator paths. Tests include source-registry, ingestion validation, retrieval isolation and Category C suppression. Historical 4 Dec acceptance report says Core 263 tests and Investor 30; 6 Dec context later reports 272/33. These are dated reports, not fresh results.

## Coverage gaps
No local runtime, Qdrant instance, environment secrets or test output was executed in this GitHub reconstruction. Test counts may differ across revisions. Synthetic/public fixtures do not establish correctness on approved personal corpora. Patent-protected parameters are intentionally omitted.
