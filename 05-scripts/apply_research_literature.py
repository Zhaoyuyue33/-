# -*- coding: utf-8 -*-
"""Fill card '研究文献' with APPROVED literature. Requires explicit --approve file."""
import sys, json
from pathlib import Path
from evidence_utils import KNOW, PROC, split_card, write_card, iter_cards, ku_id

def main():
    approve = PROC / "pools" / "research-literature-approved.json"
    if not approve.exists():
        print("apply_research_literature: no approved list; nothing to do"); return 0
    approved = json.loads(approve.read_text(encoding="utf-8"))
    by_ku = {}
    for r in approved:
        by_ku.setdefault(r.get("ku_id"), []).append(r)
    if not any("--write" in a for a in sys.argv):
        print("apply_research_literature: dry run, %d cards eligible (add --write)" % len(by_ku))
        return 0
    n = 0
    for p in iter_cards():
        ku = ku_id(p)
        if ku not in by_ku:
            continue
        m, body = split_card(p)
        lines = ["## 研究文献", ""]
        for r in by_ku[ku]:
            lines.append("- %s（%s）— 书目型字段，不参与核验" % (r.get("title"), r.get("year")))
        body = body.rstrip() + "\n\n" + "\n".join(lines) + "\n"
        write_card(p, m, body); n += 1
    print("apply_research_literature: wrote %d cards" % n)
    return 0

if __name__ == "__main__":
    sys.exit(main())
