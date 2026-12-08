import json
import sqlite3
import subprocess
import sys
import unittest
from pathlib import Path

HUB = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(HUB / "16_AUTOMATION"))
import mcp_server  # noqa: E402

class TestMemorySystem(unittest.TestCase):
    def test_validate_cli(self):
        r = subprocess.run([sys.executable, str(HUB / "16_AUTOMATION" / "memory_cli.py"), "validate"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("VALIDATION PASSED", r.stdout)

    def test_search_voice_avatar(self):
        res = mcp_server.handle_tool("search_project_memory", {"query": "avatar"})
        self.assertTrue(len(res) >= 1)

    def test_documents_fts_populated(self):
        db = HUB / "17_STRUCTURED_MEMORY" / "indexes" / "veridical_memory.db"
        conn = sqlite3.connect(db)
        cnt = conn.execute("SELECT COUNT(*) FROM documents_fts").fetchone()[0]
        conn.close()
        self.assertGreaterEqual(cnt, 500)

    def test_workstream_voice_and_avatar(self):
        res = mcp_server.handle_tool("get_workstream_status", {"workstream": "voice_and_avatar"})
        ids = {r["id"] for r in res}
        self.assertIn("WS-VOICE-AVATAR", ids)
        self.assertIn("INST-AVATAR-01", ids)
        self.assertIn("DEC-PROVIDER-NEUTRAL", ids)
        self.assertIn("BLK-LIVE-PROVIDER", ids)

    def test_mcp_stdio_jsonrpc(self):
        reqs = "\n".join([
            json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}),
            json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}),
            json.dumps({"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_project_context", "arguments": {}}}),
        ]) + "\n"
        r = subprocess.run([sys.executable, str(HUB / "16_AUTOMATION" / "mcp_server.py")], input=reqs, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        lines = [json.loads(line) for line in r.stdout.strip().splitlines() if line.strip()]
        self.assertEqual(len(lines), 3)
        self.assertEqual(len(lines[1]["result"]["tools"]), 11)

    def test_physical_migration_exists(self):
        self.assertTrue((HUB / "01_ORIGINAL_SOURCES" / "CODEBASE" / "CORE").exists())
        self.assertTrue((HUB / "01_ORIGINAL_SOURCES" / "DOCUMENTATION").exists())

    def test_dashboard_exists(self):
        self.assertTrue((HUB / "14_DASHBOARD" / "index.html").exists())
        self.assertTrue((HUB / "14_DASHBOARD" / "topics" / "voice_and_avatar.html").exists())

if __name__ == "__main__":
    unittest.main()
