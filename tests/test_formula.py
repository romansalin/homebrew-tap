"""Exercise an installed formula in a disposable home. First setup uses GitHub."""

import json
import os
import pty
import re
import runpy
import select
import subprocess
import tempfile
import time
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
FORMULA = (ROOT / "Formula/zbs-dotfiles.rb").read_text()
COMMIT = re.search(r'commit = "(\w+)"', FORMULA)[1]
VERSION = re.search(r"tags/v([0-9.]+)\.tar", FORMULA)[1]
UPDATER = runpy.run_path(str(ROOT / "scripts/update-zbs-dotfiles.py"))


class Pins(unittest.TestCase):
    def test_update(self):
        update = UPDATER["update"]
        for tag in ("v0.0.0", "v" + VERSION):
            with self.assertRaises(ValueError):
                update(FORMULA, tag, "a" * 64, "b" * 40)
        new = update(FORMULA, "v999.0.0", "a" * 64, "b" * 40)
        self.assertIn("v999.0.0.tar.gz", new)
        self.assertIn("a" * 64, new)
        self.assertIn("b" * 40, new)
        self.assertEqual(update(new, "v999.0.0", "a" * 64, "b" * 40), new)

    def test_reject_prerelease(self):
        response = b'{"tag_name":"v1.0.0","draft":false,"prerelease":true}'
        with patch.object(subprocess, "check_output", return_value=response):
            with self.assertRaises(ValueError):
                UPDATER["release"]("latest")


class Launcher(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name).resolve()
        self.source = self.home / ".local/share/chezmoi"
        self.env = {
            "PATH": os.environ["PATH"],
            "TERM": "xterm-256color",
            "HOME": str(self.home),
            "HOMEBREW_NO_AUTO_UPDATE": "1",
            "HOMEBREW_NO_ANALYTICS": "1",
            "GIT_TERMINAL_PROMPT": "0",
        }

    def zbs(self, *args, code=0):
        result = subprocess.run(
            ["zbs", *args],
            env=self.env,
            cwd=self.home,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            text=True,
            timeout=90,
        )
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def test_protect_source(self):
        self.source.mkdir(parents=True)
        script = self.source / "install.sh"
        script.write_text("#!/bin/sh\nexit 42\n")
        script.chmod(0o755)
        self.assertIn("existing", self.zbs("setup", code=1))
        self.assertEqual(script.read_text(), "#!/bin/sh\nexit 42\n")
        self.assertFalse((self.source / ".git").exists())

    def test_links_and_custom_config(self):
        self.env["CHEZMOI_SOURCE_DIR"] = str(self.home / "elsewhere")
        self.assertIn("Custom", self.zbs("setup", code=1))
        del self.env["CHEZMOI_SOURCE_DIR"]
        self.source.parent.mkdir(parents=True)
        self.source.symlink_to(self.home)
        self.assertIn("Unsafe", self.zbs("setup", code=1))

    def cancel_setup(self):
        master, slave = pty.openpty()
        self.addCleanup(os.close, master)
        with subprocess.Popen(
            ["zbs", "setup"],
            env=self.env,
            cwd=self.home,
            stdin=slave,
            stdout=slave,
            stderr=slave,
        ) as process:
            os.close(slave)
            output = b""
            deadline = time.monotonic() + 120
            try:
                while (
                    b"Cancel" not in output
                    or b"Choose components manually" not in output
                ):
                    if process.poll() is not None or time.monotonic() > deadline:
                        self.fail(output.decode(errors="replace"))
                    if select.select([master], [], [], 1)[0]:
                        output += os.read(master, 8192)
                os.write(master, b"\x1b")
                deadline = time.monotonic() + 15
                while process.poll() is None:
                    if time.monotonic() > deadline:
                        self.fail(output.decode(errors="replace")[-600:])
                    if select.select([master], [], [], 0.2)[0]:
                        data = os.read(master, 8192)
                        if not data:
                            break
                        output += data
                self.assertEqual(process.wait(timeout=5), 0, output)
            finally:
                if process.poll() is None:
                    process.kill()

    def test_first_run_and_resume(self):
        self.assertIn(VERSION, self.zbs("--version"))
        self.assertIn("interactive", self.zbs("setup", code=1))
        self.assertIn("Preview only", self.zbs("plan", "--components", "shell"))
        self.assertFalse(self.source.exists())
        self.cancel_setup()

        def git(*args):
            return subprocess.check_output(
                ["git", *args], cwd=self.source, env=self.env, text=True
            ).strip()

        self.assertEqual(git("rev-parse", "HEAD"), COMMIT)
        self.assertEqual(git("branch", "--show-current"), "zbs-stable")
        self.assertEqual(git("status", "--porcelain"), "")
        channel = self.home / ".local/state/zbs/backups/channel.json"
        self.assertEqual(json.loads(channel.read_text())["channel"], "stable")
        self.zbs("update", "--check")
        (self.source / "README.md").write_text("user edit")
        self.cancel_setup()
        self.assertEqual((self.source / "README.md").read_text(), "user edit")
        self.assertFalse((self.home / ".zshrc").exists())
        self.assertFalse((self.home / ".config/zbs/components").exists())


if __name__ == "__main__":
    unittest.main()
