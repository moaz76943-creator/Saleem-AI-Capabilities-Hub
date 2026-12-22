#!/usr/bin/env python3
"""Validate a RESUME.md handoff file: sections, size, next step, secret patterns."""
import argparse, json, re, sys
REQUIRED=["goal","current state","done","decisions","blockers","next step","how to verify","key files"]
SECRET=[r"sk-[A-Za-z0-9]{16,}",r"ghp_[A-Za-z0-9]{16,}",r"AKIA[0-9A-Z]{16}",
        r"-----BEGIN [A-Z ]*PRIVATE KEY-----",r"(?i)(password|api[_-]?key|token)\s*[:=]\s*\S{8,}"]
def check(path):
    text=open(path,encoding="utf-8").read(); low=text.lower(); issues=[]
    for s in REQUIRED:
        if s not in low: issues.append(f"missing_section:{s}")
    est_tokens=round(len(text)/4)
    if est_tokens>2500: issues.append(f"too_long:~{est_tokens}_tokens_over_2500")
    if est_tokens<80: issues.append(f"too_thin:~{est_tokens}_tokens")
    m=re.search(r"next step[^\n]*\n+([^\n#]+)",low)
    if not m or len(m.group(1).strip())<8: issues.append("next_step_empty")
    if not re.search(r"\d{4}-\d{2}-\d{2}",text): issues.append("no_date")
    for pat in SECRET:
        if re.search(pat,text): issues.append("possible_secret_pattern")
    return {"file":path,"estimated_tokens":est_tokens,"issues":issues,"ok":not issues}
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("resume"); a=ap.parse_args()
    r=check(a.resume); print(json.dumps(r,ensure_ascii=False,indent=1))
    sys.exit(0 if r["ok"] else 1)
