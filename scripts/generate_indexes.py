#!/usr/bin/env python3
"""Generate BEST_*/NEW_DISCOVERIES indexes from registry/capabilities.json (single source of truth)."""
import json, os, shutil, sys
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__))))
from staleness import is_stale, stale_label
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json"),encoding="utf-8"))["capabilities"]
def line(c):
    s=c["quality_score"] if c["quality_score"] is not None else "unscored"
    return f"- **{c['id']}** [{c['type']}/{c['current_status']}/{s}] {c['description']} (license: {c['license']}; cost: {c['cost_classification']}; evidence: {c['evidence_level']}; {c['official_url']})"
CRITERION="معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف."
TIER={"APPROVED":0,"RECOMMENDED":0,"TESTED":0,"SECURITY_REVIEWED":1,"EXPERIMENTAL":2,"UNDER_REVIEW":2,"DISCOVERED":2,"DEPRECATED":3,"QUARANTINED":4,"REJECTED":4}
def _prio(c,domain=None):
    dp=c.get("domain_priority") or {}
    return dp.get(domain,50) if domain else (max(dp.values()) if dp else 50)
def _key(c,domain=None):
    t=TIER.get(c["current_status"],2)
    return (t, 1 if is_stale(c) else 0, -(c["quality_score"] or 0) if t==0 else -_prio(c,domain), c["id"])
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
      f"- **Test results:** {c['test_results']} · **Security:** {c['security_status']} · **Next review:** {c['next_review']}\n"
      f"- **Last activity:** {c.get('last_activity','UNKNOWN')}{stale_label(c)} · **Example:** {c.get('usage_examples','UNKNOWN')}\n\n"
      "Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.\n")
    open(os.path.join(ROOT,"catalog","cards",c["id"]+".md"),"w",encoding="utf-8").write(card)
_lines=["# RANKING — كل القدرات مرتبة من الأفضل للأقل\n",CRITERION+"\n"]
for i,c in enumerate(_sorted,1):
    s=c["quality_score"] if c["quality_score"] is not None else "unscored"
    _lines.append(f"{i}. **[{c['name']}](cards/{c['id']}.md)** (`{c['id']}`) [{c['current_status']}/{s}] ترخيص: {_lic(c)} — {_note(c)}{stale_label(c)}{_reason(c)}")
open(os.path.join(ROOT,"catalog","RANKING.md"),"w",encoding="utf-8").write("\n".join(_lines)+"\n")
for d in sorted({x for c in caps for x in c["domains"]}):
    items=sorted([c for c in caps if d in c["domains"]],key=lambda c:_key(c,d))
    body=[f"# Best in {d} — مرتب من الأفضل للأقل\n",CRITERION+"\n"]
    for i,c in enumerate(items,1):
        s=c["quality_score"] if c["quality_score"] is not None else "unscored"
        body.append(f"{i}. **[{c['name']}](../../catalog/cards/{c['id']}.md)** (`{c['id']}`) [{c['current_status']}/{s}] ترخيص: {_lic(c)} — وظيفته هنا: {_note(c,d)}{stale_label(c)}{_reason(c)}")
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

# --- Arabic domain landing pages + stale report + prune merged/orphan domains (2026-12-23) ---
DOMAIN_META={
"reels":("ريلزات","كل ما يخدم الريلز العلمي القصير: إنتاج وفحص ونشر.","ابدأ بالمختبر بدرجة، ولا تعتمد مرشحاً قبل اختبار على ريلز حقيقي."),
"video":("فيديو","معالجة وتجميع وتصيير الفيديو عموماً.","ffmpeg أولاً؛ غيره فقط إن تفوق بمقياس."),
"productivity":("إنتاجية وسياق","تسليم واستئناف وذاكرة وتوفير توكنز.","اختر ما يقلل إعادة الشرح فعلياً."),
"animation":("أنيميشن","حركة بصرية برمجية للمشاهد.","حركة دلالية مرتبطة بالكلمة، لا جسيمات عشوائية."),
"audio":("صوت","معالجة صوت وكشف كلام ومزامنة.","بوابة WER قبل أي اعتماد."),
"research":("بحث","بحث وتحقق واستخراج مصادر.","المصدر الأصلي أولاً، لا تسويق."),
"applications":("تطبيقات","بناء واختبار التطبيقات.","خفيف على CPU ومجاني فعلياً."),
"design":("تصميم","تصميم بصري وبطاقات ومصغرات.","عربي RTL سليم وتباين مقاس."),
"engineering":("هندسة كود","مراجعة واختبار وأداء الكود.","بوابات حتمية صفر توكنز أولاً."),
"language-learning":("تعلم لغات","بيانات ألماني/عربي وتكرار متباعد.","لا IPA ولا محتوى محظور، ومراجعة بشرية."),
"images":("صور","معالجة صور وSVG وخلفيات.","ترخيص الأوزان منفصل عن الكود."),
"voice-generation":("توليد الصوت","أصوات TTS مرتبة حسب اللغة.","تجاري صريح داخل تطبيق؛ UNKNOWN لا يُعتمد تجارياً."),
"quality-gates":("بوابات جودة","فحوص تمنع الخطأ قبل النشر.","Pass/Fail قاتلة قبل أي درجة مركبة."),
"editing":("مونتاج","قص وتجميع وكابشن وخط زمني مفتوح المصدر.","قص سكتات وكابشن عربي أولاً."),
"marketing":("تسويق","تسويق وإعلان وقياس حملات.","لا حسابات مهددة ولا بيانات مدفوعة مقنعة."),
"monetization":("دخل","بيع ومدفوعات وخدمات.","أول دولار قبل أدوات ثقيلة."),
"video-reverse-engineering":("هندسة عكسية للريلزات","تفكيك بنية ريلز ناجح للتعلم فقط.","بنية لا نسخ محتوى، وضمن القانون وشروط المنصات."),
"transitions":("انتقالات","مكتبات انتقالات مرخصة بلا موسيقى.","انتقال يخدم المعنى، لا زخرفة مشتتة."),
"mcp":("MCP ومهارات","خوادم MCP ومهارات وكلاء.","خادمان كحد أقصى وفحص أمان قبل التثبيت."),
"hooks":("الهوك","أدوات وأنماط وفحص أول ثانيتين.","سؤال/رقم/تجربة فوراً، وفحص جمود البداية."),
"video-generation":("توليد فيديو","نماذج توليد فيديو مفتوحة.","ترخيص أوزان منفصل وكلفة GPU موثقة."),
"image-generation":("توليد صور","نماذج توليد صور مفتوحة.","ترخيص أوزان منفصل، لا غير تجاري."),
"shared":("مشترك","مهارات وأدوات مشتركة بين المشاريع.","معتمد مختبر أولاً."),
"ready-templates":("قوالب جاهزة","قوالب ريلز/فيديو/تصميم مفتوحة مرخصة.","قالب يوقف الإبهام لا هيكل ممل."),
"automation":("أتمتة","جدولة ومسارات ومراقبة.","عدم تكرار وقاطع عند الحظر."),
"android":("أندرويد","بناء واختبار أندرويد.","محاكي/جهاز اختبار فقط، لا هاتف المالك."),
"localization":("تعريب وترجمة","مسارد وذاكرة ترجمة وفحص RTL.","عينة ذهبية وعتبات قتل رقمية."),
"language":("لغة ونص","استخراج وتحويل نصوص ومستندات.","عربي RTL مقاس لا مفترض."),
"arabic-voice":("صوت عربي","أدوات نطق وتشكيل عربي.","تشكيل صحيح وبوابة سماع."),
"audience-analytics":("تحليلات جمهور","احتفاظ ومشاهدات وتجارب.","قياس فعلي لا درجات نموذج."),
"arabic-assets":("أصول عربية","خطوط وأيقونات وأصول مرخصة تجارياً.","OFL/MIT/CC0 صريح فقط داخل تطبيق."),
"publishing-scheduling":("نشر وجدولة آمنة","نشر API رسمي ومنع تكرار.","قراءة بعد كتابة، ولا إعادة عند الغموض."),
"quota-tokens":("حصة وتوكنز","إدارة حصص النماذج والبدائل.","لا تخفيض مستوى صامت."),
"backup-recovery":("نسخ احتياطي واسترداد","نسخ واسترداد مجرّب.","استرداد مختبر لا نسخ فقط."),
"ai-models":("نماذج ذكاء اصطناعي","نماذج مجانية موثوقة: LLM ورؤية وصوت وتضمين وترجمة، مرتبة مع النوع والحجم وCPU/GPU وترخيص الكود والأوزان منفصلاً.","أوزان مرخصة تجارياً صراحة داخل تطبيق؛ غير التجاري مرفوض وUNKNOWN بلا اعتماد تجاري؛ CPU مقاس قبل الاعتماد."),
"sfx-clean":("مؤثرات نظيفة","مؤثرات صوتية مرخصة بلا موسيقى.","CC0/تجاري صريح، pop/whoosh/tick فقط."),
}
_domains=sorted({x for c in caps for x in c["domains"]})
for d in _domains:
    items=sorted([c for c in caps if d in c["domains"] and c["current_status"] not in ("REJECTED","QUARANTINED","DEPRECATED")],key=lambda c:_key(c,d))
    ar,desc,choose=DOMAIN_META.get(d,(d,"قسم من أقسام المكتبة.","ابدأ بالمختبر بدرجة."))
    top="\n".join(f"{i}. **[{c['name']}](../../catalog/cards/{c['id']}.md)** [{c['current_status']}/{c['quality_score'] if c['quality_score'] is not None else 'unscored'}] — {_note(c,d)}" for i,c in enumerate(items[:3],1)) or "- لا أدوات نشطة بعد."
    readme=(f"# قسم {ar} (`{d}`)\n\n{desc}\n\nمولّد آلياً من `registry/capabilities.json` — لا تحرره يدوياً.\n\n"
            f"## أفضل 3\n\n{top}\n\n## كيف تختار\n\n{choose} المعتمد/المختبر بدرجة أولاً؛ unscored مرشح غير مختبر ليس توصية. "
            f"تحقق الترخيص بطبقاته (كود/أوزان/بيانات/صوت/خط/خدمة) قبل أي استخدام تجاري أو داخل تطبيق.\n\n"
            f"الترتيب الكامل من الأفضل للأقل مع وظيفة كل أداة: [RANKING.md](RANKING.md)\n")
    os.makedirs(os.path.join(ROOT,"domains",d),exist_ok=True)
    open(os.path.join(ROOT,"domains",d,"README.md"),"w",encoding="utf-8").write(readme)
# prune merged/orphan domain folders (only generated stubs)
_ddir=os.path.join(ROOT,"domains")
for name in sorted(os.listdir(_ddir)):
    p=os.path.join(_ddir,name)
    if os.path.isdir(p) and name not in _domains and set(os.listdir(p))<= {"RANKING.md","README.md"}:
        shutil.rmtree(p); print(f"pruned merged/orphan domain folder: {name}")
_stale=[c for c in caps if is_stale(c)]
_unknown=[c for c in caps if not str(c.get("last_activity","")).strip() or c.get("last_activity")=="UNKNOWN"]
_lines=["# تقرير الخمول — لا تحديث >12 شهراً\n",
"مولّد آلياً. الخاملة ⏳ تنزل آخر طبقتها في كل RANKING. UNKNOWN لا يعني خاملة؛ يعني نشاطاً يحتاج تحققاً بالدورة.\n",
f"## خاملة ({len(_stale)})\n"]
_lines+= [f"- {c['id']} [{c['current_status']}] آخر نشاط {c.get('last_activity')}" for c in _stale] or ["- لا خاملة موثقة حالياً."]
_lines+= [f"\n## نشاط غير موثق UNKNOWN ({len(_unknown)})\n"]+[f"- {c['id']} [{c['current_status']}]" for c in _unknown]
open(os.path.join(ROOT,"catalog","STALE_REPORT.md"),"w",encoding="utf-8").write("\n".join(_lines)+"\n")
print(f"generated {len(_domains)} Arabic domain READMEs; stale={len(_stale)} unknown_activity={len(_unknown)}")
