#!/usr/bin/env python3
"""Validate registry vs skill folders, SKILL.md frontmatter, and scan for secret patterns."""
import json, os, re, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRET=[r"sk-[A-Za-z0-9]{20,}",r"ghp_[A-Za-z0-9]{20,}",r"AKIA[0-9A-Z]{16}",r"-----BEGIN [A-Z ]*PRIVATE KEY-----"]
def main():
    errors=[]; reg=json.load(open(os.path.join(ROOT,"registry/skills.json"),encoding="utf-8"))
    seen=set()
    for s in reg["skills"]:
        if s["id"] in seen: errors.append(f"duplicate id {s['id']}")
        seen.add(s["id"]); folder=os.path.join(ROOT,s["path"])
        md=os.path.join(folder,"SKILL.md")
        if not os.path.exists(md): errors.append(f"missing {s['path']}/SKILL.md"); continue
        text=open(md,encoding="utf-8").read()
        m=re.match(r"---\n(.*?)\n---",text,re.S)
        if not m: errors.append(f"{s['id']}: no frontmatter"); continue
        fm=m.group(1)
        name=re.search(r"^name:\s*(\S+)",fm,re.M); desc=re.search(r"^description:\s*(.+)",fm,re.M)
        if not name or name.group(1)!=os.path.basename(folder): errors.append(f"{s['id']}: name != folder")
        if not desc or len(desc.group(1))>1024: errors.append(f"{s['id']}: bad description")
        if len(text.splitlines())>500: errors.append(f"{s['id']}: SKILL.md over 500 lines")
    for base,_,files in os.walk(ROOT):
        if ".git" in base: continue
        for f in files:
            p=os.path.join(base,f)
            try: t=open(p,encoding="utf-8").read()
            except Exception: continue
            for pat in SECRET:
                if re.search(pat,t): errors.append(f"possible secret in {os.path.relpath(p,ROOT)}")
    print(json.dumps({"skills":len(reg["skills"]),"errors":errors,"ok":not errors},ensure_ascii=False))
    return 0 if not errors else 1
if __name__=="__main__": sys.exit(main())
