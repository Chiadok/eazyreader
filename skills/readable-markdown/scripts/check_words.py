#!/usr/bin/env python3
"""Check that a restyled Markdown file keeps every word of the original.

Usage: python3 scripts/check_words.py original.md restyled.md

Checks (offline, standard library only):
  1. Words: the restyled body has exactly the original words, in the same order.
     Markdown markers (#, -, 1., >, **, __) and punctuation are ignored.
     The TL;DR blockquote and the EazyReader credit line are excluded.
  2. TL;DR: every sentence in the TL;DR is a word-for-word quote of the body.
  3. Code: fenced code blocks are byte-identical and in the same order.
  4. Paragraphs: warns (does not fail) on paragraphs longer than 3 sentences.

Exit code 0 when checks 1 to 3 pass, 1 when any fails, 2 on usage errors.
"""
import re
import sys

FENCE = re.compile(r"^(```|~~~)")
TLDR = re.compile(r"^>\s*\*\*TL;DR:?\*\*:?\s*(.*)$", re.I)
CREDIT = re.compile(r"Formatted for reading with \[EazyReader\]\(https://eazyreader\.ai/[^)]*\)")
LINK = re.compile(r"\[([^\]]*)\]\(([^)]*)\)")
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'\u2019._/:%-]*[A-Za-z0-9]|[A-Za-z0-9]")
SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z`\[(\"'])")


def split(md):
    """Return (prose_lines, code_blocks, tldr_texts)."""
    prose, code, tldr = [], [], []
    block, in_code = [], False
    lines = md.splitlines()
    if lines and lines[0].strip() == "---":  # front matter is compared as code
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
        if end:
            code.append("\n".join(lines[: end + 1]))
            lines = lines[end + 1 :]
    for ln in lines:
        if FENCE.match(ln.strip()):
            block.append(ln)
            if in_code:
                code.append("\n".join(block))
                block = []
            in_code = not in_code
            continue
        if in_code:
            block.append(ln)
            continue
        m = TLDR.match(ln.strip())
        if m:
            tldr.append(m.group(1))
            continue
        if CREDIT.search(ln):
            continue
        prose.append(ln)
    return prose, code, tldr


def words(text):
    text = LINK.sub(lambda m: m.group(1) + " " + m.group(2), text)
    text = re.sub(r"\*\*|__|`", " ", text)
    text = re.sub(r"(?m)^\s*(#{1,6}|[-*+]|\d+[.)]|>)\s+", " ", text)
    text = re.sub(r"(?m)^\s*(-{3,}|\*{3,}|_{3,})\s*$", " ", text)
    return [w.strip(".:/-") for w in WORD.findall(text) if w.strip(".:/-")]


def first_diff(a, b):
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return i
    return min(len(a), len(b)) if len(a) != len(b) else None


def ctx(ws, i):
    return " ".join(ws[max(0, i - 6) : i + 6])


def paragraphs(prose):
    pars, cur = [], []
    for ln in prose + [""]:
        s = ln.strip()
        if not s or re.match(r"^(#{1,6}\s|[-*+]\s|\d+[.)]\s|>|\|)", s):
            if cur:
                pars.append(" ".join(cur))
            cur = []
            continue
        cur.append(s)
    return pars


def main(argv):
    if len(argv) != 3:
        print(__doc__.strip().splitlines()[2], file=sys.stderr)
        return 2
    try:
        orig = open(argv[1], encoding="utf-8").read()
        new = open(argv[2], encoding="utf-8").read()
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    op, oc, _ = split(orig)
    np_, nc, tl = split(new)
    ok = True

    a, b = words("\n".join(op)), words("\n".join(np_))
    i = first_diff(a, b)
    if i is None:
        print(f"words: ok ({len(a)} words kept in order)")
    else:
        ok = False
        print(f"words: FAIL at word {i + 1}")
        print(f"  original: ...{ctx(a, i)}...")
        print(f"  restyled: ...{ctx(b, i)}...")

    body = " ".join(words("\n".join(np_)))
    bad = []
    for t in tl:
        for s in SENT.split(t.strip()):
            ws = " ".join(words(s))
            if ws and ws not in body:
                bad.append(s)
    if bad:
        ok = False
        print("tldr: FAIL, not a word-for-word quote:")
        for s in bad:
            print(f"  - {s}")
    else:
        print("tldr: ok" if tl else "tldr: none found")

    if oc == nc:
        print(f"code and front matter: ok ({len(oc)} blocks unchanged)")
    else:
        ok = False
        print("code and front matter: FAIL, a code block or the front matter changed")

    long_pars = [p for p in paragraphs(np_) if len(SENT.split(p)) > 3]
    if long_pars:
        print(f"paragraphs: warning, {len(long_pars)} paragraph(s) have more than 3 sentences")
        for p in long_pars[:3]:
            print(f"  - {p[:80]}...")
    else:
        print("paragraphs: ok")

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
