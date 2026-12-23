#!/usr/bin/env python3
"""Daily top-tools discovery: GitHub Search API (no key, ~10 req/min limit).
Topics serving million-Reel mindset; dedupe vs registry; filters paid/
non-commercial/marketing keywords; writes catalog/DAILY_TOP.md with only
exceptional new candidates (or 'nothing'). No final score without test;
simulation tests before adoption. Usage: python3 scripts/daily_top_tools.py"""
import datetime, json, os, urllib.parse, urllib.request
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPICS=["video-editing","text-to-speech","arabic-nlp","motion-graphics","speech-recognition"]
BAD=["paid","premium","saas","api-key required","non-commercial","cc-by-nc"]
def main():
    caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json"),encoding="utf-8"))["capabilities"]
    known={ (c.get("source_repository") or "").lower().rstrip("/") for c in caps}
    known_ids={c["id"] for c in caps}
    since=(datetime.date.today()-datetime.timedelta(days=365)).isoformat()
    found=[]
    for topic in TOPICS:
        q=urllib.parse.quote(f"topic:{topic} stars:>2000 pushed:>{since} archived:false")
        url=f"https://api.github.com/search/repositories?q={q}&sort=stars&order=desc&per_page=5"
        req=urllib.request.Request(url,headers={"Accept":"application/vnd.github+json","User-Agent":"Saleem-AI-Capabilities-Hub"})
        try:
            data=json.load(urllib.request.urlopen(req,timeout=30))
        except Exception as e:
            found.append({"topic":topic,"error":str(e)[:200]}); continue
        for r in data.get("items",[]):
            desc=(r.get("description") or "").lower()
            if r["html_url"].lower() in known or r["name"].lower() in known_ids: continue
            if any(b in desc for b in BAD): continue
            lic=(r.get("license") or {}).get("spdx_id") or "UNKNOWN"
            found.append({"topic":topic,"name":r["full_name"],"stars":r["stargazers_count"],
                          "license":lic,"pushed":r["pushed_at"][:10],"url":r["html_url"],
                          "desc":(r.get("description") or "")[:140]})
    found.sort(key=lambda x:-x.get("stars",0))
    lines=[f"# Daily Top Tools — {datetime.date.today().isoformat()}","",
           "Exceptional new candidates only; stars=discovery signal, no score/adoption without simulation test + license/security gates.",""]
    if not [f for f in found if "name" in f]:
        lines.append("لا جديد يستحق اليوم / Nothing exceptional new today.")
    for f in found:
        if "error" in f: lines.append(f"- ⚠ {f['topic']}: {f['error']} (API limit without key ~10/min)")
        else: lines.append(f"- [{f['name']}]({f['url']}) ★{f['stars']} {f['license']} pushed {f['pushed']} [{f['topic']}] — {f['desc']}")
    out=os.path.join(ROOT,"catalog","DAILY_TOP.md")
    open(out,"w",encoding="utf-8").write("\n".join(lines)+"\n")
    print("\n".join(lines))
if __name__=="__main__": main()
