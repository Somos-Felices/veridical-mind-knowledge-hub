# Core Engineering and Evidence-Governed Engine — Current Status

**Snapshot:** 8 December 2026.

The Core is implemented with source ingestion/governance, UDV records, Qdrant retrieval, IR, A/B/C answerability gate, RPA, MRM trace and provider-neutral avatar contracts. The 6 Dec project baseline reported 272 passing tests; this repository review did not rerun the local suite. Real approved-corpus E2E, live generation and production readiness remain separate unaccepted gates.

## Verification boundary
Core main head inspected at 1d66a757. Files inspected include docs/ARCHITECTURE.md, BACKEND_READINESS.md, MANUAL_INGESTION.md, DEPLOYMENT.md, PROVIDER_OPERATIONS.md, SECURITY.md, source_registry.py, retriever.py, ir.py, classifier.py, gateway.py, query_service.py, logger.py and avatar contract/orchestrator paths. Tests include source-registry, ingestion validation, retrieval isolation and Category C suppression. Historical 4 Dec acceptance report says Core 263 tests and Investor 30; 6 Dec context later reports 272/33. These are dated reports, not fresh results.

## Dependencies
Owner-approved real-source manifest and corpus; dedicated investor collection; current Qdrant/runtime readiness; real supported/qualified/abstain queries with claim/locator validation; live provider generation; privacy and deployment operations; proof that Category C suppresses LLM, TTS and renderer at the actual provider boundary.
