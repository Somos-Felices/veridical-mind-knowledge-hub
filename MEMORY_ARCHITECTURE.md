# Memory Architecture

Three interconnected layers:
1. **Historical Memory:** Immutable timeline events, instructions, and superseded decisions in `17_STRUCTURED_MEMORY/records/master_records.json`.
2. **Current Memory:** Latest confirmed project & workstream state (`CONTEXT.md`, `CURRENT_STATUS.md`, `records` table).
3. **Workstream Memory:** Topic-filtered records and generated dashboard pages (`14_DASHBOARD/topics/*.html`).
