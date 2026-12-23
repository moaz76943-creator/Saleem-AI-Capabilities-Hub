#!/usr/bin/env python3
"""Generate BEST_*/NEW_DISCOVERIES indexes from registry/capabilities.json (single source of truth)."""
import json, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json"),encoding="utf-8"))["capabilities"]
def line(c):
    s=c["quality_score"] if c["quality_score"] is not None else "unscored"
    return f"- **{c['id']}** [{c['type']}/{c['current_status']}/{s}] {c['description']} (license: {c['license']}; cost: {c['cost_classification']}; evidence: {c['evidence_level']}; {c['official_url']})"
CRITERION="معيار الترتيب (دائم): 1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف."
TIER={"APPROVED":0,"RECOMMENDED":0,"TESTED":0,"SECURITY_REVIEWED":1,"EXPERIMENTAL":2,"UNDER_REVIEW":2,"DISCOVERED":2,"DEPRECATED":3,"QUARANTINED":4,"REJECTED":4}
def _prio(c,domain=None):
    dp=c.get("domain_priority") or {}
    return dp.get(domain,50) if domain else (max(dp.values()) if dp else 50)
def _key(c,domain=None):
    t=TIER.get(c["current_status"],2)
    return (t, -(c["quality_score"] or 0) if t==0 else -_prio(c,domain), c["id"])
def _lic(c): return c["license"].split("(")[0].strip()
def _note(c,domain=None): return (c.get("domain_notes") or {}).get(domain) or c["description"]
def _reason(c):
    if c["current_status"] in ("QUARANTINED","REJECTED","DEPRECATED"):
        r="; ".join(c.get("known_limitations") or []) or c.get("security_status","")
        return f" — السبب: {r}" if r else ""
    return ""
def render(title,items,note=""):
    items=sorted(items,key=lambda c:_key(c))
    body="\n".join(line(c) for c in items) or "- لا موارد مسجلة بعد في هذا الفهرس."
    return f"# {title}\n\nمولّد آلياً من `registry/capabilities.json` بـ `scripts/generate_indexes.py` — لا تحرره يدوياً. {CRITERION} {note}\n\n{body}\n"
approved=[c for c in caps if c["current_status"] in ("APPROVED","RECOMMENDED")]
indexes={
 "BEST_TOOLS.md":("Best Tools",[c for c in caps if c["type"]=="Tool"]),
 "BEST_SKILLS.md":("Best Skills",[c for c in caps if c["type"]=="Agent Skill"]),
 "BEST_PLUGINS.md":("Best Plugins",[c for c in caps if c["type"]=="Plugin"]),
 "BEST_MCP_SERVERS.md":("Best MCP Servers",[c for c in caps if c["type"]=="MCP Server"]),
 "BEST_WORKFLOWS.md":("Best Workflows",[c for c in caps if c["type"]=="Workflow"]),
 "BEST_FREE_ALTERNATIVES.md":("Best Free Alternatives",[c for c in caps if c["cost_classification"]=="FREE_OPEN_SOURCE_LOCAL"]),
 "BEST_FOR_REELS.md":("Best for Reels",[c for c in caps if "reels" in c["domains"]]),
 "BEST_FOR_APPLICATIONS.md":("Best for Applications",[c for c in caps if "applications" in c["domains"]]),
 "BEST_FOR_LANGUAGE_LEARNING.md":("Best for Language Learning",[c for c in caps if "language-learning" in c["domains"]]),
 "BEST_FOR_ADVERTISING.md":("Best for Advertising",[c for c in caps if "advertising" in c["domains"] or "marketing" in c["domains"]]),
 "BEST_FOR_MONETIZATION.md":("Best for Monetization",[c for c in caps if "monetization" in c["domains"]]),
 "BEST_FOR_CPU_ONLY.md":("Best for CPU Only",[c for c in caps if c["cost_classification"]=="FREE_OPEN_SOURCE_LOCAL" and c.get("cpu_only_supported") is True and c["current_status"] not in ("REJECTED","QUARANTINED","DEPRECATED")]),
 "NEW_DISCOVERIES.md":("New Discoveries",[c for c in caps if c["current_status"] in ("DISCOVERED","UNDER_REVIEW")]),
 "WEEKLY_HIGHLIGHTS.md":("Weekly Highlights",approved),
}
os.makedirs(os.path.join(ROOT,"catalog"),exist_ok=True)
for fn,(title,items) in indexes.items():
    open(os.path.join(ROOT,"catalog",fn),"w",encoding="utf-8").write(render(title,items))
print(f"generated {len(indexes)} indexes from {len(caps)} capabilities")

# --- cards + rankings (best to least, unscored last) ---
def _rank(c): return _key(c)
_sorted=sorted(caps,key=_rank)
os.makedirs(os.path.join(ROOT,"catalog","cards"),exist_ok=True)
with open(os.path.join(ROOT,"catalog","TINY_INDEX.md"),"w",encoding="utf-8") as out:
    print("# TINY INDEX — فهرس سريع للوكلاء", file=out)
    for c in _sorted:
        score = c["quality_score"] if c["quality_score"] is not None else "unscored"
        print(f"- {c['id']} [{c['type']}/{c['current_status']}/{score}] {','.join(c['domains'])} -> catalog/cards/{c['id']}.md",file=out)
for i,c in enumerate(_sorted,1):
    score=c["quality_score"] if c["quality_score"] is not None else "unscored (not tested yet - no invented score)"
    card=(f"# {c['name']} — rank #{i} overall\n\n"
      f"- **ID:** `{c['id']}` · **Type:** {c['type']} · **Status:** {c['current_status']} · **Score:** {score}\n"
      f"- **Domains:** {', '.join(c['domains'])} · **Evidence:** {c['evidence_level']} · **Last verified:** {c['last_verified']}\n"
      f"- **What it solves:** {c['description']}\n- **Official source:** {c['official_url']}\n"
      f"- **License:** {c['license']} · **Commercial rights:** {c['commercial_rights']} · **Output rights:** {c['output_rights']}\n"
      f"- **License layers:** " + " · ".join(f"{k}={v}" for k,v in (c.get('license_layers') or {}).items()) + "\n"
      f"- **Cost:** {c['cost_classification']} · **Limits:** {c['usage_limits']}\n"
      f"- **Platforms:** {', '.join(c['supported_platforms'])} · **Hardware:** {c['hardware_requirements']}\n"
      f"- **Install:** {c['installation_method']}\n"
      f"- **Recommended for:** {'; '.join(c['recommended_uses']) or 'UNKNOWN'}\n"
      f"- **Avoid when:** {'; '.join(c['when_not_to_use']) or 'UNKNOWN'}\n"
      f"- **Known limitations:** {'; '.join(c['known_limitations']) or 'none recorded'}\n"
      f"- **Alternatives:** primary={c['primary_alternative']} · secondary={c['secondary_alternative']} · offline={c['offline_alternative']}\n"
      f"- **Fallback:** {c['fallback_instructions']} · **Rollback:** {c['rollback_instructions']}\n"
      f"- **Test results:** {c['test_results']} · **Security:** {c['security_status']} · **Next review:** {c['next_review']}\n\n"
      "Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.\n")
    open(os.path.join(ROOT,"catalog","cards",c["id"]+".md"),"w",encoding="utf-8").write(card)
_lines=["# RANKING — كل القدرات مرتبة من الأفضل للأقل\n",CRITERION+"\n"]
for i,c in enumerate(_sorted,1):
    s=c["quality_score"] if c["quality_score"] is not None else "unscored"
    _lines.append(f"{i}. **[{c['name']}](cards/{c['id']}.md)** (`{c['id']}`) [{c['current_status']}/{s}] ترخيص: {_lic(c)} — {_note(c)}{_reason(c)}")
open(os.path.join(ROOT,"catalog","RANKING.md"),"w",encoding="utf-8").write("\n".join(_lines)+"\n")
for d in sorted({x for c in caps for x in c["domains"]}):
    items=sorted([c for c in caps if d in c["domains"]],key=lambda c:_key(c,d))
    body=[f"# Best in {d} — مرتب من الأفضل للأقل\n",CRITERION+"\n"]
    for i,c in enumerate(items,1):
        s=c["quality_score"] if c["quality_score"] is not None else "unscored"
        body.append(f"{i}. **[{c['name']}](../../catalog/cards/{c['id']}.md)** (`{c['id']}`) [{c['current_status']}/{s}] ترخيص: {_lic(c)} — وظيفته هنا: {_note(c,d)}{_reason(c)}")
    os.makedirs(os.path.join(ROOT,"domains",d),exist_ok=True)
    open(os.path.join(ROOT,"domains",d,"RANKING.md"),"w",encoding="utf-8").write("\n".join(body)+"\n")
print(f"generated {len(_sorted)} cards + rankings")

# --- registry/skills.json generated from capabilities.json (single source of truth) ---
_skills=[c for c in caps if c["type"]=="Agent Skill" and c.get("local_path")]
_out={"library":"Saleem-AI-Capabilities-Hub","generated_from":"registry/capabilities.json",
 "note":"GENERATED FILE - do not edit; edit registry/capabilities.json and rerun scripts/generate_indexes.py",
 "skills":[{"id":c["id"],"name":c["id"],"path":c["local_path"],"status":c["current_status"],
   "score":c["quality_score"],"license":c["license"],"description":c["description"],
   "compatibility":c["supported_platforms"],"compatibility_evidence":c.get("compatibility_evidence",{}),
   "dependencies":c["dependencies"],"fallback":c["fallback_instructions"],
   "rollback":c["rollback_instructions"]} for c in _skills]}
open(os.path.join(ROOT,"registry","skills.json"),"w",encoding="utf-8").write(json.dumps(_out,ensure_ascii=False,indent=1)+"\n")
print(f"generated registry/skills.json from capabilities ({len(_skills)} skills)")
