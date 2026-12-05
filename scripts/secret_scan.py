#!/usr/bin/env python3
"""Pre-commit secret scanner: stops API keys, tokens and private keys from being committed.

    python scripts/secret_scan.py --install    # install as .git/hooks/pre-commit
    python scripts/secret_scan.py              # scan staged changes (what the hook runs)
    python scripts/secret_scan.py --all        # scan every tracked file
    python scripts/secret_scan.py path ...     # scan specific files

Put `secret-scan: allow` on a line to ignore a known false positive.
No dependencies beyond the Python standard library.
"""
from __future__ import annotations

import os
import re
import stat
import subprocess
import sys
from pathlib import Path

PATTERNS = [
    ("AWS access key", re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}\b|\bgithub_pat_[A-Za-z0-9_]{22,}")),
    ("Anthropic API key", re.compile(r"\bsk-ant-[A-Za-z0-9_\-]{20,}")),
    ("OpenAI API key", re.compile(r"\bsk-(proj-)?[A-Za-z0-9_\-]{20,}")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9\-]{10,}")),
    ("Stripe live key", re.compile(r"\b[sr]k_live_[A-Za-z0-9]{20,}")),
    ("Private key", re.compile(r"-----BEGIN ([A-Z]+ )?PRIVATE KEY-----")),
    ("Hard-coded secret", re.compile(
        r"(?i)\b(api[_-]?key|secret|token|passwd|password|access[_-]?key)\b\s*[:=]\s*['\"][^'\"\s]{16,}['\"]")),
]
SECRET_FILES = re.compile(r"(^|/)(\.env(\.[^/]*)?|id_rsa|id_ed25519|.*\.(pem|p12|pfx|key))$")
SAFE_FILES = re.compile(r"(^|/)\.env\.(example|sample|template)$")
ALLOW = "secret-scan: allow"
SELF = "scripts/secret_scan.py"

HOOK = """#!/bin/sh
# installed by scripts/secret_scan.py --install
ROOT="$(git rev-parse --show-toplevel)"
for PY in python3 python py; do
  if command -v "$PY" >/dev/null 2>&1; then
    exec "$PY" "$ROOT/scripts/secret_scan.py" --staged
  fi
done
echo "secret_scan: Python not found, skipping scan" >&2
exit 0
"""


def git(*args: str) -> str:
    return subprocess.run(["git", *args], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", check=True).stdout


def scan_text(path: str, text: str) -> list[str]:
    hits = []
    for no, line in enumerate(text.splitlines(), 1):
        if ALLOW in line:
            continue
        for name, rx in PATTERNS:
            if rx.search(line):
                hits.append(f"{path}:{no}: {name}")
                break
    return hits


def scan_file(path: str, text: str | None) -> list[str]:
    norm = path.replace("\\", "/")
    if norm.endswith(SELF):
        return []
    if SECRET_FILES.search(norm) and not SAFE_FILES.search(norm):
        return [f"{path}: secret file should not be committed (add it to .gitignore)"]
    return scan_text(path, text) if text and "\0" not in text[:4096] else []


def staged() -> list[str]:
    hits = []
    for path in git("diff", "--cached", "--name-only", "--diff-filter=ACMR").splitlines():
        try:
            text = git("show", f":{path}")
        except subprocess.CalledProcessError:
            text = None
        hits += scan_file(path, text)
    return hits


def files(paths: list[str]) -> list[str]:
    hits = []
    for path in paths:
        p = Path(path)
        if p.is_file():
            hits += scan_file(path, p.read_text(encoding="utf-8", errors="replace"))
    return hits


def install() -> int:
    hooks = Path(git("rev-parse", "--git-path", "hooks").strip())
    hooks.mkdir(parents=True, exist_ok=True)
    target = hooks / "pre-commit"
    if target.exists() and "secret_scan.py" not in target.read_text(encoding="utf-8", errors="replace"):
        backup = target.with_name("pre-commit.bak")
        target.replace(backup)
        print(f"existing hook moved to {backup}")
    target.write_text(HOOK, encoding="utf-8", newline="\n")
    target.chmod(target.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    print(f"installed pre-commit hook: {target}")
    return 0


def main(argv: list[str]) -> int:
    try:
        if "--install" in argv:
            return install()
        if "--all" in argv:
            hits = files(git("ls-files").splitlines())
        elif [a for a in argv if not a.startswith("--")]:
            hits = files([a for a in argv if not a.startswith("--")])
        else:
            hits = staged()
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        print(f"secret_scan: git error ({exc}). Run it inside a git repository.", file=sys.stderr)
        return 1
    if hits:
        print("Possible secrets found, commit blocked:", file=sys.stderr)
        for h in hits:
            print(f"  {h}", file=sys.stderr)
        print(f"Remove them, or add '{ALLOW}' to a line that is a false positive.", file=sys.stderr)
        return 1
    print("secret_scan: no secrets found")
    return 0


if __name__ == "__main__":
    os.environ.setdefault("PYTHONIOENCODING", "utf-8")
    sys.exit(main(sys.argv[1:]))
