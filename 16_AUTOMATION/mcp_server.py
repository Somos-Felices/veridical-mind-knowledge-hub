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
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    conn.close()
    return rows

def handle_tool(name, args):
    if name == "search_project_memory":
        q = args.get("query", "")
        return query_db(
            "SELECT id, record_type, title, workstream, status, confidence, description FROM records_fts WHERE records_fts MATCH ? LIMIT 20",
            (q,)
        )
    if name == "get_project_context":
        return {"context_md": CONTEXT_PATH.read_text(encoding="utf-8") if CONTEXT_PATH.exists() else ""}
    if name == "get_workstream_status":
        ws = args.get("workstream", "")
        return query_db("SELECT * FROM records WHERE workstream = ?", (ws,))
    if name == "get_milestone_status":
        return query_db("SELECT * FROM records WHERE record_type = 'milestone'")
    if name == "get_founder_instructions":
        return query_db("SELECT * FROM records WHERE record_type = 'instruction'")
    if name == "get_decisions":
        return query_db("SELECT * FROM records WHERE record_type = 'decision'")
    if name == "get_project_timeline":
        return query_db("SELECT * FROM records WHERE record_type = 'timeline_event' ORDER BY created_at ASC")
    if name == "get_source_reference":
        rid = args.get("record_id", "")
        return query_db("SELECT id, title, source_ids, confidence FROM records WHERE id = ?", (rid,))
    if name == "get_related_records":
        rid = args.get("record_id", "")
        rows = query_db("SELECT related_records FROM records WHERE id = ?", (rid,))
        if not rows:
            return []
        rel_ids = json.loads(rows[0]["related_records"])
        if not rel_ids:
            return []
        placeholders = ",".join("?" for _ in rel_ids)
        return query_db(f"SELECT * FROM records WHERE id IN ({placeholders})", tuple(rel_ids))
    if name == "propose_memory_update":
        PROPOSALS_DIR.mkdir(parents=True, exist_ok=True)
        ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        prop = {
            "proposal_id": f"PROP-{ts}",
            "target_id": args.get("target_id"),
            "new_status": args.get("status"),
            "note": args.get("note", ""),
            "approved": False
        }
        p = PROPOSALS_DIR / f"{prop['proposal_id']}.json"
        p.write_text(json.dumps(prop, indent=2), encoding="utf-8")
        return {"proposal_file": str(p), "proposal": prop}
    if name == "apply_approved_memory_update":
        return {"status": "requires_human_approval_flag", "message": "Use CLI or set approved=true in proposal."}
    raise ValueError(f"Unknown tool: {name}")

TOOLS = [
    {"name": n, "description": f"Veridical Mind MCP tool: {n}", "inputSchema": {"type": "object", "properties": {}}}
    for n in [
        "search_project_memory", "get_project_context", "get_workstream_status",
        "get_milestone_status", "get_founder_instructions", "get_decisions",
        "get_project_timeline", "get_source_reference", "get_related_records",
        "propose_memory_update", "apply_approved_memory_update"
    ]
]

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        req = json.loads(line)
        rid = req.get("id")
        method = req.get("method")
        if method == "initialize":
            resp = {"jsonrpc": "2.0", "id": rid, "result": {"protocolVersion": "2024-11-05", "capabilities": {"tools": {}}, "serverInfo": {"name": "veridical-mind-memory", "version": "1.0.0"}}}
        elif method == "tools/list":
            resp = {"jsonrpc": "2.0", "id": rid, "result": {"tools": TOOLS}}
        elif method == "tools/call":
            p = req.get("params", {})
            res = handle_tool(p.get("name"), p.get("arguments", {}))
            resp = {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": json.dumps(res, indent=2)}]}}
        else:
            resp = {"jsonrpc": "2.0", "id": rid, "result": {}}
        sys.stdout.write(json.dumps(resp) + "\n")
        sys.stdout.flush()

if __name__ == "__main__":
    main()
