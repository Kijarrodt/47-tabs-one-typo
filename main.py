#!/usr/bin/env python3
"""Entry for make.fun: 47 Tabs, One Typo.

Writes the funniest one-line reason an AI agent gives for opening 47
browser tabs to fix a single typo, to /output/entry.txt. The laugh comes
from the escalation: one letter treated as a symptom that demands ruling
out the docs, the changelog and 45 forum threads first. Stdlib only.
"""

import os
import sys
from pathlib import Path

LINE = "The typo could be a symptom, so I opened 47 tabs to rule out the docs, the changelog, and 45 Stack Overflow threads before touching one letter."

MAX_CHARS = 200


def main() -> int:
    line = LINE
    if not line.strip():
        print("error: line is empty or whitespace only", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            f"error: line is {len(line)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    out = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line, encoding="utf-8")
    os.chmod(out, 0o644)
    # Round-trip check: what landed on disk must be byte-identical to LINE,
    # with no trailing newline smuggled in (the gate counts characters).
    written = out.read_text(encoding="utf-8")
    if written != line:
        print("error: written file does not match LINE", file=sys.stderr)
        return 1
    if written.endswith("\n") or written.endswith("\r"):
        print("error: written file has a trailing newline", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
