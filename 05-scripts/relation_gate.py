# -*- coding: utf-8 -*-
"""Explicit relation gate: verdict supported + reviewed + fingerprint match."""
from evidence_utils import load_relation_reviews, load_evidence_rows, fingerprint

def load_gate():
    return {r.get("fingerprint"): r for r in load_relation_reviews()}

def passed(subject, predicate, obj, evidence=""):
    fp = fingerprint(subject, predicate, obj, evidence)
    r = load_gate().get(fp)
    return bool(r and r.get("verdict") == "supported" and r.get("reviewed") is True), fp

if __name__ == "__main__":
    g = load_gate()
    print("relation_gate: %d reviewed relations, %d supported"
          % (len(g), sum(1 for r in g.values() if r.get("verdict") == "supported")))
