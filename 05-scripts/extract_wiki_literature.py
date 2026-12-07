# -*- coding: utf-8 -*-
"""Extract research-literature citations from cached Wikipedia text into a candidate pool."""
import json, re
from pathlib import Path
from evidence_utils import KNOW, PROC

def main():
    cache = KNOW / "external" / "wikipedia" / "_fetched.json"
    if not cache.exists():
        print("extract_wiki_literature: no cache; nothing to do"); return 0
    data = json.loads(cache.read_text(encoding="utf-8"))
    rows = []
    for title, text in data.items():
        for m in re.finditer(r"([A-Z][A-Za-z\-]+(?:\s+[A-Z][A-Za-z\-]+){0,2})\s*\((\d{4})\)", text):
            rows.append({"source": title, "author_hint": m.group(1), "year": m.group(2),
                         "context": text[max(0,m.start()-80):m.end()+80]})
    out = PROC / "pools" / "research-literature-candidates.jsonl"
    out.write_text("".join(json.dumps(r, ensure_ascii=False)+"\n" for r in rows), encoding="utf-8")
    print("extract_wiki_literature: %d candidates -> %s" % (len(rows), out.name))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
