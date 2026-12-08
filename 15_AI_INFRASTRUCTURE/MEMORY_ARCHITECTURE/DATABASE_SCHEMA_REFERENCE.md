# Database Schema Reference

The structured record schema is at 17_STRUCTURED_MEMORY/schemas/record.schema.json. Required fields are id, record_type, title, description, created_at, updated_at, status, confidence, workstream, source_ids, related_records, supersedes and superseded_by. Supported types include workstream, instruction, decision, milestone, blocker, timeline_event, evidence and repository. Supported confidence values distinguish founder_confirmed, source_documented, engineering_reported, implemented, automated_tested, integrated, live_verified, formally_accepted, proposed, unverified and superseded.

The SQLite index contains structured records and full-text documents. Consult the actual database build and CLI implementation for concrete table columns. Do not treat the schema file as a guarantee that the generated DB has been refreshed.
