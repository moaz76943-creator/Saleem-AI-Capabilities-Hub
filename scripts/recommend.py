#!/usr/bin/env python3
"""Problem-based recommender (AR/EN): problem text -> best capability with
reason, alternative, license and warning. Intent rules first (real problems
we hit), then domain/keyword match, tested score, staleness penalty.
Usage: python3 scripts/recommend.py "قص سكتات من ريلز"
       python3 scripts/recommend.py "صوت عربي تجاري" --top 3"""
import argparse, json, os, re, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,"scripts"))
from staleness import is_stale
# (phrases, domains, preferred ids best-first, warning)
INTENTS=[
 (["قص سكتات","قص السكتات","سكتات","silence","remove silence"],["editing","hooks"],
  ["auto-editor","ffmpeg","silero-vad"],"قص على حدود الكلام لا داخل الجملة؛ تحقق سمعياً."),
 (["صوت عربي تجاري","صوت عربي","tts عربي","arabic voice","arabic tts"],["voice-generation","ai-models"],
  ["silma-tts","habibi-tts","audar-tts","sherpa-onnx"],
  "تجاري داخل تطبيق/خدمة مدفوعة: أوزان مرخصة صراحة فقط؛ UNKNOWN وCC-BY-NC ممنوعان."),
 (["كابشن","كاراوكي","ترجمة عربية للفيديو","subtitle","karaoke","captions"],["editing"],
  ["libass","pysubs2","ffmpeg"],"توقيت من الصوت النهائي؛ افحص التشكيل واتجاه RTL بصرياً."),
 (["تحليل ريلز","ريلز ناجح","هندسة عكسية","reverse engineer","analyze reel"],["video-reverse-engineering"],
  ["pyscenedetect","ffmpeg","reels-visual-critic","yt-dlp","faster-whisper"],
  "تعلم بنيوي فقط؛ لا نسخ محتوى محمي وضمن شروط المنصات."),
 (["هوك","أول ثانيتين","اول ثانيتين","hook","بداية الريلز"],["hooks"],
  ["reels-visual-critic","pyscenedetect","ffmpeg","auto-editor"],
  "الهوك سؤال/رقم/تجربة فوراً؛ حركة بلا معنى لا توقف الإبهام."),
 (["قالب","قوالب جاهزة","template"],["ready-templates"],
  ["hyperframes","opencut","manim","gsap"],"قالب يوقف الإبهام لا هيكل ممل؛ ترخيص القالب نفسه يفحص."),
 (["انتقال","انتقالات","transition"],["transitions"],
  ["ffmpeg","gl-transitions","gsap","motion"],"بلا موسيقى؛ انتقال يخدم المعنى وترخيص كل ملف."),
 (["مؤثرات صوتية","مؤثر صوتي","sfx","sound effect"],["sfx-clean"],
  ["kenney-ui-audio","ffmpeg"],"CC0/تجاري صريح فقط؛ لا موسيقى."),
 (["توليد صورة","توليد صور","image generation","generate image"],["image-generation","ai-models"],
  ["comfyui","flux1-schnell","qwen-image","z-image-turbo"],
  "GPU-class وCPU غير مختبر؛ ترخيص الأوزان منفصل وغير التجاري مرفوض."),
 (["توليد فيديو","video generation","generate video"],["video-generation","ai-models"],
  ["wan22-ti2v-5b","wan21","cogvideox-2b","mochi1"],
  "GPU-class (24GB VRAM للمثال الرسمي)؛ CPU غير مختبر عندنا."),
 (["نموذج لغوي","llm","نموذج ذكاء","ai model"],["ai-models"],
  ["llama-cpp","qwen3-4b"],
  "ترخيص الأوزان منفصل عن المحرك؛ قس CPU/RAM قبل الاعتماد."),
 (["تضمين","embedding","ديدوب","موضوع مكرر","تكرار موضوع","duplicate topic"],["ai-models","research"],
  ["multilingual-e5-small"],
  "علم مراجعة فقط بعتبة 0.89؛ سؤال مختلف عن نفس الشيء قد يسجل كمترادف - لا رفض تلقائي."),
 (["مونتاج","تحرير فيديو","video editing","edit video"],["editing"],
  ["ffmpeg","auto-editor","losslesscut","kdenlive","shotcut"],"ابدأ ffmpeg المختبر؛ المحرر الرسومي للإصلاح اليدوي."),
 (["تفريغ","تحويل صوت لنص","asr","transcribe","whisper"],["ai-models","audio"],
  ["faster-whisper","whisper-cpp","sherpa-onnx","silero-vad"],"VAD أولاً ضد الهلوسة؛ WER عربي يقاس لا يفترض."),
 (["موضوع يشد","بحث موضوع","موضوع ريلز","topic research","trending topic"],["research","top-discovery","hooks"],
  ["yt-dlp","trafilatura","weknora"],"مشاهدات ومدة من بيانات حقيقية؛ أعلى مشاهدات قد يكون خارج الموضوع - صفِّ الصلة."),
 (["احتفاظ","قياس جمهور","نقطة خروج","retention","audience analytics"],["audience-analytics","simulation"],
  ["sqlite-utils","umami","shlink"],"الاحتفاظ الحقيقي من تصدير المنصة فقط؛ المحاكاة لا تدعي جمهوراً."),
 (["مشهد يتغير","تغير معنوي","semantic scene","scene change"],["transitions","reels-critique-repair"],
  ["ffmpeg","gl-transitions","pyscenedetect","gsap"],"تحول يشرح الفكرة كل ثانيتين، لا حركة خلفية."),
 (["محاكاة","simulation","تجربة مصغرة","a/b test"],["simulation"],
  ["ffmpeg","reels-visual-critic","sqlite-utils","transformers"],"عينة موحدة وقياس قبل/بعد؛ إعادة بإعداد صحيح قبل الحكم على الأداة."),
 (["نقد ريلز","إصلاح ريلز","critique","repair reel"],["reels-critique-repair"],
  ["reels-visual-critic","ffmpeg","rea-video","pyscenedetect","auto-editor"],"إصلاح قابل للتنفيذ ثم محاكاة قبل/بعد؛ لا اعتماد بلا تحسن مقاس."),
 (["صانعة ريلز","ريلز فيروسي","viral reel","auto reel","صنع ريلز"],["viral-reels-makers"],
  ["ffmpeg","hyperframes","moneyprinterturbo","openmontage","opencut"],"لا أداة تضمن الفيروسية؛ الحكم بالمحاكاة والاحتفاظ الحقيقي."),
 (["أفضل أدوات","اكتشاف يومي","top tools","daily discovery"],["top-discovery"],
  ["moneyprinterturbo","openmontage","rea-video","yt-dlp"],"نجوم=اكتشاف فقط؛ محاكاة وترخيص وأمان قبل الاعتماد."),
]
KEYWORDS={
 "reels":["ريلز","reel","hook","هوك"],"video":["فيديو","video"],"audio":["صوت","نطق","voice","tts","audio","تشكيل"],
 "language-learning":["لغة","لغات","language","مفردات"],"applications":["تطبيق","app","android","أندرويد"],
 "images":["صورة","صور","image","تصميم","design"],"marketing":["إعلان","تسويق","marketing"],
 "monetization":["دخل","ربح","income","بيع"],"research":["بحث","research","مصادر"],
 "productivity":["استئناف","تسليم","handoff","ذاكرة","توكن"],"engineering":["كود","code","اختبار","test"],
 "editing":["مونتاج","قص"],"hooks":["هوك"],"transitions":["انتقال"],
 "ready-templates":["قالب","قوالب"],"ai-models":["نموذج","نماذج"],"sfx-clean":["مؤثرات"]}
def recommend(problem,top=5,free_only=True,cpu_only=False,offline=False,platform=None):
    caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json"),encoding="utf-8"))["capabilities"]
    text=problem.lower()
    intents=[it for it in INTENTS if any(p in text for p in it[0])]
    domains={d for d,kws in KEYWORDS.items() if any(k in text for k in kws)}
    for _,ds,_,_ in intents: domains|=set(ds)
    pref={}
    for _,_,ids,_ in intents:
        for i,cid in enumerate(ids): pref[cid]=max(pref.get(cid,0),200-i*15)
    words={w for w in re.findall(r"[\w\u0600-\u06FF]+",text) if len(w)>3}
    scored=[]
    for c in caps:
        if c["current_status"] in ("REJECTED","QUARANTINED","DEPRECATED"): continue
        if free_only and c["cost_classification"] in ("PAID","TRIAL_ONLY","UNKNOWN"): continue
        if cpu_only and c.get("cpu_only_supported") is not True: continue
        if platform and platform not in c["supported_platforms"]: continue
        if offline and c["cost_classification"] not in ("FREE_OPEN_SOURCE_LOCAL","FREE_PROPRIETARY"): continue
        match=len(domains & set(c["domains"]))
        hay=set(re.findall(r"[\w\u0600-\u06FF]+",(c["description"]+" "+c["id"]+" "+" ".join((c.get("domain_notes") or {}).values())).lower()))
        kw=len(words & hay)
        if match==0 and kw==0 and c["id"] not in pref: continue
        score=(c["quality_score"] or 40)+match*15+kw*3+pref.get(c["id"],0)
        if c["current_status"] in ("APPROVED","RECOMMENDED"): score+=10
        if is_stale(c): score-=25
        scored.append((score,c,match))
    scored.sort(key=lambda x:(-x[0],x[1]["id"]))
    return scored[:top],domains,[w for *_,w in intents]
def main():
    ap=argparse.ArgumentParser();ap.add_argument("problem")
    ap.add_argument("--platform");ap.add_argument("--offline",action="store_true")
    ap.add_argument("--free-only",action="store_true",default=True)
    ap.add_argument("--cpu-only",action="store_true");ap.add_argument("--top",type=int,default=5)
    a=ap.parse_args()
    scored,domains,warnings=recommend(a.problem,a.top,True,a.cpu_only,a.offline,a.platform)
    if not scored: print("No matching capability. Record this gap; do not force a weak tool.");return 0
    print(f"Problem: {a.problem} | matched domains: {sorted(domains) or 'none (keyword only)'}")
    for w in warnings: print(f"⚠ {w}")
    for i,(score,c,match) in enumerate(scored,1):
        print(f"\n{i}. {c['id']} [{c['type']}/{c['current_status']}/score={c['quality_score']}] rank={score}")
        print(f"   Why: domain match={match}, evidence={c['evidence_level']}, cost={c['cost_classification']}, license={c['license']}")
        print(f"   License layers: {c.get('license_layers')}")
        print(f"   Example: {c.get('usage_examples')}")
        print(f"   Weaknesses: {'; '.join(c['known_limitations']) or 'none recorded'}")
        print(f"   Alternatives: primary={c['primary_alternative']} secondary={c['secondary_alternative']} offline={c['offline_alternative']}")
        print(f"   Verify: {c['test_results']} | Rollback: {c['rollback_instructions']}")
        print(f"   Card: catalog/cards/{c['id']}.md")
    return 0
if __name__=="__main__": sys.exit(main())
