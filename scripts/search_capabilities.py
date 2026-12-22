#!/usr/bin/env python3
"""Lightweight search over registry/capabilities.json. Prints compact summaries only."""
import argparse, json, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ap=argparse.ArgumentParser(); ap.add_argument("--query",default=""); ap.add_argument("--domain")
ap.add_argument("--type"); ap.add_argument("--status"); ap.add_argument("--min-score",type=float)
a=ap.parse_args()
caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json"),encoding="utf-8"))["capabilities"]
hits=[]
for c in caps:
    blob=json.dumps(c,ensure_ascii=False).lower()
    if a.query and a.query.lower() not in blob: continue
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
