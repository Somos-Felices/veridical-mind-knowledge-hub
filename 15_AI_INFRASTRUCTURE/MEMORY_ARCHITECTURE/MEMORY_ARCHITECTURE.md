# Memory Architecture

## Layers
1. Historical memory: immutable dated instructions, decisions, source events, corrections and implementation changes.
2. Current memory: the latest owner-approved, evidence-supported state of each workstream.
3. Workstream memory: scoped records and evidence links for a specific product/engineering/legal/research area.
4. Search index: generated FTS5 snapshot to retrieve records and extracted text.
5. Agent interfaces: CLI and local MCP for retrieval/proposals; GitHub Markdown/JSON for remote repository-based access.

## Data flow
Source → checksum/inventory → sensitivity and permission classification → extraction with locators → source/claim classification → relationship and contradiction review → proposed record → human approval → versioned record/commit → FTS refresh → validation.

## Authority
The master_records.json and approved Markdown are the version-controlled source. SQLite is a rebuildable search snapshot, not the sole source of truth. The dashboard is a derived UI. MCP reads the local database/context and proposal workflow; it does not grant permission to access every local file.

## Update rules
Never overwrite historical source records. Create a new version/event and link supersession. Consequential approvals require a human owner. Track provenance and confidence separately from lifecycle status.
