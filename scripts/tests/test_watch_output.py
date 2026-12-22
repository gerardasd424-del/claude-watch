"""End-to-end check that watch.py lists the hook frames Claude is told to read."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent.parent


@unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg not installed")
class TestWatchOutput(unittest.TestCase):

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="watch-output-test-"))

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_lists_every_hook_frame(self):
        video = self.tmp / "v.mp4"
        subprocess.run(
            ["ffmpeg", "-loglevel", "error", "-f", "lavfi",
             "-i", "testsrc=duration=31:size=160x120:rate=10", str(video)],
            check=True,
        )
        # Isolated HOME and cwd, no keys: the test must never reach a Whisper API.
        env = {k: v for k, v in os.environ.items()
               if k not in ("GROQ_API_KEY", "OPENAI_API_KEY")}
        env["HOME"] = env["USERPROFILE"] = str(self.tmp)
        out = subprocess.run(
            [sys.executable, str(SCRIPT_DIR / "watch.py"), str(video),
             "--no-whisper", "--out-dir", str(self.tmp / "work")],
            check=True, capture_output=True, text=True, env=env, cwd=self.tmp,
        ).stdout
        hook_frames = sorted((self.tmp / "work" / "hook_frames").glob("*.jpg"))
        self.assertTrue(hook_frames)
        for path in hook_frames:
            self.assertIn(str(path), out)


if __name__ == "__main__":
    unittest.main()
