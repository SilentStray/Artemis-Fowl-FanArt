import subprocess
import sys
import unittest
from pathlib import Path


class RunsAlone(unittest.TestCase):
    def test_everything_the_tool_needs_is_here(self):
        root = Path(__file__).resolve().parents[2]
        done = subprocess.run([sys.executable, "-c", "from studio import config, jobs"], cwd=root, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)


if __name__ == "__main__":
    unittest.main()
