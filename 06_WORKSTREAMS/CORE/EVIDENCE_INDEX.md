# Core Engineering and Evidence-Governed Engine — Evidence Index

## Implementation and architecture
The inspected request path is FastAPI -> IdentityResolver / request validation -> QueryService -> local embedding -> Qdrant retrieval -> IR ranking -> answerability/MCG -> GenerationGateway or deterministic RPA -> MRM trace -> response serialization. Relevant code: src/main.py; src/micd/corpus.py, source_registry.py, corpus_ingestor.py; src/mrec/embeddings.py, retriever.py, ir.py; src/mcg/classifier.py, answerability.py, gateway.py, evaluation.py; src/service/query_service.py; src/mrm/logger.py; src/avatar/contracts.py, orchestrator.py, jobs.py.

## Historical development
The Sep 19-26 discussions framed evidence sufficiency before generation. Yashas delivered an independent proposal before receiving the founder's confidential specification. The protected founder memo then supplied the specific patented mechanism for implementation. Gate 1 Core/Investor integration was recorded on 29 Oct for synthetic POC. The 6 Dec blueprint and assessment consolidated the current architecture. Core commit 1d66a757 on 4 Dec completed provider/avatar/job lifecycle contract work.

## Evidence and test scope
Core main head inspected at 1d66a757. Files inspected include docs/ARCHITECTURE.md, BACKEND_READINESS.md, MANUAL_INGESTION.md, DEPLOYMENT.md, PROVIDER_OPERATIONS.md, SECURITY.md, source_registry.py, retriever.py, ir.py, classifier.py, gateway.py, query_service.py, logger.py and avatar contract/orchestrator paths. Tests include source-registry, ingestion validation, retrieval isolation and Category C suppression. Historical 4 Dec acceptance report says Core 263 tests and Investor 30; 6 Dec context later reports 272/33. These are dated reports, not fresh results.

## Coverage gaps
No local runtime, Qdrant instance, environment secrets or test output was executed in this GitHub reconstruction. Test counts may differ across revisions. Synthetic/public fixtures do not establish correctness on approved personal corpora. Patent-protected parameters are intentionally omitted.


## 12 December 2026 — provider boundary and synthetic-only Investor enforcement

Core main verified: `e6d1955c1628e3d42d42b8637e3f9a0a4b718929` (runtime/provider-policy code revision: `96bc35a702f85b9b4eeefc2154f017a0a93c655e`).

- PR #35 (`4fcee7e3cfea174d4e8eab33e31c4db12d497585)): OpenAI API default, Ollama explicit opt-in, fail-closed source-level external-processing policy. PR CI 460 passed; Secret Scan passed.
- PR #36 (`96bc35a702f85b9b4eeefc2154f017a0a93c655e)): bridge to the separately approved owner-evaluation provider scope using a request-local, non-persisted authorization marker. PR and merge-commit CI 461 passed; Secret Scan passed.
- Investor PR #33: synthetic-only retrieval guard on Investor routes.
- Investor PR #34: adversarial negative tests exclude approved-looking points missing either synthetic marker.
- Current-main local Windows synthetic OpenAI E2E has not yet been rerun after PR #35/#36. The Core repository contains the execution handoff: `docs/P0_CLOSEOUT_EXECUTION_HANDOFF_2026-12-12.md`.
- Source permissions and Investor audiences remain independent from provider choice. No OpenAI real-corpus call is permitted unless the exact scope manifest and point metadata already demonstrate the separately approved provider authorization.

## 22 December 2026 — latest P0 engineering evidence

- Core PR #77 merged: partial-evidence wording, bilingual response routing, audit archive and privacy retention/deletion policy.
- Core PR #78 merged: strict 38-record manifest validation, 60-case benchmark catalogue, holdout lock and local evaluator.
- Core PR #79 merged: exact source-line/source-version/document/Qdrant point/locator identity binding.
- Core PR #80 merged: local loopback owner-only query route, bearer/scope checks, local Ollama enforcement and hosted-provider/external-telemetry rejection.
- Core PR #81 merged: aggregate P0 report, per-class and language metrics, traceability and safety-violation audit.
- Current Core main SHA: `b6103d3b1cfd24c288b0f6b98ced91e50d4f4d82`. PR #81 validated head: 638 CI tests and Secret Scan passed.

These records prove merged implementation and CI coverage only. They do not prove private source registration, real Qdrant point-map validation, real-corpus evaluation, human review, backup/restore or P0 acceptance.
