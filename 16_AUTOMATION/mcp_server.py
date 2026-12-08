import json
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

HUB = Path(__file__).resolve().parent.parent
DB_PATH = HUB / "17_STRUCTURED_MEMORY" / "indexes" / "veridical_memory.db"
RECORDS_PATH = HUB / "17_STRUCTURED_MEMORY" / "records" / "master_records.json"
CONTEXT_PATH = HUB / "CONTEXT.md"
UPDATES_PATH = HUB / "13_CHANGE_HISTORY" / "LATEST_UPDATES.md"
PROPOSALS_DIR = HUB / "18_INBOX" / "PENDING_REVIEW"


def load_records():
    if not RECORDS_PATH.exists():
        return []
    return json.loads(RECORDS_PATH.read_text(encoding="utf-8"))


def query_db(sql, params=()):
    if not DB_PATH.exists():
        raise FileNotFoundError("Local memory database is missing; initialise or rebuild it first.")
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        return [dict(row) for row in conn.execute(sql, params).fetchall()]


def records_of_type(record_type=None, workstream=None):
    rows = load_records()
    if record_type:
        rows = [r for r in rows if r.get("record_type") == record_type]
    if workstream:
        rows = [r for r in rows if r.get("workstream") == workstream]
    return rows


def handle_tool(name, args):
    if name == "search_project_memory":
        query = str(args.get("query", "")).strip()
        if not query:
            return {"records": [], "documents": [], "warning": "Provide a non-empty FTS query."}
        # Always search the current JSON records as well as the generated FTS snapshot.
        # This keeps new structured records discoverable even before SQLite is rebuilt.
        lowered = query.replace('"', "").lower()
        terms = [x for x in lowered.split() if x and x not in {"and", "or", "not"}]
        current_records = []
        for record in load_records():
            haystack = " ".join(str(record.get(k, "")) for k in ("id", "record_type", "title", "description", "status", "workstream")).lower()
            if all(term in haystack for term in terms):
                current_records.append(record)
        indexed_records, documents = [], []
        index_warning = None
        try:
            indexed_records = query_db(
                "SELECT id, record_type, title, workstream, status, confidence, description "
                "FROM records_fts WHERE records_fts MATCH ? LIMIT 10",
                (query,)
            )
            documents = query_db(
                "SELECT rel_path, category, snippet(documents_fts, 2, '[', ']', '...', 18) AS snippet "
                "FROM documents_fts WHERE documents_fts MATCH ? LIMIT 10",
                (query,)
            )
        except (sqlite3.Error, FileNotFoundError) as exc:
            index_warning = f"FTS snapshot unavailable or stale: {type(exc).__name__}: {exc}"
        # Prefer current JSON records; merge indexed rows by stable ID.
        merged = {r.get("id"): r for r in current_records if r.get("id")}
        for row in indexed_records:
            merged.setdefault(row.get("id"), row)
        db_freshness = "unknown"
        if DB_PATH.exists():
            try:
                indexed_count = query_db("SELECT COUNT(*) AS n FROM records_fts")[0]["n"]
                current_count = len(load_records())
                db_freshness = "current_record_count_matches" if indexed_count == current_count else f"stale_record_count: FTS={indexed_count}, JSON={current_count}"
            except sqlite3.Error:
                db_freshness = "unreadable"
        return {
            "records": list(merged.values())[:15],
            "documents": documents,
            "current_json_records_searched": True,
            "fts_warning": index_warning,
            "index_freshness": db_freshness
        }

    if name == "get_project_context":
        return {"context_md": CONTEXT_PATH.read_text(encoding="utf-8") if CONTEXT_PATH.exists() else ""}

    if name == "get_latest_updates":
        return {"latest_updates_md": UPDATES_PATH.read_text(encoding="utf-8") if UPDATES_PATH.exists() else ""}

    if name == "get_workstream_status":
        workstream = str(args.get("workstream", "")).strip()
        if not workstream:
            raise ValueError("workstream is required")
        return records_of_type(workstream=workstream)

    if name == "get_milestone_status":
        return records_of_type(record_type="milestone")

    if name == "get_founder_instructions":
        return records_of_type(record_type="instruction")

    if name == "get_decisions":
        return records_of_type(record_type="decision")

    if name == "get_project_timeline":
        return sorted(records_of_type(record_type="timeline_event"), key=lambda x: x.get("created_at", ""))

    if name == "get_source_reference":
        record_id = str(args.get("record_id", "")).strip()
        if not record_id:
            raise ValueError("record_id is required")
        rows = [r for r in load_records() if r.get("id") == record_id]
        if not rows:
            return []
        return [{"id": rows[0].get("id"), "title": rows[0].get("title"),
                 "source_ids": rows[0].get("source_ids", []),
                 "confidence": rows[0].get("confidence")}]

    if name == "get_related_records":
        record_id = str(args.get("record_id", "")).strip()
        if not record_id:
            raise ValueError("record_id is required")
        rows = load_records()
        target = next((r for r in rows if r.get("id") == record_id), None)
        if not target:
            return []
        related = set(target.get("related_records", []))
        return [r for r in rows if r.get("id") in related]

    if name == "get_system_health":
        count = len(load_records())
        result = {"records_json_count": count, "database_exists": DB_PATH.exists()}
        if DB_PATH.exists():
            result["database_bytes"] = DB_PATH.stat().st_size
            result["database_modified_utc"] = datetime.fromtimestamp(DB_PATH.stat().st_mtime, timezone.utc).isoformat()
            try:
                result["records_fts_count"] = query_db("SELECT COUNT(*) AS n FROM records_fts")[0]["n"]
                result["documents_fts_count"] = query_db("SELECT COUNT(*) AS n FROM documents_fts")[0]["n"]
                result["record_index_matches_json"] = result["records_fts_count"] == count
            except sqlite3.Error as exc:
                result["database_error"] = f"{type(exc).__name__}: {exc}"
        result["latest_updates_available"] = UPDATES_PATH.exists()
        result["mode"] = "local_read_only_with_proposal_inbox"
        return result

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
            "message": "This server does not apply proposals or commit Git changes. A human must inspect source evidence, approve the update, create a versioned record change, rebuild FTS5 and commit it."
        }

    raise ValueError(f"Unknown tool: {name}")


def schema(properties=None, required=None):
    result = {"type": "object", "properties": properties or {}, "additionalProperties": False}
    if required:
        result["required"] = required
    return result


TOOLS = [
    {"name": "search_project_memory", "description": "Search current master_records.json plus local SQLite FTS5 document/record snapshot. Reports database freshness.", "inputSchema": schema({"query": {"type": "string", "description": "FTS5 query string or keywords."}}, ["query"])},
    {"name": "get_project_context", "description": "Read local CONTEXT.md.", "inputSchema": schema()},
    {"name": "get_latest_updates", "description": "Read local 13_CHANGE_HISTORY/LATEST_UPDATES.md.", "inputSchema": schema()},
    {"name": "get_workstream_status", "description": "Return current JSON records for one workstream key, including records newer than the SQLite snapshot.", "inputSchema": schema({"workstream": {"type": "string", "description": "Workstream key, e.g. core, real_corpus, voice_and_avatar."}}, ["workstream"])},
    {"name": "get_milestone_status", "description": "List current structured milestone records from master_records.json.", "inputSchema": schema()},
    {"name": "get_founder_instructions", "description": "List current structured founder instruction records from master_records.json.", "inputSchema": schema()},
    {"name": "get_decisions", "description": "List structured decision records from master_records.json.", "inputSchema": schema()},
    {"name": "get_project_timeline", "description": "List timeline events in chronological order from master_records.json.", "inputSchema": schema()},
    {"name": "get_source_reference", "description": "Return source IDs and confidence for a structured record; does not fetch raw source content.", "inputSchema": schema({"record_id": {"type": "string"}}, ["record_id"])},
    {"name": "get_related_records", "description": "Return records linked by related_records from a given record ID.", "inputSchema": schema({"record_id": {"type": "string"}}, ["record_id"])},
    {"name": "get_system_health", "description": "Report JSON record count, local SQLite file state, indexed record/document counts and freshness.", "inputSchema": schema()},
    {"name": "propose_memory_update", "description": "Write a non-authoritative proposal JSON to 18_INBOX/PENDING_REVIEW; does not change master_records.json.", "inputSchema": schema({"target_id": {"type": "string"}, "status": {"type": "string"}, "note": {"type": "string"}}, ["target_id", "status"])},
    {"name": "apply_approved_memory_update", "description": "Safe guard response: current implementation does not apply updates or create commits; owner must use the manual versioned workflow.", "inputSchema": schema()}
]


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        request = None
        try:
            request = json.loads(line)
            request_id = request.get("id")
            method = request.get("method")
            if method in ("notifications/initialized", "notifications/cancelled"):
                continue
            if method == "initialize":
                response = {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "result": {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {"tools": {}},
                        "serverInfo": {"name": "veridical-mind-memory", "version": "1.2.0"}
                    }
                }
            elif method == "ping":
                response = {"jsonrpc": "2.0", "id": request_id, "result": {}}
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
