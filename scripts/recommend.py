#!/usr/bin/env python3
"""Lightweight local capability recommender: problem text (AR/EN) + constraints ->
ranked options with reasons, weaknesses, alternatives, verification, rollback.
Rules/filters only; no heavy models. Usage:
  python3 scripts/recommend.py "ريلز ثابت ممل" --offline --platform MUSE
  python3 scripts/recommend.py "audit language dataset" --free-only --cpu-only"""
import argparse, json, os, re, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYWORDS={
 "reels":["ريلز","فيديو","reel","video","hook","هوك","حركة","motion","animation","أنيميشن","مشهد","scene"],
 "subtitles":["ترجمة عربية","ترجمة الفيديو","ترجمة للفيديو","subtitle","srt","libass"],
 "audio":["صوت","نطق","voice","tts","audio","ترجمة صوتية","subtitle","تشكيل"],
 "language-learning":["لغة","لغات","language","dataset","بيانات","ترجمة","vocabulary","مفردات"],
 "applications":["تطبيق","app","android","أندرويد","ui","واجهة"],
 "images":["webp","svg","overlay","تصغير","صورة","صور","image","design","تصميم"],
 "marketing":["إعلان","تسويق","ads","marketing","حملة"],
 "monetization":["دخل","ربح","income","monetization","بيع"],
 "research":["بحث","research","تحقق","verify","مصادر"],
 "productivity":["استئناف","تسليم","handoff","resume","ذاكرة","memory","توكن","token","سياق"],
 "automation":["أتمتة","automation","workflow","مسار"],
 "engineering":["كود","code","اختبار","test","أداء","performance"]}
def main():
    ap=argparse.ArgumentParser();ap.add_argument("problem")
    ap.add_argument("--platform");ap.add_argument("--offline",action="store_true")
    ap.add_argument("--free-only",action="store_true",default=True)
    ap.add_argument("--cpu-only",action="store_true");ap.add_argument("--top",type=int,default=5)
    a=ap.parse_args()
    caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json"),encoding="utf-8"))["capabilities"]
    text=a.problem.lower()
    domains={d for d,kws in KEYWORDS.items() if any(k in text for k in kws)}
    scored=[]
    for c in caps:
        if c["current_status"] in ("REJECTED","QUARANTINED","DEPRECATED"): continue
        if a.free_only and c["cost_classification"] in ("PAID","TRIAL_ONLY","UNKNOWN"): continue
        if a.cpu_only and c.get("cpu_only_supported") is not True: continue
        if a.platform and a.platform not in c["supported_platforms"]: continue
        if a.offline and c["cost_classification"] not in ("FREE_OPEN_SOURCE_LOCAL","FREE_PROPRIETARY"): continue
        match=len(domains & set(c["domains"]))
        kw=sum(1 for w in set(re.findall(r"[\w\u0600-\u06FF]+",text)) if len(w)>3 and w in set(re.findall(r"[\w\u0600-\u06FF]+",(c["description"]+" "+c["id"]+" "+" ".join((c.get("domain_notes") or {}).values())).lower())))
        score=(c["quality_score"] or 40)+match*15+kw*3+(10 if c["current_status"] in ("APPROVED","RECOMMENDED") else 0)
        if c["id"].lower() == text.strip(): score+=100
        if "subtitles" in domains and "subtitles" in c["domains"]: score+=40
        if "audio" in domains and c["type"] not in ("AI Model","Tool"): score-=30
        if "audio" in domains and "audio" not in c["domains"]: score-=20
        if "audio" in domains and "audio" in c["domains"] and c["type"]=="AI Model": score+=40
        if match==0 and kw==0 and c["id"].lower()!=text.strip(): continue
        scored.append((score,c,match))
    scored.sort(key=lambda x:-x[0])
    if not scored: print("No matching capability. Record this gap; do not force a weak tool.");return 0
    print(f"Problem: {a.problem} | matched domains: {sorted(domains) or 'none (keyword only)'}")
    for i,(score,c,match) in enumerate(scored[:a.top],1):
        print(f"\n{i}. {c['id']} [{c['type']}/{c['current_status']}/score={c['quality_score']}] rank={score}")
        print(f"   Why: domain match={match}, evidence={c['evidence_level']}, cost={c['cost_classification']}, license={c['license']}")
        print(f"   Run: {c['installation_method']}")
        print(f"   Weaknesses: {'; '.join(c['known_limitations']) or 'none recorded'}")
        print(f"   Alternatives: primary={c['primary_alternative']} secondary={c['secondary_alternative']} offline={c['offline_alternative']}")
        print(f"   Verify: {c['test_results']} | Rollback: {c['rollback_instructions']}")
        print(f"   Card: catalog/cards/{c['id']}.md")
    return 0
if __name__=="__main__": sys.exit(main())
