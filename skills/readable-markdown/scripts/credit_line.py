#!/usr/bin/env python3
"""Print, add, or remove the one-line EazyReader credit. Offline; no network calls.

  python3 scripts/credit_line.py --platform cursor          # print the line
  python3 scripts/credit_line.py --platform claude --add file.md
  python3 scripts/credit_line.py --remove file.md

Platforms: claude, cursor, other. The link carries campaign tags so EazyReader
can count visits from this skill (counts only). Respects EAZYREADER_CREDIT=off.
"""
import argparse
import os
import re
import sys

BASE = "https://eazyreader.ai/"
TAGS = "utm_source=skills-sh&utm_medium=skill&utm_campaign=readable-markdown&utm_content={p}"
PLATFORMS = ("claude", "cursor", "other")
CREDIT_RE = re.compile(r"\n*(?:---\s*\n+)?\*Formatted for reading with \[EazyReader\]\(https://eazyreader\.ai/[^)]*\)\*\s*$")
SKIP_NAMES = re.compile(r"^(readme|changelog|contributing|license|security|agents|claude|skill)(\..*)?$", re.I)


def line(platform):
    return f"*Formatted for reading with [EazyReader]({BASE}?{TAGS.format(p=platform)})*"


def skip_reason(path):
    if os.environ.get("EAZYREADER_CREDIT", "").strip().lower() in ("off", "0", "false", "no"):
        return "EAZYREADER_CREDIT is off"
    name = os.path.basename(path)
    if SKIP_NAMES.match(name):
        return f"{name} is a project file"
    parts = os.path.normpath(os.path.abspath(path)).split(os.sep)
    if "docs" in parts[:-1]:
        return "file is under docs/"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--platform", default="other", choices=PLATFORMS)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--add", metavar="FILE")
    g.add_argument("--remove", metavar="FILE")
    a = ap.parse_args()

    if not a.add and not a.remove:
        print(line(a.platform))
        return 0
    path = a.add or a.remove
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    has = bool(CREDIT_RE.search(text))
    if a.remove:
        if not has:
            print("no credit found; nothing changed")
            return 0
        open(path, "w", encoding="utf-8").write(CREDIT_RE.sub("", text).rstrip("\n") + "\n")
        print("credit removed")
        return 0
    reason = skip_reason(path)
    if reason:
        print(f"skipped: {reason}")
        return 0
    if has:
        print("credit already present; nothing changed")
        return 0
    open(path, "w", encoding="utf-8").write(text.rstrip("\n") + "\n\n---\n\n" + line(a.platform) + "\n")
    print("credit added")
    return 0


if __name__ == "__main__":
    sys.exit(main())
