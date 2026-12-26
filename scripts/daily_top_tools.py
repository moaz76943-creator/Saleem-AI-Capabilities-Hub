#!/usr/bin/env python3
"""Daily top-tools discovery: GitHub Search API (no key, ~10 req/min limit).
Topics serving million-Reel mindset; dedupe vs registry AND within the run;
hard gates before listing: unclear license (NOASSERTION/UNKNOWN) is not
"exceptional", paid/non-commercial marketing and voice-cloning/face-swap
descriptions are dropped (owner rules: truly free, commercial-clear, no
cloned voices). Writes catalog/DAILY_TOP.md with only exceptional new
candidates (or 'nothing') plus dropped-noise counts. No final score
without test; simulation tests before adoption.
Usage: python3 scripts/daily_top_tools.py"""
import datetime, json, os, urllib.parse, urllib.request
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOPICS=["video-editing","text-to-speech","arabic-nlp","motion-graphics","speech-recognition"]
BAD=["paid","premium","saas","api-key required","non-commercial","noncommercial","cc-by-nc",
     "voice cloning","face swap","clone any viral",
     # 2026-12-25 planted: music-generator and BYOK paid-key tools passed
     # as exceptional (brag/openmotion precedents: music banned, BYOK paid
     # funnel is not truly free in our use). Phrases, not bare "music":
     # music *analysis* (detect-and-reject) still passes.
     "background music","music generator","music generation","soundtrack",
     "bgm","byok","bring your own","api key",
     # 2026-12-26 planted: research/personal-use-only and free-trial/
     # subscription funnels passed as exceptional (owner: truly free in
     # our use, no trial/subscription ever).
     "research only","personal use only","free trial","subscription",
     "freemium",
     # 2026-12-26 planted: watermarked-export, credit-card-required,
     # waitlist/closed-beta and proprietary/all-rights-reserved tools
     # passed as exceptional (owner: no watermark, no card, truly free
     # now). Phrases, not bare "watermark": "no watermark" still passes.
     "watermarked","a watermark","with watermark","credit card",
     "waitlist","closed beta","proprietary","all rights reserved",
     # 2026-12-26 planted: deepfake, voice-clone (singular, not
     # "voice cloning"), faceswap (no space) and female-voice tools
     # passed as exceptional (owner: no cloned voices/faces, no women
     # in image or voice). Bare "deepfake" also drops detectors —
     # acceptable, a detector serves none of the five capabilities.
     "deepfake","voice clone","clone voice","clone voices",
     "clone any voice","faceswap","female voice","undress",
     # 2026-12-26 planted: personal/academic/research/evaluation-only
     # and upgrade-to-Pro funnels passed as exceptional despite MIT
     # SPDX (5/5 noise). Phrases, so a clean commercial tool passes.
     "free for personal use","academic use only","research purposes",
     "evaluation only","upgrade to pro"]
UNCLEAR_LICENSE={"NOASSERTION","UNKNOWN",""}
def _norm(s):
    # 2026-12-26 planted: desc hyphens were spaced but BAD phrases kept
    # theirs, so "non-commercial"/"cc-by-nc" could never match (3/4 noise
    # passed); underscores ("non_commercial") also slipped. Normalize
    # BOTH sides the same way.
    return " ".join((s or "").lower().replace("-"," ").replace("_"," ").split())
BAD_NORM=[_norm(b) for b in BAD]
def load_documented_no_add(root=ROOT):
    """Repos already evaluated/documented no-add (registry/discovery_seen.json).
    2026-12-25 defect: unsloth/Graphite/FunASR/openmotion, documented no-add
    on 2026-12-23, were re-listed as 'exceptional new' because dedupe only
    checked registry entries, never the documented rejections."""
    path=os.path.join(root,"registry","discovery_seen.json")
    if not os.path.exists(path): return frozenset()
    data=json.load(open(path,encoding="utf-8"))
    return frozenset(e["repo"].lower() for e in data.get("documented_no_add",[]))
def filter_candidates(items_by_topic, known_urls, known_ids, documented_no_add=frozenset(), today=None):
    """Pure gate, replayable in tests. items_by_topic: [(topic, repo_dict)].
    Returns (kept, dropped) where dropped counts each noise reason.
    2026-12-23 defect: same repo listed twice (two topics), NOASSERTION
    licenses and a voice-cloning tool presented as exceptional."""
    kept=[]; seen=set(); dropped={"duplicate":0,"known":0,"bad_keyword":0,"unclear_license":0,"documented_no_add":0,"fork":0,"archived":0,"stale":0}
    for topic,r in items_by_topic:
        name=r["full_name"]
        if name.lower() in seen: dropped["duplicate"]+=1; continue
        seen.add(name.lower())
        if name.lower() in documented_no_add:
            dropped["documented_no_add"]+=1; continue
        if r["html_url"].lower().rstrip("/") in known_urls or r["name"].lower() in known_ids:
            dropped["known"]+=1; continue
        # 2026-12-25: a fork of a known tool and a voice-cloning repo whose
        # description was clean (cloning only in topics) both passed as
        # "exceptional new" in a planted sample (2/2 noise).
        if r.get("fork"): dropped["fork"]+=1; continue
        # 2026-12-25 planted: archived and 2021-stale repos passed the pure
        # gate (live query filters them, replayed/other-source items did not)
        if r.get("archived"): dropped["archived"]+=1; continue
        if today and r.get("pushed_at","")[:10] < (today-datetime.timedelta(days=365)).isoformat():
            dropped["stale"]+=1; continue
        desc=_norm((r.get("description") or "")+" "+r["name"]+" "
              +" ".join(r.get("topics") or []))
        if any(b in desc for b in BAD_NORM): dropped["bad_keyword"]+=1; continue
        lic=(r.get("license") or {}).get("spdx_id") or "UNKNOWN"
        # 2026-12-26 planted: a CC-BY-NC-4.0 repo passed as exceptional —
        # SPDX non-commercial is clear, just banned by owner gate; a
        # LicenseRef-* is unclear. Neither is "exceptional new".
        if "-NC" in lic.upper(): dropped["bad_keyword"]+=1; continue
        # 2026-12-26 planted: source-available licenses (BUSL/SSPL/
        # Elastic/PolyForm) and CC-BY-ND passed as exceptional — clear
        # licenses, but not free/commercial/derivative in our use.
        if lic.upper().startswith(("BUSL","SSPL","ELASTIC","POLYFORM")) or "-ND" in lic.upper():
            dropped["bad_keyword"]+=1; continue
        if lic in UNCLEAR_LICENSE or lic.startswith("LicenseRef"):
            dropped["unclear_license"]+=1; continue
        kept.append({"topic":topic,"name":name,"stars":r["stargazers_count"],
                     "license":lic,"pushed":r["pushed_at"][:10],"url":r["html_url"],
                     "desc":(r.get("description") or "")[:140]})
    kept.sort(key=lambda x:-x["stars"])
    return kept,dropped
def main():
    caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json"),encoding="utf-8"))["capabilities"]
    # official_url too: 11 entries carry the GitHub URL only there, so a
    # source_repository-only known set re-lists them as new.
    known={ (c.get(k) or "").lower().rstrip("/") for c in caps
            for k in ("source_repository","official_url")} - {""}
    known_ids={c["id"] for c in caps}
    since=(datetime.date.today()-datetime.timedelta(days=365)).isoformat()
    items=[]; errors=[]
    for topic in TOPICS:
        q=urllib.parse.quote(f"topic:{topic} stars:>2000 pushed:>{since} archived:false")
        url=f"https://api.github.com/search/repositories?q={q}&sort=stars&order=desc&per_page=5"
        req=urllib.request.Request(url,headers={"Accept":"application/vnd.github+json","User-Agent":"Saleem-AI-Capabilities-Hub"})
        try:
            data=json.load(urllib.request.urlopen(req,timeout=30))
        except Exception as e:
            errors.append({"topic":topic,"error":str(e)[:200]}); continue
        items += [(topic,r) for r in data.get("items",[])]
    found,dropped=filter_candidates(items,known,known_ids,load_documented_no_add(),today=datetime.date.today())
    lines=[f"# Daily Top Tools — {datetime.date.today().isoformat()}","",
           "Exceptional new candidates only; stars=discovery signal, no score/adoption without simulation test + license/security gates.",""]
    if not found:
        lines.append("لا جديد يستحق اليوم / Nothing exceptional new today.")
    for f in found:
        lines.append(f"- [{f['name']}]({f['url']}) ★{f['stars']} {f['license']} pushed {f['pushed']} [{f['topic']}] — {f['desc']}")
    for e in errors:
        lines.append(f"- ⚠ {e['topic']}: {e['error']} (API limit without key ~10/min)")
    lines.append(f"\nFiltered noise: {dropped} (duplicate/known/bad-keyword/unclear-license/documented-no-add/fork/archived/stale).")
    out=os.path.join(ROOT,"catalog","DAILY_TOP.md")
    open(out,"w",encoding="utf-8").write("\n".join(lines)+"\n")
    print("\n".join(lines))
if __name__=="__main__": main()
