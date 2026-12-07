# -*- coding: utf-8 -*-
"""Domain/range checking against predicates.yml. No semantic decisions."""
from evidence_utils import load_predicates, label_to_predicate, TYPE_DIRS, DIR_TYPES


def card_type(ku):
    parts = ku.split("/")
    if parts and parts[0] == "units":
        parts = parts[1:]
    d = parts[0] if parts else ""
    return DIR_TYPES.get(d)


def check_relation(subj_ku, rel):
    preds, forbidden = load_predicates()
    p = label_to_predicate(rel.get("label"), preds)
    if p is None:
        return "unknown predicate label: " + rel.get("label", "")
    if p in forbidden:
        return "forbidden predicate: " + p
    spec = preds[p]
    dom = set(str(spec.get("domain", "")).split("|"))
    rng = set(str(spec.get("range", "")).split("|"))
    st = card_type(subj_ku)
    ot = card_type(rel.get("object", ""))
    if st and st not in dom:
        return "domain mismatch: %s not in %s" % (st, sorted(dom))
    if ot and ot not in rng:
        return "range mismatch: %s not in %s" % (ot, sorted(rng))
    return None
