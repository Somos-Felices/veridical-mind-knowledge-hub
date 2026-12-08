# Database Schema Reference

SQLite database: `17_STRUCTURED_MEMORY/indexes/veridical_memory.db`
- `records`: Structured memory records (`id PRIMARY KEY`, `record_type`, `title`, `description`, `created_at`, `updated_at`, `status`, `confidence`, `workstream`, `source_ids`, `related_records`, `supersedes`, `superseded_by`).
- `records_fts`: FTS5 virtual table over `records`.
- `documents_fts`: FTS5 virtual table (`rel_path`, `category`, `content`) containing 5,645+ full-text documents.
