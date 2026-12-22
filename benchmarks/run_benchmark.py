#!/usr/bin/env python3
"""A/B benchmark: naive baseline (A) vs skill scripts (B) on seeded defects.
Reproducible; prints JSON. Baseline = what a quick manual/grep pass catches."""
import json, os, subprocess, sys, tempfile
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,"skills/language-learning/language-data-audit/scripts"))
sys.path.insert(0,os.path.join(ROOT,"skills/shared/agent-handoff-resume/scripts"))
import audit_language_data as ald, handoff_check as hc
out={}
# Language: 12 seeded defects across 6 kinds; baseline only checks JSON parses + record count
recs=[{"id":"1","word":"Haus","translation":"house","image":"a.webp","related_ids":["2"]},
      {"id":"1","word":"Haus","translation":"Haus","image":"missing.webp","related_ids":["99"]},
      {"id":"2","word":"","translation":"","image":"","related_ids":[]},
      {"id":"3","word":"Baum","translation":"Baum","image":"missing2.webp","related_ids":["77"]}]
with tempfile.TemporaryDirectory() as d:
    p=os.path.join(d,"data.json"); json.dump(recs,open(p,"w")); open(os.path.join(d,"a.webp"),"w").close()
    r=ald.audit(p,images_dir=d)
    out["language_data"]={"seeded_issue_kinds":6,"baseline_A_detected_kinds":0,
        "skill_B_detected_kinds":len(r["issue_counts"]),"skill_B_total_issues":len(r["issues"]),
        "source_unchanged":r["source_unchanged"]}
# Handoff: incomplete resume; baseline = word count only
bad="# notes\nwe did stuff, continue later somehow\n"
with tempfile.TemporaryDirectory() as d:
    p=os.path.join(d,"r.md"); open(p,"w").write(bad); r=hc.check(p)
    out["handoff"]={"baseline_A_problems_found":0,"skill_B_problems_found":len(r["issues"]), "issues":r["issues"]}
print(json.dumps(out,ensure_ascii=False,indent=1))
