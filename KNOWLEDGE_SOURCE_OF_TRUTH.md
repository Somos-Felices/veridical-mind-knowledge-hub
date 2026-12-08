# Knowledge Source of Truth

1. **Structured State:** `17_STRUCTURED_MEMORY/records/master_records.json` is the authoritative source of current workstream statuses, decisions, milestones, and blockers.
2. **Full-Text Search:** `17_STRUCTURED_MEMORY/indexes/veridical_memory.db` (`records_fts` and `documents_fts`).
3. **Evidence Rule:** `implemented`, `tested` (synthetic), `integrated`, `live_verified`, and `accepted` are strictly distinct. Never treat older reports as overriding newer verified repository/runtime evidence.
