# -*- coding: utf-8 -*-
"""Shared read/write helpers. Mechanical only: never decides type or relation."""
import re, json, hashlib
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "01-rules"
SOURCES = ROOT / "02-sources"
KNOW = ROOT / "03-knowledge"
UNITS = KNOW / "units"
EVID = KNOW / "evidence"
STRUCT = KNOW / "structure"
PROC = ROOT / "04-processing"

TYPE_DIRS = {
 "person":"persons","family":"families","institution":"institutions",
 "political_entity":"political-entities","civilization":"civilizations",
 "culture":"cultures","place":"places","building":"buildings","work":"works",
 "publication":"publications","archive":"archives","term":"terms",
 "concept":"concepts","event":"events","procedure":"procedures"}
DIR_TYPES = {v:k for k,v in TYPE_DIRS.items()}
STATUS_RANK = {"unverified":0,"source_backed":1,"partially_verified":2,"externally_verified":3}
EV_COLS = ["evidence_id","ku_id","field","source_id","source_span","original_quote",
           "claim_scope","independence_group","accessed_date"]


def yload(p, default=None):
    p = Path(p)
    if not p.exists():
        return default
    with p.open(encoding="utf-8") as f:
        return yaml.safe_load(f) or default


def ydump(obj, p):
    Path(p).write_text(yaml.safe_dump(obj, allow_unicode=True, sort_keys=False), encoding="utf-8")


def jload(p, default=None):
    p = Path(p)
    if not p.exists():
        return default if default is not None else []
    out = []
    with p.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                out.append(json.loads(line))
    return out


def jdump(rows, p):
    with Path(p).open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def split_card(path):
    """Return (meta dict, body str)."""
    text = Path(path).read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end < 0:
        return {}, text
    meta = yaml.safe_load(text[3:end]) or {}
    return meta, text[end+4:].lstrip("\n")


def write_card(path, meta, body):
    head = yaml.safe_dump(meta, allow_unicode=True, sort_keys=False).rstrip()
    Path(path).write_text("---\n" + head + "\n---\n\n" + body, encoding="utf-8")


def iter_cards():
    for d in TYPE_DIRS.values():
        for p in sorted((UNITS / d).glob("*.md")):
            yield p


def ku_id(path):
    p = Path(path)
    try:
        rel = p.relative_to(UNITS).with_suffix("")
    except ValueError:
        rel = Path(p).stem
    return "units/" + str(rel).replace("\\", "/")


def card_path(kuid):
    return UNITS / (kuid + ".md")


def parse_relations(meta, body):
    """Extract relations from the '## 关系' section. Returns list of dicts."""
    m = re.search(r"^##\s+关系\s*$(.*?)(?=^##\s|\Z)", body, re.M | re.S)
    if not m:
        return []
    out = []
    for line in m.group(1).splitlines():
        line = line.strip()
        if not line.startswith("- ") or "：[" not in line or "](" not in line:
            continue
        try:
            label = line[2:line.index("：")]
            rest = line[line.index("：") + 1:]
            _name = rest[1:rest.index("]")]
            link = rest[rest.index("](") + 2:rest.index(")")]
            tail = rest[rest.index(")") + 1:].lstrip("。")
        except (ValueError, IndexError):
            continue
        target = re.sub(r"^\.\./", "", link).replace(".md", "")
        if "/" in target:
            parts = target.split("/")
            obj = "units/" + "/".join(parts[-2:])
        else:
            obj = "units/" + target
        out.append({"label": label.strip(), "object": obj, "evidence": tail.strip()})
    return out


def load_predicates():
    d = yload(RULES / "predicates.yml", {}) or {}
    return d.get("predicates", {}), set(d.get("forbidden", []))


def label_to_predicate(label, preds):
    for k, v in preds.items():
        if v.get("label") == label or k == label:
            return k
    return None


def load_evidence_rows():
    rows = []
    for p in sorted(EVID.glob("*/*.md")):
        for line in p.read_text(encoding="utf-8").splitlines():
            if not line.strip().startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) != len(EV_COLS):
                continue
            if cells[0] in ("evidence_id", "---") or set(cells[0]) <= {"-", ":"}:
                continue
            rows.append(dict(zip(EV_COLS, cells)))
    return rows


def load_relation_reviews():
    return jload(EVID / "_relation_reviews.jsonl", [])


def load_claim_reviews():
    return jload(EVID / "_claim_reviews.jsonl", [])


def load_review_yml():
    return yload(EVID / "_review.yml", {}) or {}


def fingerprint(subject, predicate, obj, evidence=""):
    raw = "|".join([subject, predicate or "", obj, evidence or ""])
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]


def claim_fp(ku, field, claim):
    return "claim-" + hashlib.sha256((ku + "|" + field + "|" + claim).encode("utf-8")).hexdigest()[:16]


def ok(msg):
    print("  OK   " + msg)


def bad(msg):
    print("  FAIL " + msg)
