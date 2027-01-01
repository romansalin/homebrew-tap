"""Pin a published zbs release and its Git commit together."""

import hashlib
import io
import json
import re
import subprocess
import sys
import tarfile
from pathlib import Path

REPO = "romansalin/zbs-dotfiles"
BASE = f"https://github.com/{REPO}"
FORMULA = Path(__file__).resolve().parents[1] / "Formula/zbs-dotfiles.rb"
TAG = r"v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}"


def download(url):
    return subprocess.check_output(
        ["curl", "-fsSL", "--proto", "=https", "--retry", "3", url]
    )


def release(requested):
    if requested != "latest" and not re.fullmatch(TAG, requested):
        raise ValueError("Expected latest or vMAJOR.MINOR.PATCH")
    endpoint = "latest" if requested == "latest" else f"tags/{requested}"
    data = json.loads(
        download(f"https://api.github.com/repos/{REPO}/releases/{endpoint}")
    )
    tag = data["tag_name"]
    if (
        data["draft"]
        or data["prerelease"]
        or not re.fullmatch(TAG, tag)
        or requested not in ("latest", tag)
    ):
        raise ValueError("Expected a published stable release")
    return tag


def pins(tag):
    archive = download(f"{BASE}/archive/refs/tags/{tag}.tar.gz")
    with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as tar:
        commit = tar.pax_headers.get("comment", "")
    ref = f"refs/tags/{tag}"
    lines = subprocess.check_output(
        ["git", "ls-remote", "--tags", f"{BASE}.git", ref, ref + "^{}"], text=True
    )
    refs = {name: oid for oid, name in (line.split() for line in lines.splitlines())}
    if not re.fullmatch("[a-f0-9]{40}", commit) or commit != refs.get(
        ref + "^{}", refs.get(ref)
    ):
        raise ValueError("The release archive and Git tag disagree")
    return hashlib.sha256(archive).hexdigest(), commit


def update(text, tag, digest, commit):
    url = f"{BASE}/archive/refs/tags/"
    pattern = rf'^  url "{re.escape(url)}({TAG})\.tar\.gz"$'
    (previous,) = re.findall(pattern, text, re.M)
    if tuple(map(int, tag[1:].split("."))) < tuple(map(int, previous[1:].split("."))):
        raise ValueError("Refusing to downgrade")
    result = re.sub(pattern, f'  url "{url}{tag}.tar.gz"', text, flags=re.M)
    for key, length, value in (
        ("  sha256 ", 64, digest),
        ("    commit = ", 40, commit),
    ):
        result, count = re.subn(
            rf'^{key}"[a-f0-9]{{{length}}}"$', f'{key}"{value}"', result, flags=re.M
        )
        if count != 1:
            raise ValueError(f"Expected one {key.strip()} in the formula")
    if tag == previous and result != text:
        raise ValueError(f"Published release changed for {tag}")
    return result


def main():
    if len(sys.argv) != 2:
        sys.exit(
            "Usage: python3 scripts/update-zbs-dotfiles.py latest|vMAJOR.MINOR.PATCH"
        )
    tag = release(sys.argv[1])
    before = FORMULA.read_text()
    after = update(before, tag, *pins(tag))
    if before != after:
        FORMULA.write_text(after)
    print(tag)


if __name__ == "__main__":
    main()
