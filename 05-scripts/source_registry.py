# -*- coding: utf-8 -*-
"""Load and validate 02-sources/registry.yml (mechanical only)."""
import sys
from evidence_utils import ROOT, SOURCES, yload

def load_registry():
    return yload(SOURCES / "registry.yml", {}) or {}

def check():
    r = load_registry()
    srcs = r.get("sources", {})
    errs = []
    if not srcs:
        errs.append("registry.yml has no sources")
    seen = set()
    for sid, cfg in srcs.items():
        if sid in seen:
            errs.append("duplicate source_id: " + sid)
        seen.add(sid)
        for k in ("kind", "path", "work_id", "independence_group"):
            if k not in cfg:
                errs.append("%s: missing %s" % (sid, k))
        if cfg.get("kind") == "text":
            p = ROOT / cfg.get("path", "")
            if not p.exists():
                errs.append("%s: path not found: %s" % (sid, cfg.get("path")))
    return errs

if __name__ == "__main__":
    e = check()
    for x in e:
        print("FAIL " + x)
    print("registry: %d sources, %d errors" % (len(load_registry().get("sources", {})), len(e)))
    sys.exit(1 if e else 0)
