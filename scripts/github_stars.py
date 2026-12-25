#!/usr/bin/env python3
"""Top GitHub stars per domain, repeatable (2026-12-23).
GitHub Search API without a key: GET api.github.com/search/repositories
?q=topic:<t>+stars:>N+pushed:>YYYY-MM-DD&sort=stars&order=desc
Unauthenticated limit ~10 search req/min; one query per cycle is enough.
Stars are a discovery signal only: candidates still pass license/security/
free/weakness gates and stay UNDER_REVIEW unscored until a real test.
Usage: python3 scripts/github_stars.py --domain image-generation [--min-stars 1000] [--days 365]
       python3 scripts/github_stars.py --domain editing --sample-file sample.json  (offline parse test)"""
import argparse,datetime,json,urllib.parse,urllib.request
TOPICS={"3d-motion":["3d-animation","threejs","blender"],"motion-graphics":["motion-graphics","animation"],"design-styles":["design-system","ui-components"],"bots":["telegram-bot","discord-bot"],"agent-skills":["agent-skills","claude-skills"],"image-generation":["text-to-image","image-generation","stable-diffusion"],
"video-generation":["text-to-video","video-generation"],"simulation":["video-analysis","shot-analysis","scene-detection"],"reels-critique-repair":["video-analysis","scene-detection"],"viral-reels-makers":["short-video","video-generation"],"top-discovery":["awesome-list","discovery"],
"editing":["video-editor","video-editing"],"video-reverse-engineering":["video-analysis","scene-detection"],
"quality-gates":["testing","linting"],"publishing-scheduling":["social-media-scheduler"],
"audience-analytics":["web-analytics"],"measurement":["audio-classification","video-analysis"],"arabic-assets":["arabic-font","arabic"],
"quota-tokens":["tokenizer","llm-router"],"backup-recovery":["backup"],
"localization":["i18n","localization"],"captions-rtl":["subtitles","captions"],"voice-generation":["text-to-speech","tts"],"reels":["short-video"],"audio":["text-to-speech","arabic-tts"],
"research":["search-engine"],"engineering":["code-review"],"mcp":["mcp-server"],
"language-learning":["spaced-repetition"],"monetization":["ecommerce"],"marketing":["marketing-automation"],
# 2026-12-23 hooks cycle: bare domain names pollute search (hooks -> React/git
# hooks, 0/15 relevant). Every registry domain gets explicit video/product
# topics so hourly discovery searches the intended field.
"hooks":["video-analysis","scene-detection","thumbnail"],"ready-templates":["video-template","remotion"],
"transitions":["video-transition","glsl-transition"],"sfx-clean":["sound-effects","sfx"],
"ai-models":["local-llm","gguf","text-to-speech"],"arabic-voice":["arabic-tts","text-to-speech"],
"applications":["android"],"android":["android"],"animation":["animation","motion-graphics"],
"automation":["workflow-automation"],"design":["design-tools"],"images":["image-processing"],
"language":["arabic","nlp"],"productivity":["note-taking"],"shared":["agent-skills"],
"video":["video-editing","video-processing"]}
def parse(data):
    out=[]
    for r in data.get("items",[]):
        out.append({"repo":r["full_name"],"stars":r["stargazers_count"],
          "license":(r.get("license") or {}).get("spdx_id") or "UNKNOWN",
          "pushed_at":r.get("pushed_at"),"url":r["html_url"],
          "description":(r.get("description") or "")[:100]})
    best={}
    for x in out:
        if x["repo"] not in best or x["stars"]>best[x["repo"]]["stars"]: best[x["repo"]]=x
    return sorted(best.values(),key=lambda x:-x["stars"])
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--domain",required=True)
    ap.add_argument("--min-stars",type=int,default=1000); ap.add_argument("--days",type=int,default=365)
    ap.add_argument("--top",type=int,default=10); ap.add_argument("--sample-file")
    a=ap.parse_args()
    if a.sample_file:
        data=json.load(open(a.sample_file))
    else:
        topics=TOPICS.get(a.domain,[a.domain])
        since=(datetime.date.today()-datetime.timedelta(days=a.days)).isoformat()
        # 2026-12-23 simulation cycle: only topics[0] was queried, so every
        # extra topic was dead config and "simulation" returned physics/game
        # repos (0/15 relevant). Query every topic, merge, dedupe by repo.
        items={}
        for t in topics:
            q=f"topic:{t} stars:>{a.min_stars} pushed:>{since} archived:false"
            url="https://api.github.com/search/repositories?"+urllib.parse.urlencode(
                {"q":q,"sort":"stars","order":"desc","per_page":a.top})
            req=urllib.request.Request(url,headers={"Accept":"application/vnd.github+json",
                "User-Agent":"Saleem-AI-Capabilities-Hub"})
            with urllib.request.urlopen(req,timeout=30) as r: part=json.load(r)
            for it in part.get("items",[]): items[it["full_name"]]=it
        data={"items":list(items.values())}
    for i,r in enumerate(parse(data)[:a.top],1):
        print(f"{i}. {r['repo']} ★{r['stars']} license={r['license']} pushed={r['pushed_at']} {r['url']} — {r['description']}")
    print("Stars = discovery only. Gate: open-source + truly free + safe + documented weakness; weights license separate; UNDER_REVIEW unscored until tested.")
if __name__=="__main__": main()
