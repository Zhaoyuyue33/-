# -*- coding: utf-8 -*-
"""Build 03-knowledge/structure/_index.json from layer files (derived)."""
import json
from pathlib import Path
from evidence_utils import split_card, STRUCT

LAYERS = ["topics", "themes", "dimensions", "domains"]

def main():
    out = {}
    for layer in LAYERS:
        items = []
        for p in sorted((STRUCT / layer).glob("*.md")):
            m, body = split_card(p)
            members = m.get("members") or []
            if isinstance(members, str):
                members = [x.strip() for x in members.split(",") if x.strip()]
            items.append({"id": m.get("id") or p.stem, "title": m.get("title") or p.stem,
                          "status": m.get("status", "active"),
                          "members": members, "file": "%s/%s" % (layer, p.name)})
        out[layer] = {"count": len(items), "items": items}
    (STRUCT / "_index.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print("structure: " + ", ".join("%s=%d" % (k,v["count"]) for k,v in out.items()))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
