# -*- coding: utf-8 -*-
"""Review coverage: every claim/evidence/card has a verdict; no stale fingerprints."""
import sys, json
from evidence_utils import (iter_cards, ku_id, load_claim_reviews, load_evidence_rows,
                            load_review_yml, load_relation_reviews, claim_fp, ok, bad)

def main():
    errs = []
    claims = load_claim_reviews()
    evs = load_evidence_rows()
    rev = load_review_yml()
    rrev = load_relation_reviews()
    kus = {ku_id(p) for p in iter_cards()}
    seen_claim = set()
    for c in claims:
        cid = c.get("claim_id")
        if cid in seen_claim:
            errs.append("duplicate claim_id: " + str(cid))
        seen_claim.add(cid)
        if c.get("ku_id") not in kus:
            errs.append("claim %s references unknown ku" % cid)
        if c.get("outcome") not in ("supported","partial","unsupported","unverifiable","not_a_factual_claim"):
            errs.append("claim %s bad outcome" % cid)
        expect = claim_fp(c.get("ku_id",""), c.get("field",""), c.get("claim",""))
        if cid and cid != expect:
            errs.append("claim %s fingerprint mismatch" % cid)
        if c.get("outcome") == "supported" and not c.get("source_reviews"):
            errs.append("claim %s supported without source reviews" % cid)
    negative = [c for c in claims if c.get("outcome") in ("partial","unsupported","unverifiable")]
    ev_ids = {e["evidence_id"] for e in evs}
    for eid in rev:
        if eid not in ev_ids:
            errs.append("review references unknown evidence: " + str(eid))
    for e in evs:
        if e["evidence_id"] not in rev:
            errs.append("evidence without review: " + e["evidence_id"])
    for r in rrev:
        for k in ("fingerprint","verdict","reviewed","method","reason"):
            if k not in r:
                errs.append("relation review missing %s" % k)
    for e in errs:
        bad(e)
    print("semantic_review: %d claims, %d evidence, %d negative verdicts, %d errors"
          % (len(claims), len(evs), len(negative), len(errs)))
    if negative:
        print("  negative outcomes retained (not deleted):")
        for c in negative:
            print("   - %s: %s" % (c.get("claim_id"), c.get("outcome")))
    if errs:
        return 1
    ok("review coverage complete")
    return 0

if __name__ == "__main__":
    sys.exit(main())
