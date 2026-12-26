#!/usr/bin/env python3
"""Copy ONE selected skill to a platform's skills folder. Dry-run by default."""
import argparse, json, os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGETS={"claude":os.path.expanduser("~/.claude/skills"),
 "codex":os.path.expanduser("~/.agents/skills"),
 "antigravity":os.path.expanduser("~/.gemini/config/skills"),
 "gemini-cli":os.path.expanduser("~/.gemini/skills"),
 "muse":os.path.expanduser("~/workspace/custom-skills")}
ap=argparse.ArgumentParser(); ap.add_argument("skill"); ap.add_argument("--platform",choices=TARGETS,required=True)
ap.add_argument("--dry-run",action="store_true",help="default; print only")
ap.add_argument("--apply",action="store_true",help="actually copy (default: dry-run)")
a=ap.parse_args()
reg=json.load(open(os.path.join(ROOT,"registry/skills.json"),encoding="utf-8"))
match=[s for s in reg["skills"] if s["id"]==a.skill]
if not match: sys.exit(f"unknown skill {a.skill}; see registry/skills.json")
caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json"),encoding="utf-8"))["capabilities"]
cap=[c for c in caps if c["id"]==a.skill]
if cap and cap[0]["current_status"] in ("REJECTED","QUARANTINED"):
    sys.exit(f"REFUSED: {a.skill} is {cap[0]['current_status']} - normal install path is blocked. See catalog/cards/{a.skill}.md")
if cap and cap[0]["current_status"] not in ("APPROVED","RECOMMENDED","TESTED"):
    print(f"WARNING: {a.skill} status={cap[0]['current_status']} (not approved/tested) - install only for isolated trial")
src=os.path.join(ROOT,match[0]["path"]); dst=os.path.join(TARGETS[a.platform],a.skill)
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from skill_intake_guard import scan
intake=scan(src)
for w in intake["warnings"]: print(f"INTAKE WARNING: {w}")
if intake["defects"]:
    for d in intake["defects"]: print(f"INTAKE DEFECT: {d}")
    sys.exit("REFUSED: skill intake guard FAIL - nothing copied. Fix or quarantine the skill first.")
print(f"{'COPY' if a.apply else 'DRY-RUN'} {src} -> {dst}")
if a.apply:
    if os.path.exists(dst): sys.exit("target exists; review/rename manually, nothing overwritten")
    shutil.copytree(src,dst); print("installed. Start a new session / reload skills in that platform.")
