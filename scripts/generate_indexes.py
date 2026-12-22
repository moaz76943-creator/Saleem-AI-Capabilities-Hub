#!/usr/bin/env python3
"""Generate BEST_*/NEW_DISCOVERIES indexes from registry/capabilities.json (single source of truth)."""
import json, os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json"),encoding="utf-8"))["capabilities"]
def line(c):
    s=c["quality_score"] if c["quality_score"] is not None else "unscored"
    return f"- **{c['id']}** [{c['type']}/{c['current_status']}/{s}] {c['description']} (license: {c['license']}; cost: {c['cost_classification']}; evidence: {c['evidence_level']}; {c['official_url']})"
def render(title,items,note=""):
    items=sorted(items,key=lambda c:(-(c["quality_score"] or 0),c["id"]))
    body="\n".join(line(c) for c in items) or "- لا موارد مسجلة بعد في هذا الفهرس."
    return f"# {title}\n\nمولّد آلياً من `registry/capabilities.json` بـ `scripts/generate_indexes.py` — لا تحرره يدوياً. {note}\n\n{body}\n"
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
 "BEST_FOR_CPU_ONLY.md":("Best for CPU Only",[c for c in caps if c["cost_classification"]=="FREE_OPEN_SOURCE_LOCAL" and c["current_status"]!="REJECTED"]),
 "NEW_DISCOVERIES.md":("New Discoveries",[c for c in caps if c["current_status"] in ("DISCOVERED","UNDER_REVIEW")]),
 "WEEKLY_HIGHLIGHTS.md":("Weekly Highlights",approved),
}
os.makedirs(os.path.join(ROOT,"catalog"),exist_ok=True)
for fn,(title,items) in indexes.items():
    open(os.path.join(ROOT,"catalog",fn),"w",encoding="utf-8").write(render(title,items))
print(f"generated {len(indexes)} indexes from {len(caps)} capabilities")
