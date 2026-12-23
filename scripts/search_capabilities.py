#!/usr/bin/env python3
"""Word-boundary search over registry/capabilities.json.
Fix 2026-12-23: substring search matched "voice" inside "invoiceplane".
Now query tokens must equal whole tokens (hyphen/underscore split) in
id/name/description/domains/category/domain_notes. Arabic tokens match whole."""
import argparse, json, os, re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tokens(text):
    return set(re.findall(r"[\w\u0600-\u06FF]+", str(text).lower()))
def cap_tokens(c):
    parts=[c["id"],c["name"],c["description"],c.get("category","")," ".join(c.get("domains",[]))]
    parts+=list((c.get("domain_notes") or {}).values())
    out=set()
    for p in parts: out|=tokens(p)
    return out
def matches(c,query):
    q=tokens(query)
    return q.issubset(cap_tokens(c)) if q else True
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--query",default=""); ap.add_argument("--domain")
    ap.add_argument("--type"); ap.add_argument("--status"); ap.add_argument("--min-score",type=float)
    a=ap.parse_args()
    caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json"),encoding="utf-8"))["capabilities"]
    hits=[]
    for c in caps:
        if a.query and not matches(c,a.query): continue
        if a.domain and a.domain not in c.get("domains",[]): continue
        if a.type and c["type"].lower()!=a.type.lower(): continue
        if a.status and c["current_status"]!=a.status: continue
        if a.min_score is not None and (c["quality_score"] is None or c["quality_score"]<a.min_score): continue
        hits.append(c)
    for c in hits:
        score=c["quality_score"] if c["quality_score"] is not None else "unscored"
        print(f"- {c['id']} [{c['type']}/{c['current_status']}/{score}] {c['description']}")
        print(f"  license={c['license']} cost={c['cost_classification']} evidence={c['evidence_level']} url={c['official_url']}")
        if c["known_limitations"]: print(f"  limits: {'; '.join(c['known_limitations'])}")
    print(f"{len(hits)} result(s) of {len(caps)} registered")
if __name__=="__main__": main()
