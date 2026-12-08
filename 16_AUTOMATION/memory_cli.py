import argparse
import hashlib
import html
import json
import sqlite3
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HUB = Path(__file__).resolve().parent.parent
RECORDS_PATH = HUB / "17_STRUCTURED_MEMORY" / "records" / "master_records.json"
DB_PATH = HUB / "17_STRUCTURED_MEMORY" / "indexes" / "veridical_memory.db"
INBOX_DIR = HUB / "18_INBOX"
MANIFEST_PATH = HUB / "17_STRUCTURED_MEMORY" / "indexes" / "inbox_manifest.json"
PROPOSALS_DIR = HUB / "18_INBOX" / "PENDING_REVIEW"
DASHBOARD_DIR = HUB / "14_DASHBOARD"
TOPICS_DIR = DASHBOARD_DIR / "topics"

def load_records():
    return json.loads(RECORDS_PATH.read_text(encoding="utf-8"))

def init_records_fts(conn):
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS records (
            id TEXT PRIMARY KEY, record_type TEXT, title TEXT, description TEXT,
            created_at TEXT, updated_at TEXT, status TEXT, confidence TEXT,
            workstream TEXT, source_ids TEXT, related_records TEXT,
            supersedes TEXT, superseded_by TEXT
        )
    """)
    cur.execute("DROP TABLE IF EXISTS records_fts")
    cur.execute("CREATE VIRTUAL TABLE records_fts USING fts5(id, record_type, title, description, workstream, status, confidence)")
    records = load_records()
    for r in records:
        cur.execute("INSERT OR REPLACE INTO records VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", (
            r["id"], r["record_type"], r["title"], r["description"],
            r["created_at"], r["updated_at"], r["status"], r["confidence"],
            r["workstream"], json.dumps(r["source_ids"]), json.dumps(r["related_records"]),
            json.dumps(r["supersedes"]), json.dumps(r["superseded_by"])
        ))
        cur.execute("INSERT INTO records_fts VALUES (?, ?, ?, ?, ?, ?, ?)", (
            r["id"], r["record_type"], r["title"], r["description"],
            r["workstream"], r["status"], r["confidence"]
        ))
    return len(records)

def incremental_inbox_ingest(conn):
    INBOX_DIR.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8")) if MANIFEST_PATH.exists() else {}
    cur = conn.cursor()
    cur.execute("CREATE VIRTUAL TABLE IF NOT EXISTS documents_fts USING fts5(rel_path, category, content)")
    added = 0
    for p in INBOX_DIR.rglob("*"):
        if not p.is_file() or "PENDING_REVIEW" in p.parts:
            continue
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        rel = str(p.relative_to(HUB))
        if manifest.get(rel) == digest:
            continue
        txt = p.read_text(encoding="utf-8", errors="replace")
        cur.execute("DELETE FROM documents_fts WHERE rel_path = ?", (rel,))
        cur.execute("INSERT INTO documents_fts VALUES (?, ?, ?)", (rel, "inbox:incremental", txt))
        manifest[rel] = digest
        added += 1
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    return added

def cmd_scan(_args):
    INBOX_DIR.mkdir(parents=True, exist_ok=True)
    files = [str(p.relative_to(INBOX_DIR)) for p in INBOX_DIR.rglob("*") if p.is_file()]
    print(json.dumps({"inbox_files": files, "count": len(files)}, indent=2))

def cmd_ingest(_args):
    conn = sqlite3.connect(DB_PATH)
    rec_cnt = init_records_fts(conn)
    inbox_cnt = incremental_inbox_ingest(conn)
    conn.commit()
    conn.close()
    print(f"Synced {rec_cnt} structured records; incrementally ingested {inbox_cnt} new/modified inbox files.")

def cmd_watch(args):
    print(f"Watching {INBOX_DIR} (iterations={args.iterations}, interval={args.interval}s)...")
    for _ in range(args.iterations):
        conn = sqlite3.connect(DB_PATH)
        added = incremental_inbox_ingest(conn)
        conn.commit()
        conn.close()
        if added:
            print(f"[{datetime.now(timezone.utc).isoformat()}] Incrementally ingested {added} file(s).")
        time.sleep(args.interval)

def cmd_search(args):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    q = " ".join(args.query)
    recs = [dict(r) for r in conn.execute(
        "SELECT id, record_type, title, workstream, status, confidence FROM records_fts WHERE records_fts MATCH ? LIMIT 10", (q,)
    ).fetchall()]
    docs = [dict(r) for r in conn.execute(
        "SELECT rel_path, category, snippet(documents_fts, 2, '[', ']', '...', 18) AS snippet FROM documents_fts WHERE documents_fts MATCH ? LIMIT 10", (q,)
    ).fetchall()]
    conn.close()
    print(json.dumps({"structured_records": recs, "documents": docs}, indent=2))

def cmd_status(_args):
    records = load_records()
    ws = [r for r in records if r["record_type"] == "workstream"]
    blks = [r for r in records if r["record_type"] == "blocker" and r["status"] == "open"]
    print("=== VERIDICAL MIND PROJECT STATUS ===")
    print(f"Total records: {len(records)} | Workstreams: {len(ws)} | Open blockers: {len(blks)}")
    for w in ws:
        print(f"  - [{w['workstream']}] {w['title']}: {w['status']} ({w['confidence']})")

def cmd_timeline(_args):
    records = [r for r in load_records() if r["record_type"] == "timeline_event"]
    records.sort(key=lambda x: x["created_at"])
    for r in records:
        print(f"{r['created_at']} | {r['id']} | {r['title']} ({r['confidence']})")

def cmd_workstream(args):
    ws_norm = args.name.replace("-", "_")
    records = [r for r in load_records() if r["workstream"] == ws_norm]
    print(json.dumps(records, indent=2))

def cmd_validate(_args):
    records = load_records()
    ids = {r["id"] for r in records}
    errors = []
    required = [
        "id", "record_type", "title", "description", "created_at", "updated_at",
        "status", "confidence", "workstream", "source_ids", "related_records",
        "supersedes", "superseded_by"
    ]
    for r in records:
        for k in required:
            if k not in r:
                errors.append(f"{r.get('id', '?')}: missing {k}")
        for rel in r.get("related_records", []):
            if rel not in ids and not rel.startswith("REPO-"):
                errors.append(f"{r['id']}: broken related_record {rel}")
    if errors:
        print("VALIDATION FAILED:", errors)
        sys.exit(1)
    print(f"VALIDATION PASSED: {len(records)} records verified, 0 broken references.")

def cmd_update(args):
    PROPOSALS_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    prop = {"proposal_id": f"PROP-{ts}", "created_at": ts, "target_id": args.target_id, "new_status": args.status, "note": args.note, "approved": False}
    out = PROPOSALS_DIR / f"{prop['proposal_id']}.json"
    out.write_text(json.dumps(prop, indent=2), encoding="utf-8")
    print(f"Created update proposal: {out}")

def cmd_dashboard(_args):
    records = load_records()
    DASHBOARD_DIR.mkdir(parents=True, exist_ok=True)
    TOPICS_DIR.mkdir(parents=True, exist_ok=True)
    ws_list = [r for r in records if r["record_type"] == "workstream"]
    ms_list = [r for r in records if r["record_type"] == "milestone"]
    blk_list = [r for r in records if r["record_type"] == "blocker"]
    dec_list = [r for r in records if r["record_type"] == "decision"]

    def card(r):
        return f"""<div class="card"><h3>{html.escape(r['title'])}</h3>
        <div class="meta">ID: <code>{html.escape(r['id'])}</code> | Status: <b>{html.escape(r['status'])}</b> | Confidence: <i>{html.escape(r['confidence'])}</i></div>
        <p>{html.escape(r['description'])}</p></div>"""

    ws_links = "".join(f'<li><a href="topics/{html.escape(w["workstream"])}.html">{html.escape(w["title"])}</a> — <span>{html.escape(w["status"])}</span></li>' for w in ws_list)
    index_html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Veridical Mind Knowledge Hub</title>
<style>body {{ font-family: system-ui, sans-serif; max-width: 1100px; margin: 2rem auto; padding: 0 1rem; background: #0f172a; color: #e2e8f0; }}
a {{ color: #38bdf8; }} .card {{ background: #1e293b; padding: 1rem; border-radius: 8px; margin-bottom: 1rem; border: 1px solid #334155; }}
.meta {{ font-size: 0.85rem; color: #94a3b8; margin-bottom: 0.5rem; }} input {{ width: 100%; padding: 0.6rem; border-radius: 6px; border: 1px solid #475569; background: #1e293b; color: #fff; margin-bottom: 1rem; }}</style></head><body>
<h1>Veridical Mind — Institutional Memory Dashboard</h1>
<input id="q" placeholder="Filter cards..." oninput="for(const c of document.querySelectorAll('.card')){{c.style.display=c.innerText.toLowerCase().includes(this.value.toLowerCase())?'':'none';}}">
<h2>Workstreams</h2><ul>{ws_links}</ul><h2>Active Milestones</h2>{''.join(card(m) for m in ms_list)}<h2>Critical Blockers</h2>{''.join(card(b) for b in blk_list)}<h2>Key Decisions</h2>{''.join(card(d) for d in dec_list)}</body></html>"""
    (DASHBOARD_DIR / "index.html").write_text(index_html, encoding="utf-8")
    for w in ws_list:
        ws_name = w["workstream"]
        rel = [r for r in records if r["workstream"] == ws_name and r["id"] != w["id"]]
        topic_html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(w['title'])}</title>
<style>body {{ font-family: system-ui, sans-serif; max-width: 960px; margin: 2rem auto; padding: 0 1rem; background: #0f172a; color: #e2e8f0; }}
a {{ color: #38bdf8; }} .card {{ background: #1e293b; padding: 1rem; border-radius: 8px; margin-bottom: 1rem; border: 1px solid #334155; }}.meta {{ font-size: 0.85rem; color: #94a3b8; }}</style></head><body>
<p><a href="../index.html">← Back to Dashboard</a></p><h1>{html.escape(w['title'])}</h1>{card(w)}<h2>Related Records ({len(rel)})</h2>{''.join(card(r) for r in rel)}</body></html>"""
        (TOPICS_DIR / f"{ws_name}.html").write_text(topic_html, encoding="utf-8")
    print(f"Dashboard generated at {DASHBOARD_DIR / 'index.html'} with {len(ws_list)} topic pages.")

def cmd_report(_args):
    records = load_records()
    print(f"Knowledge Hub Report: {len(records)} records, DB exists={DB_PATH.exists()}, Dashboard exists={(DASHBOARD_DIR / 'index.html').exists()}")

def main():
    p = argparse.ArgumentParser(prog="memory")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("scan").set_defaults(func=cmd_scan)
    sub.add_parser("ingest").set_defaults(func=cmd_ingest)
    wp = sub.add_parser("watch")
    wp.add_argument("--iterations", type=int, default=1)
    wp.add_argument("--interval", type=float, default=1.0)
    wp.set_defaults(func=cmd_watch)
    sp = sub.add_parser("search")
    sp.add_argument("query", nargs="+")
    sp.set_defaults(func=cmd_search)
    sub.add_parser("status").set_defaults(func=cmd_status)
    sub.add_parser("timeline").set_defaults(func=cmd_timeline)
    wsp = sub.add_parser("workstream")
    wsp.add_argument("name")
    wsp.set_defaults(func=cmd_workstream)
    sub.add_parser("validate").set_defaults(func=cmd_validate)
    up = sub.add_parser("update")
    up.add_argument("--target-id", required=True)
    up.add_argument("--status", required=True)
    up.add_argument("--note", default="")
    up.set_defaults(func=cmd_update)
    sub.add_parser("dashboard").set_defaults(func=cmd_dashboard)
    sub.add_parser("report").set_defaults(func=cmd_report)
    args = p.parse_args()
    args.func(args)

if __name__ == "__main__":
    main()
