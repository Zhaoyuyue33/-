# -*- coding: utf-8 -*-
"""Register S1/S2 local text locations into evidence source_span (dry-run default)."""
import sys, re
from evidence_utils import load_evidence_rows, EVID

def main():
    rows = load_evidence_rows()
    todo = [r for r in rows if r.get("source_span") in ("", "—", "待补")]
    write = "--write" in sys.argv
    print("migrate_s1_evidence: %d rows, %d spans to register%s"
          % (len(rows), len(todo), " (write)" if write else " (dry-run)"))
    for r in todo:
        print("  %s | %s" % (r["evidence_id"], r["field"]))
    return 0

if __name__ == "__main__":
    sys.exit(main())
