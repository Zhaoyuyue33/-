# -*- coding: utf-8 -*-
"""Derive evidence_status/confidence from semantic claim reviews. Reports by default."""
import sys, argparse
from evidence_utils import (iter_cards, split_card, write_card, ku_id, STATUS_RANK,
                            load_claim_reviews, load_evidence_rows, load_review_yml, ok, bad)

def derive():
    claims = load_claim_reviews()
    evrows = {r["evidence_id"]: r for r in load_evidence_rows()}
    reviews = load_review_yml()
    by_ku = {}
    for c in claims:
        by_ku.setdefault(c.get("ku_id"), []).append(c)
    out = {}
    for p in iter_cards():
        ku = ku_id(p)
        cs = by_ku.get(ku, [])
        if not cs:
            out[ku] = ("unverified", "low", "no claim reviews")
            continue
        states = []
        for c in cs:
            if c.get("outcome") != "supported":
                states.append("unverified"); continue
            groups = set()
            for sr in c.get("source_reviews", []):
                if sr.get("verdict") != "supported":
                    continue
                eid = sr.get("evidence_id")
                ev = evrows.get(eid)
                if ev:
                    groups.add(ev.get("independence_group"))
                else:
                    groups.add(sr.get("independence_group", "unknown"))
            states.append("partially_verified" if len(groups) >= 2 else "source_backed")
        status = min(states, key=lambda s: STATUS_RANK.get(s, 0))
        if "unverified" in states:
            conf = "low"
        elif all(STATUS_RANK.get(s,0) >= 2 for s in states):
            conf = "high"
        else:
            conf = "medium"
        out[ku] = (status, conf, "%d claims" % len(cs))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fix", action="store_true", help="write derived values back")
    ap.add_argument("--check", action="store_true", help="nonzero if drift")
    a = ap.parse_args()
    derived = derive()
    drift = 0
    for p in iter_cards():
        ku = ku_id(p)
        st, cf, note = derived[ku]
        meta, body = split_card(p)
        cur_st = meta.get("evidence_status")
        cur_cf = meta.get("confidence")
        if cur_st != st or cur_cf != cf:
            drift += 1
            print("DRIFT %s: (%s,%s) -> (%s,%s) [%s]" % (ku, cur_st, cur_cf, st, cf, note))
        if a.fix and (cur_st != st or cur_cf != cf):
            meta["evidence_status"], meta["confidence"] = st, cf
            write_card(p, meta, body)
    print("status: %d cards, %d drift" % (len(derived), drift))
    if a.check and drift:
        bad("derived status drift")
        return 1
    ok("status derived" if not drift else "status reported")
    return 0

if __name__ == "__main__":
    sys.exit(main())
