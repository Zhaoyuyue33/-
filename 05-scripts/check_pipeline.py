# -*- coding: utf-8 -*-
"""Unified read-only pipeline check. Nonzero must be handled."""
import sys, json
from evidence_utils import (iter_cards, ku_id, split_card, load_evidence_rows, load_relation_reviews,
                            load_claim_reviews, KNOW, STRUCT, UNITS, EVID, ok, bad)
from validate import validate_card
from source_registry import check as reg_check
from status import derive

def main():
    errs = []
    semantic = "--semantic" in sys.argv
    transcription = "--transcription" in sys.argv
    cards = list(iter_cards())
    kus = {ku_id(p) for p in cards}
    for p in cards:
        errs += validate_card(p)
    for e in reg_check():
        errs.append("registry: " + e)
    evs = load_evidence_rows()
    ev_ids = set()
    for e in evs:
        if e["evidence_id"] in ev_ids:
            errs.append("duplicate evidence_id " + e["evidence_id"])
        ev_ids.add(e["evidence_id"])
        if e["ku_id"] not in kus:
            errs.append("evidence %s -> unknown ku %s" % (e["evidence_id"], e["ku_id"]))
        if e["claim_scope"] not in ("entity_identity_only","basic_fact","bibliographic_fact","source_claim","interpretive_claim"):
            errs.append("evidence %s bad claim_scope" % e["evidence_id"])
    claims = load_claim_reviews()
    for c in claims:
        if c.get("ku_id") not in kus:
            errs.append("claim -> unknown ku")
    # derived freshness
    derived = derive()
    for p in cards:
        ku = ku_id(p)
        m, _ = split_card(p)
        st, cf, _ = derived[ku]
        if m.get("evidence_status") != st or m.get("confidence") != cf:
            errs.append("%s: derived status stale (run status.py --fix)" % ku)
    for f in (UNITS/"_index.json", KNOW/"relations.json", KNOW/"graph.json", KNOW/"graph.html", STRUCT/"_index.json"):
        if not f.exists():
            errs.append("derived file missing: " + f.name)
    if semantic:
        for c in claims:
            if c.get("outcome") in ("partial","unsupported","unverifiable"):
                errs.append("semantic: %s outcome %s" % (c.get("claim_id"), c.get("outcome")))
            if not c.get("source_reviews"):
                errs.append("semantic: %s has no source reviews" % c.get("claim_id"))
    if transcription:
        from verify_fullmd import main as vf
        # point at the registered demo source when available
        from evidence_utils import yload, SOURCES
        reg = yload(SOURCES/"registry.yml", {}) or {}
        for sid, cfg in (reg.get("sources") or {}).items():
            if cfg.get("kind") == "text":
                full = cfg.get("path")
                lst = str(full).replace("full.md", "content_list_v2.json")
                base = __import__("pathlib").Path(__file__).resolve().parent.parent
                old_argv = sys.argv
                sys.argv = ["verify_fullmd.py", str(base / full), str(base / lst)]
                try:
                    rc = vf()
                finally:
                    sys.argv = old_argv
                if rc:
                    errs.append("transcription: " + sid)
    for e in errs:
        bad(e)
    print("check_pipeline: %d cards, %d evidence, %d claims, %d errors%s"
          % (len(cards), len(evs), len(claims), len(errs),
             " [--semantic]" if semantic else ""))
    if errs:
        return 1
    ok("mechanical checks passed" + (" + semantic gate" if semantic else ""))
    return 0

if __name__ == "__main__":
    sys.exit(main())
