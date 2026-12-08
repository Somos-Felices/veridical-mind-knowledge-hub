# Retrieval and Information Relevance — Current Status

**Snapshot date:** 8 December 2026.

Retrieval and corpus filtering are implemented in the inspected Core code and tests. Real-corpus retrieval quality, claim support and per-identity acceptance remain open because owner-approved sources and a locked evaluation set are not yet available.

## Implementation map
Core retrieval paths include src/mrec/embeddings.py, retriever.py and ir.py plus QueryService. Local FastEmbed generates query vectors, Qdrant returns candidate UDVs under server-side corpus, approval, demo permission and lifecycle filters, and IR ranks candidates using metadata and similarity. The query service passes bounded evidence to the generation gate.

## Verification boundary
Core src/mrec/embeddings.py, retriever.py, ir.py; src/service/query_service.py; docs/ARCHITECTURE.md and BACKEND_READINESS.md; tests/unit/test_retriever_corpus_isolation.py; public-source fixture reports and 6 Dec blueprint.
