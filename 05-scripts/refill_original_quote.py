# -*- coding: utf-8 -*-
"""Export candidate quotes for human review. NEVER auto-writes original_quote."""
import sys, json
from pathlib import Path
from evidence_utils import load_evidence_rows

def main():
    rows = load_evidence_rows()
    missing = [r for r in rows if r.get("original_quote") in ("", "—", "待核")]
    out = Path("candidates.json")
    if "--output" in sys.argv:
        i = sys.argv.index("--output")
        if i + 1 < len(sys.argv):
            out = Path(sys.argv[i+1])
    out.write_text(json.dumps(missing, ensure_ascii=False, indent=2), encoding="utf-8")
    print("refill_original_quote: exported %d rows -> %s (human review only)" % (len(missing), out))
    return 0

if __name__ == "__main__":
    sys.exit(main())
