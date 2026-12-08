# Core Codebase Analysis

## Request path
FastAPI request → server-side identity/source resolution → QueryService → query embedding → Qdrant retrieval → IR ranking → answerability/MCG decision → GenerationGateway → LLM or deterministic RPA → MRM trace → serialised response.

## Source governance
- src/micd/corpus.py defines source, claim, locator and manifest schemas/statuses.
- src/micd/source_registry.py centralises fail-closed eligibility and P01–P10 exclusion.
- src/micd/corpus_ingestor.py validates manifests/lifecycle and creates immutable versions/UDVs before vector writes.
- src/micd/chunker.py and ingestor.py support text processing and UDV creation.

Approval, rights, corpus identity and locators must be checked before content is opened, chunked, embedded or stored. Source/claim revocation and supersession use lifecycle records and retrieval filtering.

## Retrieval
- src/mrec/embeddings.py: configured embedding provider.
- src/mrec/retriever.py: Qdrant candidate retrieval with corpus/approval/permission and lifecycle filters.
- src/mrec/ir.py: implementation relevance ranking.
- src/service/query_service.py: bounded documentary evidence prompt and caller restrictions.

Retrieval similarity identifies candidate material; it does not prove that a passage entails a claim.

## Answer control
- src/mcg/classifier.py: A/B/C decision and LLM permission.
- src/mcg/answerability.py: deterministic query/evidence coverage.
- src/mcg/gateway.py: category-controlled generation/RPA.
- src/mcg/evaluation.py: typed evaluation cases, citation validation, aggregate reports and blocked dependencies.
- src/llm/openai_client.py: generation adapter; live success depends on approved credentials and network/runtime.

## Identity, avatar and monitoring
- src/avatar/orchestrator.py authorises media only after Core decision.
- src/avatar/contracts.py, session.py, jobs.py, sync.py and readiness.py define lifecycle/identity/media contracts.
- ElevenLabs/LiveAvatar adapters exist but remain disabled pending approvals/configuration.
- src/mrm/logger.py captures traces and redacts persistent records.

## Testing boundary
The source tree includes unit/integration/acceptance tests for source governance, ingestion, isolation, MCG, Category C suppression, MRM and provider contracts. FMT evaluation cases blocked by missing owner-approved source/version/locator mapping must remain blocked. Synthetic cases are not real-corpus acceptance.
