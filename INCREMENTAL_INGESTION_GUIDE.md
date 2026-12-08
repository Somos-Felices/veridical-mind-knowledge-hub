# Incremental Ingestion Guide

`17_STRUCTURED_MEMORY/indexes/inbox_manifest.json` stores SHA-256 checksums of ingested `18_INBOX/` files. Running `memory_cli.py ingest` or `memory_cli.py watch` only indexes new or modified files without rebuilding `documents_fts`.
