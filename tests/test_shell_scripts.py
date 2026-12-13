import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "dot_local/bin"


class ShellScriptsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.bin = Path(self.temp.name)
        self.log = self.bin / "git.log"
        self.env = {**os.environ, "PATH": f"{self.bin}:{os.environ['PATH']}",
                    "GIT_LOG": str(self.log)}
        self.mock("git", """#!/bin/bash
printf '%s\\n' "$*" >> "$GIT_LOG"
case "$1" in
    fetch) exit "${FETCH_STATUS:-0}" ;;
    for-each-ref) printf '%s' "${REFS:-}" ;;
    branch) exit "${DELETE_STATUS:-0}" ;;
esac
""")

    def mock(self, name, content):
        path = self.bin / name
        path.write_text(content)
        path.chmod(0o700)

    def run_script(self, name, answer="", **env):
        return subprocess.run(
            ["/bin/bash", str(SCRIPTS / f"executable_{name}")],
            input=answer, text=True, capture_output=True,
            env={**self.env, **env}, timeout=10,
        )

    def test_gprune_no_branches_and_fetch_failure(self):
        result = self.run_script("gprune")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("No gone branches.", result.stdout)
        self.assertNotIn("branch -D", self.log.read_text())
        self.log.unlink()
        result = self.run_script("gprune", FETCH_STATUS="23")
        self.assertEqual(result.returncode, 23)
        self.assertEqual(self.log.read_text(), "fetch --prune\n")

    def test_gprune_confirmation_and_delete_failure(self):
        refs = "topic [gone]\nother [gone]\nkeep [ahead 1]\n"
        for answer in ("", "n\n", "yes\n", "y\n", "Y\n"):
            with self.subTest(answer=answer):
                self.log.unlink(missing_ok=True)
                result = self.run_script("gprune", answer, REFS=refs)
                self.assertEqual(result.returncode, 0, result.stderr)
                deleted = "branch -D -- topic other" in self.log.read_text()
                self.assertEqual(deleted, answer in ("y\n", "Y\n"))
        result = self.run_script("gprune", "y\n", REFS=refs, DELETE_STATUS="7")
        self.assertEqual(result.returncode, 7)

    def test_uvup_output_and_failure_propagation(self):
        self.mock("uv", """#!/bin/bash
test "$*" = 'tree --no-dev --outdated --format json --preview-features json-output' || exit 9
printf '%s' '{"resolution":[{"kind":"package","name":"z","version":"1"},{"kind":"package","name":"a","version":"2","latest_version":"3"},{"kind":"package","name":"a","version":"2","latest_version":"3"},{"kind":"workspace","name":"skip","version":"1"}]}'
""")
        result = self.run_script("uvup")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual([line.split() for line in result.stdout.splitlines()],
                         [["a", "2", "3"], ["z", "1"]])
        self.mock("uv", "#!/bin/bash\nexit 17\n")
        self.assertEqual(self.run_script("uvup").returncode, 17)
        self.mock("uv", "#!/bin/bash\nprintf 'invalid json'\n")
        self.assertNotEqual(self.run_script("uvup").returncode, 0)


if __name__ == "__main__":
    unittest.main()
