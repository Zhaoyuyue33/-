# -*- coding: utf-8 -*-
"""Relation normalization/dedup + gate -> relations.json, graph.json, graph.html."""
import json, math, html
from evidence_utils import (iter_cards, split_card, ku_id, parse_relations, load_predicates,
                            label_to_predicate, load_relation_reviews, fingerprint, KNOW)

def main():
    preds, _ = load_predicates()
    reviews = {r.get("fingerprint"): r for r in load_relation_reviews()}
    formal, pending = [], []
    nodes = {}
    for p in iter_cards():
        ku = ku_id(p)
        m, body = split_card(p)
        nodes[ku] = {"id": ku, "title": m.get("title"), "type": m.get("type")}
        for rel in parse_relations(m, body):
            pred = label_to_predicate(rel["label"], preds) or rel["label"]
            fp = fingerprint(ku, pred, rel["object"], rel.get("evidence", ""))
            row = {"subject": ku, "predicate": pred, "object": rel["object"],
                   "label": rel["label"], "evidence": rel.get("evidence"),
                   "fingerprint": fp}
            rv = reviews.get(fp)
            if rv and rv.get("verdict") == "supported" and rv.get("reviewed") is True:
                formal.append(row)
            else:
                row["reason"] = (rv or {}).get("reason", "not reviewed")
                pending.append(row)
    # dedupe formal edges
    seen, uniq = set(), []
    for r in formal:
        k = (r["subject"], r["predicate"], r["object"])
        if k not in seen:
            seen.add(k); uniq.append(r)
    formal = uniq
    used = set()
    for r in formal:
        used.add(r["subject"]); used.add(r["object"])
    ids = sorted(used)
    n = max(len(ids), 1)
    pos = {x: (50 + 42*math.cos(2*math.pi*i/n), 50 + 42*math.sin(2*math.pi*i/n))
           for i, x in enumerate(ids)}
    edges = []
    for r in formal:
        if r["subject"] in pos and r["object"] in pos:
            x1, y1 = pos[r["subject"]]; x2, y2 = pos[r["object"]]
            edges.append('<line x1="%.2f" y1="%.2f" x2="%.2f" y2="%.2f" stroke="#4a90d9" stroke-width="0.35"/>' % (x1,y1,x2,y2))
    dots = []
    for x in ids:
        px, py = pos[x]
        title = html.escape(str(nodes.get(x, {}).get("title") or x))
        dots.append('<circle cx="%.2f" cy="%.2f" r="1.6" fill="#c0392b"/><text x="%.2f" y="%.2f" font-size="2.4" fill="#222">%s</text>' % (px,py,px+2,py,title))
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="900" height="900">'
           '<rect width="100" height="100" fill="#fff"/>' + "".join(edges) + "".join(dots) + '</svg>')
    page = ("<!doctype html><html lang=\"zh\"><head><meta charset=\"utf-8\">"
            "<title>KDS 知识图谱</title><style>body{font-family:system-ui;margin:24px;color:#222}"
            "svg{max-width:900px;border:1px solid #ddd}li{margin:4px 0}.pending{color:#b8860b}</style>"
            "</head><body><h1>KDS 知识图谱</h1><p>正式边 %d 条；待门禁 %d 条（不绘制）。</p>%s"
            "<h2>正式关系</h2><ul>%s</ul><h2>待判读关系</h2><ul class=\"pending\">%s</ul>"
            "</body></html>") % (
        len(formal), len(pending), svg,
        "".join("<li>%s —%s→ %s</li>" % (html.escape(r["subject"]), html.escape(r["label"]), html.escape(r["object"])) for r in formal),
        "".join("<li>%s —%s→ %s（%s）</li>" % (html.escape(r["subject"]), html.escape(r["label"]), html.escape(r["object"]), html.escape(str(r["reason"]))) for r in pending))
    (KNOW / "relations.json").write_text(json.dumps({"formal": formal, "pending": pending}, ensure_ascii=False, indent=2), encoding="utf-8")
    (KNOW / "graph.json").write_text(json.dumps({"nodes": [nodes[x] for x in ids], "edges": formal}, ensure_ascii=False, indent=2), encoding="utf-8")
    (KNOW / "graph.html").write_text(page, encoding="utf-8")
    print("graph: %d nodes, %d formal edges, %d pending" % (len(ids), len(formal), len(pending)))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
