import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WATCHDOG = ROOT / ".agents/skills/ryu-animation/scripts/ryu_task_watchdog.py"


class RyuTaskWatchdogIntegrationTests(unittest.TestCase):
    def run_cli(self, db: Path, *args):
        result = subprocess.run(
            [sys.executable, str(WATCHDOG), "--db", str(db), *args],
            capture_output=True,
            text=True,
        )
        payload = json.loads(result.stdout) if result.stdout.strip() else {}
        return result.returncode, payload

    def test_duplicate_key_blocks_second_active_task(self):
        with tempfile.TemporaryDirectory() as temp:
            db = Path(temp) / "registry.sqlite3"
            code, first = self.run_cli(db, "register", "--task-id", "a", "--title", "Build scene", "--dedupe-key", "demo:scene:build")
            self.assertEqual(code, 0)
            self.assertFalse(first["duplicate"])
            code, duplicate = self.run_cli(db, "register", "--task-id", "b", "--title", "Build scene again", "--dedupe-key", "demo:scene:build")
            self.assertEqual(code, 3)
            self.assertTrue(duplicate["duplicate"])
            self.assertEqual(duplicate["task"]["task_id"], "a")

    def test_heartbeat_and_completion(self):
        with tempfile.TemporaryDirectory() as temp:
            db = Path(temp) / "registry.sqlite3"
            self.run_cli(db, "register", "--task-id", "c", "--title", "Render final", "--dedupe-key", "demo:render:final")
            code, heartbeat = self.run_cli(db, "heartbeat", "--task-id", "c", "--step", "render-preview")
            self.assertEqual(code, 0)
            self.assertEqual(heartbeat["task"]["current_step"], "render-preview")
            code, done = self.run_cli(db, "complete", "--task-id", "c", "--output", "renders/final.mp4")
            self.assertEqual(code, 0)
            self.assertEqual(done["task"]["status"], "completed")


if __name__ == "__main__":
    unittest.main()
