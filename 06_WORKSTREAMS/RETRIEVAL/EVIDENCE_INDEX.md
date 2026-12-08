# Retrieval and Information Relevance — Evidence Index

## Source records
Core src/mrec/embeddings.py, retriever.py, ir.py; src/service/query_service.py; docs/ARCHITECTURE.md and BACKEND_READINESS.md; tests/unit/test_retriever_corpus_isolation.py; public-source fixture reports and 6 Dec blueprint.

## Implementation
Core retrieval paths include src/mrec/embeddings.py, retriever.py and ir.py plus QueryService. Local FastEmbed generates query vectors, Qdrant returns candidate UDVs under server-side corpus, approval, demo permission and lifecycle filters, and IR ranks candidates using metadata and similarity. The query service passes bounded evidence to the generation gate.

## Historical source context
The September independent proposal argued for hybrid retrieval with temporal/entity constraints, counterevidence and lineage. The early public Isidora fixture recorded eight source documents and 24 UDVs. The later Core implementation established Qdrant retrieval, identity-aware filters and IR ranking. The four-identity design makes server-side corpus isolation an invariant, not a UI feature.

## Unresolved coverage
No accepted retrieval-quality benchmark against the 150 canonical records. The Knowledge Hub's SQLite FTS5 is a separate text search index for project memory, not the Veridical Mind product's Qdrant retrieval engine. Qdrant point counts in earlier reports refer to local/dev/test contexts unless explicitly tied to approved corpus.
