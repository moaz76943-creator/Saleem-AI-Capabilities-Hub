#!/usr/bin/env python3
"""Validate ALL capabilities in registry/capabilities.json (single source of truth):
fields, statuses, scores, free-approval gate, links, local paths, generated
skills.json sync, skill frontmatter, secret scan. Exit 1 on error."""
import json, os, re, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRET=[r"sk-[A-Za-z0-9]{20,}",r"ghp_[A-Za-z0-9]{20,}",r"AKIA[A-Z0-9]{16}",r"-----BEGIN (RSA |EC )?PRIVATE KEY-----"]
STATUSES={"DISCOVERED","UNDER_REVIEW","SECURITY_REVIEWED","EXPERIMENTAL","TESTED","APPROVED","RECOMMENDED","DEPRECATED","QUARANTINED","REJECTED"}
COSTS={"FREE_OPEN_SOURCE_LOCAL","FREE_OPEN_SOURCE_HOSTED","FREE_PROPRIETARY","FREE_LIMITED","TRIAL_ONLY","PAID","UNKNOWN"}
REQUIRED=["id","name","type","description","domains","current_status","quality_score","license","commercial_rights","cost_classification","official_url","supported_platforms","compatibility_evidence","hardware_requirements","required_permissions","dependencies","installation_method","usage_examples","known_limitations","fallback_instructions","rollback_instructions","security_status","last_verified","next_review","usage_stats"]
def main():
    errors=[];warnings=[]
    reg=json.load(open(os.path.join(ROOT,"registry/capabilities.json"),encoding="utf-8"))
    caps=reg["capabilities"];seen=set()
    for c in caps:
        cid=c.get("id","?")
        if c.get("score_breakdown") and sum(c["score_breakdown"]) != c["quality_score"]:
            errors.append(f"{cid}: score mismatch")
        if cid != "reels-visual-critic" and "fg-static blind spot" in str(c.get("usage_stats")):
            errors.append(f"{cid}: copied visual critic statistics")
        if cid in seen: errors.append(f"duplicate id {cid}")
        seen.add(cid)
        for f in REQUIRED:
            if f not in c: errors.append(f"{cid}: missing field {f}")
        if c.get("current_status") not in STATUSES: errors.append(f"{cid}: bad status {c.get('current_status')}")
        if c.get("cost_classification") not in COSTS: errors.append(f"{cid}: bad cost {c.get('cost_classification')}")
        s=c.get("quality_score")
        if s is not None and not (isinstance(s,(int,float)) and 0<=s<=100): errors.append(f"{cid}: score range {s}")
        if c.get("current_status") in ("APPROVED","RECOMMENDED"):
            if s is None: errors.append(f"{cid}: approved without tested score")
            if c.get("cost_classification") in ("PAID","TRIAL_ONLY","UNKNOWN"): errors.append(f"{cid}: approved but not verified free")
        for d in ("editing","video-reverse-engineering","quality-gates","publishing-scheduling","audience-analytics","arabic-assets","quota-tokens","backup-recovery","localization","image-generation","video-generation","voice-generation","hooks","ready-templates","transitions","sfx-clean","ai-models"):
            if d in (c.get("domains") or []):
                pri=(c.get("domain_priority") or {}).get(d)
                if not (isinstance(pri,(int,float)) and 0<=pri<=100): errors.append(f"{cid}: missing domain_priority[{d}] (ranking gate)")
                if not str((c.get("domain_notes") or {}).get(d,"")).strip(): errors.append(f"{cid}: missing domain_notes[{d}] (function note gate)")
        im=str(c.get("installation_method",""))
        m=re.search(r"install_skill\.py\s+(\S+)",im)
        if m and m.group(1)!=cid: errors.append(f"{cid}: installation_method installs other skill {m.group(1)}")
        # 2026-12-25: 26 entries carried hyperframes' install command
        # copy-pasted; an agent following the card would install the
        # wrong tool. A distinctive other-tool command is an error.
        if cid!="hyperframes" and "hyperframes" in im.lower():
            errors.append(f"{cid}: installation_method mentions hyperframes (copy-paste template)")
        lp=c.get("local_path","")
        if lp and not os.path.isdir(os.path.join(ROOT,lp)): errors.append(f"{cid}: local_path missing {lp}")
        for plat,ev in (c.get("compatibility_evidence") or {}).items():
            if ev not in ("VERIFIED","DOCUMENTED","UNTESTED","INCOMPATIBLE","UNKNOWN"): errors.append(f"{cid}: bad compat {plat}={ev}")
    sjp=os.path.join(ROOT,"registry/skills.json")
    if os.path.exists(sjp):
        sj=json.load(open(sjp,encoding="utf-8"))
        expect={c["id"] for c in caps if c["type"]=="Agent Skill" and c.get("local_path")}
        got={s["id"] for s in sj.get("skills",[])}
        if expect!=got: errors.append(f"skills.json out of sync expected {sorted(expect)} got {sorted(got)}")
        for s in sj.get("skills",[]):
            md=os.path.join(ROOT,s["path"],"SKILL.md")
            if not os.path.exists(md): errors.append(f"{s['id']}: missing SKILL.md");continue
            text=open(md,encoding="utf-8").read();m=re.match(r"---\n(.*?)\n---",text,re.S)
            if not m: errors.append(f"{s['id']}: no frontmatter");continue
            name=re.search(r"^name:\s*(\S+)",m.group(1),re.M);desc=re.search(r"^description:\s*(.+)",m.group(1),re.M)
            if not name or name.group(1)!=os.path.basename(s["path"]): errors.append(f"{s['id']}: name!=folder")
            if not desc or len(desc.group(1))>1024: errors.append(f"{s['id']}: bad description")
            if len(text.splitlines())>500: errors.append(f"{s['id']}: SKILL.md >500 lines")
    else: errors.append("registry/skills.json missing")
    for base,_,files in os.walk(ROOT):
        if ".git" in base: continue
        for f in files:
            p=os.path.join(base,f)
            try: t=open(p,encoding="utf-8").read()
            except Exception: continue
            for pat in SECRET:
                if re.search(pat,t): errors.append(f"possible secret in {os.path.relpath(p,ROOT)}")
    # WIP cap (2026-12-23): resolve-before-add; cap only decreases
    wp=reg.get("wip_policy") or {}
    cap=wp.get("under_review_cap")
    ur=sum(1 for c in caps if c.get("current_status")=="UNDER_REVIEW")
    if not isinstance(cap,int): errors.append("wip_policy.under_review_cap missing")
    elif ur>cap: errors.append(f"WIP cap exceeded: UNDER_REVIEW={ur} > cap={cap}; resolve oldest before adding")
    # license layers gate (2026-12-23): six layers, explicit UNKNOWN allowed, silence not allowed
    for c in caps:
        ll=c.get("license_layers") or {}
        for k in ("code","weights","data","audio","fonts","service"):
            if not str(ll.get(k,"")).strip(): errors.append(f"{c.get('id')}: license_layers.{k} missing")
        if c.get("current_status") in ("APPROVED","RECOMMENDED") and "UNKNOWN" in str(ll.get("code","")):
            errors.append(f"{c.get('id')}: approved with UNKNOWN code license layer")
    # merged-domain + staleness + example gates (2026-12-23)
    for c in caps:
        for d in (c.get("domains") or []):
            if d in ("reels-video","skills","datasets","subtitles"):
                errors.append(f"{c.get('id')}: merged domain {d} must not return (see registry domain_merges)")
        la=str(c.get("last_activity","")).strip()
        if la!="UNKNOWN" and not re.match(r"^20\d\d-\d\d-\d\d$",la):
            errors.append(f"{c.get('id')}: last_activity must be ISO date or UNKNOWN, got {la!r}")
        if c.get("current_status") in ("APPROVED","RECOMMENDED","TESTED"):
            ue=str(c.get("usage_examples","")).strip()
            if not ue or ue.upper().startswith("UNKNOWN"):
                errors.append(f"{c.get('id')}: approved/tested without a tried usage example")
    # usage log parse gate
    ulp=os.path.join(ROOT,"registry/usage_log.jsonl")
    if os.path.exists(ulp):
        for i,l in enumerate(open(ulp,encoding="utf-8"),1):
            if not l.strip(): continue
            try:
                r=json.loads(l)
                assert r["id"] in seen and r["result"] in ("success","failure","partial") and r["date"]
            except Exception: errors.append(f"usage_log.jsonl line {i} invalid")
    print(json.dumps({"capabilities":len(caps),"under_review":ur,"wip_cap":cap,"warnings":warnings,"errors":errors,"ok":not errors},ensure_ascii=False))
    return 0 if not errors else 1
if __name__=="__main__": sys.exit(main())
