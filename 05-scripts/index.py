# -*- coding: utf-8 -*-
"""Build 03-knowledge/units/_index.json (derived)."""
import json
from evidence_utils import iter_cards, split_card, ku_id, UNITS

def main():
    items = []
    for p in iter_cards():
        m, _ = split_card(p)
        items.append({"ku_id": ku_id(p), "title": m.get("title"), "type": m.get("type"),
                      "sub_type": m.get("sub_type"), "role": m.get("role"),
                      "status": m.get("status", "active"),
                      "evidence_status": m.get("evidence_status"),
                      "confidence": m.get("confidence"),
                      "sources": [s.get("doc_id") for s in m.get("sources", []) or []]})
    out = {"count": len(items), "items": items}
    (UNITS / "_index.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("index: %d units -> units/_index.json" % len(items))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
