import json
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

    def test_workstream_voice_and_avatar(self):
        res = mcp_server.handle_tool("get_workstream_status", {"workstream": "voice_and_avatar"})
        ids = {r["id"] for r in res}
        self.assertIn("WS-VOICE-AVATAR", ids)
        self.assertIn("INST-AVATAR-01", ids)
        self.assertIn("DEC-PROVIDER-NEUTRAL", ids)
        self.assertIn("BLK-LIVE-PROVIDER", ids)

    def test_dashboard_exists(self):
        self.assertTrue((HUB / "14_DASHBOARD" / "index.html").exists())
        self.assertTrue((HUB / "14_DASHBOARD" / "topics" / "voice_and_avatar.html").exists())

if __name__ == "__main__":
    unittest.main()
