# -*- coding: utf-8 -*-
"""Fetch Wikipedia full text + Wikidata claims. Offline-safe: records intent, never fabricates."""
import sys, json
from urllib.request import urlopen, Request
from evidence_utils import KNOW, yload, SOURCES

API = "https://en.wikipedia.org/w/api.php"

def fetch(title):
    url = API + "?action=query&prop=extracts&explaintext=1&format=json&titles=" + title.replace(" ", "%20")
    req = Request(url, headers={"User-Agent": "KDS-fetch/1.0 (research)"})
    with urlopen(req, timeout=20) as r:
        d = json.load(r)
    for page in d.get("query", {}).get("pages", {}).values():
        return page.get("extract", "")
    return ""

def main():
    reg = yload(SOURCES / "registry.yml", {}) or {}
    targets = reg.get("external_targets", [])
    if not targets:
        print("fetch_wiki_full: no external_targets configured; nothing to do")
        return 0
    out = KNOW / "external" / "wikipedia" / "_fetched.json"
    data = {}
    for t in targets:
        try:
            data[t] = fetch(t)
            print("fetched " + t)
        except Exception as e:
            print("SKIP %s: %s" % (t, e))
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return 0

if __name__ == "__main__":
    sys.exit(main())
