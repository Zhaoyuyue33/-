# -*- coding: utf-8 -*-
"""Card format validation: metadata, enums, sources, relation domain/range."""
import sys
from evidence_utils import (iter_cards, split_card, ku_id, TYPE_DIRS, STATUS_RANK,
                            parse_relations, ok, bad)
from relation_rules import check_relation

META_REQUIRED = ["title", "name_en", "type", "sources", "created", "updated"]
META_ALLOWED = set(META_REQUIRED + ["aliases","sub_type","status","conflicts",
                                    "evidence_status","confidence","links","location","role"])

def validate_card(path):
    meta, body = split_card(path)
    ku = ku_id(path)
    errs = []
    for k in META_REQUIRED:
        if k not in meta or meta[k] in (None, "", []):
            errs.append("%s: missing required field %s" % (ku, k))
    for k in meta:
        if k not in META_ALLOWED:
            errs.append("%s: illegal metadata field %s" % (ku, k))
    t = meta.get("type")
    if t and t not in TYPE_DIRS:
        errs.append("%s: illegal type %s" % (ku, t))
    parts = ku.split("/")
    folder = parts[1] if parts and parts[0] == "units" else (parts[0] if parts else "")
    if t and TYPE_DIRS.get(t) != folder:
        errs.append("%s: type %s does not match folder %s" % (ku, t, folder))
    for s in meta.get("sources", []) or []:
        if not isinstance(s, dict):
            errs.append("%s: source entry is not a mapping" % ku); continue
        for k in ("citation", "location", "doc_id"):
            if not s.get(k):
                errs.append("%s: source missing %s" % (ku, k))
    for sec in ["描述", "知识主体", "来源语境"]:
        if ("## " + sec) not in body:
            errs.append("%s: missing section %s" % (ku, sec))
    if "## 关系" not in body:
        errs.append("%s: missing section 关系" % ku)
    for es in (meta.get("evidence_status"), meta.get("confidence")):
        if es and es not in STATUS_RANK and es not in ("low","medium","high"):
            errs.append("%s: bad enum value %s" % (ku, es))
    for rel in parse_relations(meta, body):
        e = check_relation(ku, rel)
        if e:
            errs.append("%s: %s" % (ku, e))
    return errs

def main():
    cards = list(iter_cards())
    errs = []
    for p in cards:
        errs += validate_card(p)
    for e in errs:
        bad(e)
    print("validate: %d cards, %d errors" % (len(cards), len(errs)))
    return 1 if errs else 0

if __name__ == "__main__":
    sys.exit(main())
