"""Bootstrap the pinned release, then use the user's updatable Git checkout."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

from zbs import transaction, wizard
from zbs.cli import parser
from zbs.snapshots import safe
from zbs.workspace import git_environment

RELEASE = Path(__file__).resolve().parents[1]
REMOTE = "https://github.com/romansalin/zbs-dotfiles.git"
MARKER = ".git/zbs-homebrew"


def bootstrap(home, source, version, commit):
    # Clone without running checkout hooks. Verify the peeled tag before checkout.
    source.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=source.parent, prefix=".zbs-") as tmp:
        checkout = Path(tmp) / "source"

        def git(*args):
            return subprocess.check_output(
                ["git", "-c", "core.hooksPath=/dev/null", *args],
                cwd=tmp,
                env=git_environment(GIT_NO_REPLACE_OBJECTS="1"),
                text=True,
            ).strip()

        git("clone", "--no-checkout", "--", REMOTE, "source")
        if (
            git("-C", "source", "rev-parse", f"refs/tags/v{version}^{{commit}}")
            != commit
        ):
            raise ValueError("The release tag differs from the Homebrew formula.")
        git("-C", "source", "checkout", "-b", "zbs-stable", commit)
        (checkout / MARKER).touch(exist_ok=False)
        # Same filesystem. rename refuses to replace a nonempty directory.
        checkout.rename(source)
    if transaction.channel(home) is None:
        transaction.save_channel(home, "stable")


def run(root, args):
    os.execv(root / "install.sh", ["install.sh", *args])


def main(version, commit, args):
    if any(arg in ("-h", "--help", "--version") for arg in args):
        run(RELEASE, args)
    home = Path.home().resolve()
    source = home / ".local/share/chezmoi"
    if (
        os.getenv("CHEZMOI_SOURCE_DIR")
        or os.getenv("CHEZMOI_CONFIG_FILE")
        or Path(os.getenv("XDG_DATA_HOME") or source.parent) != source.parent
        or Path(os.getenv("XDG_CONFIG_HOME") or home / ".config") != home / ".config"
        or os.path.lexists(home / ".config/chezmoi")
    ):
        raise ValueError(
            "Custom chezmoi setup. Run ./install.sh from a trusted zbs checkout."
        )
    safe(home, ".local/share/chezmoi/install.sh")
    if source.exists() and any(source.iterdir()):
        marker = safe(source, MARKER)
        if (
            not marker.is_file()
            or marker.is_symlink()
            or (source / "install.sh").is_symlink()
        ):
            raise ValueError(
                "Keeping existing chezmoi source. Use ./install.sh in your trusted zbs checkout."
            )
        run(source, args or ["menu"])
    if args[:1] == ["plan"]:
        run(RELEASE, args)
    if args[:1] != ["setup"]:
        print("Preview with zbs plan --select or start with zbs setup.")
        return int(bool(args))
    parser().parse_args(args)
    if not wizard.interactive():
        raise ValueError("Run zbs setup in an interactive terminal.")
    bootstrap(home, source, version, commit)
    run(source, args)


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1], sys.argv[2], sys.argv[3:]))
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"zbs: {error}")
