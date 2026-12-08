import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

HUB = Path(__file__).resolve().parent.parent
DB_PATH = HUB / "17_STRUCTURED_MEMORY" / "indexes" / "veridical_memory.db"
RECORDS_PATH = HUB / "17_STRUCTURED_MEMORY" / "records" / "master_records.json"
CONTEXT_PATH = HUB / "CONTEXT.md"
PROPOSALS_DIR = HUB / "18_INBOX" / "PENDING_REVIEW"


def query_db(sql, params=()):
    if not DB_PATH.exists():
        raise FileNotFoundError("Local memory database is missing; initialise or rebuild it first.")
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(sql, params).fetchall()]


def handle_tool(name, args):
    if name == "search_project_memory":
        query = str(args.get("query", "")).strip()
        if not query:
            return {"records": [], "documents": [], "warning": "Provide a non-empty FTS query."}
        records = query_db(
            "SELECT id, record_type, title, workstream, status, confidence, description "
            "FROM records_fts WHERE records_fts MATCH ? LIMIT 10",
            (query,)
        )
        documents = query_db(
            "SELECT rel_path, category, snippet(documents_fts, 2, '[', ']', '...', 18) AS snippet "
            "FROM documents_fts WHERE documents_fts MATCH ? LIMIT 10",
            (query,)
        )
        return {"records": records, "documents": documents,
                "index_note": "SQLite FTS5 snapshot. Check its build date/commit; newer GitHub Markdown or JSON may not yet be indexed."}

    if name == "get_project_context":
        return {"context_md": CONTEXT_PATH.read_text(encoding="utf-8") if CONTEXT_PATH.exists() else ""}

    if name == "get_workstream_status":
        workstream = str(args.get("workstream", "")).strip()
        if not workstream:
            raise ValueError("workstream is required")
        return query_db("SELECT * FROM records WHERE workstream = ?", (workstream,))

    if name == "get_milestone_status":
        return query_db("SELECT * FROM records WHERE record_type = 'milestone'")

    if name == "get_founder_instructions":
        return query_db("SELECT * FROM records WHERE record_type = 'instruction'")

    if name == "get_decisions":
        return query_db("SELECT * FROM records WHERE record_type = 'decision'")

    if name == "get_project_timeline":
        return query_db("SELECT * FROM records WHERE record_type = 'timeline_event' ORDER BY created_at ASC")

    if name == "get_source_reference":
        record_id = str(args.get("record_id", "")).strip()
        if not record_id:
            raise ValueError("record_id is required")
        return query_db("SELECT id, title, source_ids, confidence FROM records WHERE id = ?", (record_id,))

    if name == "get_related_records":
        record_id = str(args.get("record_id", "")).strip()
        if not record_id:
            raise ValueError("record_id is required")
        rows = query_db("SELECT related_records FROM records WHERE id = ?", (record_id,))
        if not rows:
            return []
        related_ids = json.loads(rows[0]["related_records"] or "[]")
        if not related_ids:
            return []
        placeholders = ",".join("?" for _ in related_ids)
        return query_db(f"SELECT * FROM records WHERE id IN ({placeholders})", tuple(related_ids))

    if name == "propose_memory_update":
        target_id = str(args.get("target_id", "")).strip()
        new_status = str(args.get("status", "")).strip()
        if not target_id or not new_status:
            raise ValueError("target_id and status are required")
        PROPOSALS_DIR.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        proposal = {
            "proposal_id": f"PROP-{timestamp}",
            "target_id": target_id,
            "new_status": new_status,
            "note": str(args.get("note", "")),
            "approved": False
        }
        proposal_path = PROPOSALS_DIR / f"{proposal['proposal_id']}.json"
        proposal_path.write_text(json.dumps(proposal, indent=2), encoding="utf-8")
        return {
            "proposal": proposal,
            "proposal_path": proposal_path.relative_to(HUB).as_posix(),
            "state": "pending_human_review",
            "authoritative_memory_changed": False
        }

    if name == "apply_approved_memory_update":
        return {
            "status": "manual_owner_workflow_required",
            "authoritative_memory_changed": False,
            "message": "This MCP server does not apply proposals to master_records.json or commit Git changes. A human must review the proposal, approve the source/evidence, update the versioned record, rebuild FTS5 and commit the change."
        }

    raise ValueError(f"Unknown tool: {name}")


def schema(properties=None, required=None):
    result = {"type": "object", "properties": properties or {}, "additionalProperties": False}
    if required:
        result["required"] = required
    return result


TOOLS = [
    {"name": "search_project_memory", "description": "Search structured records and full-text document snippets in the local SQLite FTS5 snapshot. Returns both record and document matches; newer GitHub changes may not yet be indexed.", "inputSchema": schema({"query": {"type": "string", "description": "FTS5 query string."}}, ["query"])},
    {"name": "get_project_context", "description": "Read the local repository CONTEXT.md snapshot.", "inputSchema": schema()},
    {"name": "get_workstream_status", "description": "Retrieve structured records for one workstream identifier.", "inputSchema": schema({"workstream": {"type": "string", "description": "Workstream key, e.g. voice_and_avatar."}}, ["workstream"])},
    {"name": "get_milestone_status", "description": "List structured milestone records from the local database snapshot.", "inputSchema": schema()},
    {"name": "get_founder_instructions", "description": "List structured founder-instruction records from the local database snapshot.", "inputSchema": schema()},
    {"name": "get_decisions", "description": "List structured decision records from the local database snapshot.", "inputSchema": schema()},
    {"name": "get_project_timeline", "description": "List structured timeline events in chronological order from the local database snapshot.", "inputSchema": schema()},
    {"name": "get_source_reference", "description": "Retrieve source IDs and confidence attached to a structured record. This does not fetch the raw source file.", "inputSchema": schema({"record_id": {"type": "string", "description": "Stable structured record ID."}}, ["record_id"])},
    {"name": "get_related_records", "description": "Retrieve structured records linked by related_records from a given record.", "inputSchema": schema({"record_id": {"type": "string", "description": "Stable structured record ID."}}, ["record_id"])},
    {"name": "propose_memory_update", "description": "Write a pending proposal to the local review inbox. Does not change authoritative records.", "inputSchema": schema({"target_id": {"type": "string"}, "status": {"type": "string"}, "note": {"type": "string"}}, ["target_id", "status"])},
    {"name": "apply_approved_memory_update", "description": "Non-mutating guard response. The current server does not apply or commit memory updates; human review and manual versioned update are required.", "inputSchema": schema()}
]


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            request = json.loads(line)
            request_id = request.get("id")
            method = request.get("method")
            if method == "initialize":
                response = {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "result": {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {"tools": {}},
                        "serverInfo": {"name": "veridical-mind-memory", "version": "1.1.0"}
                    }
                }
            elif method == "tools/list":
                response = {"jsonrpc": "2.0", "id": request_id, "result": {"tools": TOOLS}}
            elif method == "tools/call":
                params = request.get("params", {})
                result = handle_tool(params.get("name"), params.get("arguments", {}))
                response = {"jsonrpc": "2.0", "id": request_id, "result": {"content": [{"type": "text", "text": json.dumps(result, indent=2)}]}}
            else:
                response = {"jsonrpc": "2.0", "id": request_id, "result": {}}
        except Exception as exc:
            response = {
                "jsonrpc": "2.0",
                "id": request.get("id") if isinstance(request, dict) else None,
                "error": {"code": -32000, "message": f"{type(exc).__name__}: {exc}"}
            }
        sys.stdout.write(json.dumps(response) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
