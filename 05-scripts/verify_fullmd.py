# -*- coding: utf-8 -*-
"""Transcription coverage + closing checks for a full.md against content_list_v2.json."""
import sys, json, re
from pathlib import Path

def main():
    if len(sys.argv) < 3:
        print("usage: verify_fullmd.py <full.md> <content_list_v2.json>")
        return 2
    full = Path(sys.argv[1]); listing = Path(sys.argv[2])
    if not full.exists() or not listing.exists():
        print("FAIL missing input file"); return 1
    lines = full.read_text(encoding="utf-8").splitlines()
    data = json.loads(listing.read_text(encoding="utf-8"))
    items = data.get("items", data if isinstance(data, list) else [])
    issues = []
    for it in items:
        span = it.get("lines") or []
        if isinstance(span, str):
            m = re.match(r"(\d+)[–-](\d+)", span)
            span = [int(m.group(1)), int(m.group(2))] if m else []
        if len(span) == 2:
            a, b = span
            if b > len(lines):
                issues.append("%s: span %d-%d exceeds file (%d lines)" % (it.get("id"), a, b, len(lines)))
                continue
            chunk = "\n".join(lines[a-1:b])
            needle = it.get("check") or it.get("text")
            if needle and needle not in chunk:
                issues.append("%s: expected text not found at L%d-%d" % (it.get("id"), a, b))
    print("verify_fullmd: %d lines, %d items, %d issues" % (len(lines), len(items), len(issues)))
    for x in issues:
        print("  ISSUE " + x)
    return 1 if issues else 0

if __name__ == "__main__":
    sys.exit(main())
