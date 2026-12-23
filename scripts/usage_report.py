#!/usr/bin/env python3
"""Generate catalog/USAGE_REPORT.md from registry/usage_log.jsonl + usage_stats.
Dead candidates = UNDER_REVIEW/DISCOVERED with zero logged real use.
Report only; deletion/archiving needs a documented resolution, never automatic."""
import collections,json,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json")))["capabilities"]
log=[]
p=os.path.join(ROOT,"registry/usage_log.jsonl")
if os.path.exists(p):
    log=[json.loads(l) for l in open(p,encoding="utf-8") if l.strip()]
used=collections.Counter(r["id"] for r in log)
lines=["# Usage Report — استخدام حقيقي موثق\n",
 "مولّد بـ `scripts/usage_report.py` من `registry/usage_log.jsonl`. سجّل الاستخدام الفعلي فقط: `python3 scripts/log_usage.py <id> success|failure|partial [note]`.\n",
 f"سجلات استخدام: {len(log)} · قدرات مستخدمة فعلاً: {len(used)} من {len(caps)}.\n","## مستخدمة فعلاً\n"]
for cid,n in used.most_common():
    last=max(r["date"] for r in log if r["id"]==cid)
    lines.append(f"- `{cid}`: {n} مرة، آخرها {last}")
dead=[c for c in caps if c["current_status"] in ("UNDER_REVIEW","DISCOVERED") and used.get(c["id"],0)==0]
lines+=["\n## مرشحة ميتة (قيد مراجعة بلا استخدام موثق) — للحسم لا الحذف الفوري\n",
 f"العدد: {len(dead)}. كل دورة تحسم أقدمها بدليل (اختبار/اعتماد/حجر/رفض/أرشفة) قبل إضافة جديد.\n"]
for c in sorted(dead,key=lambda c:(c.get("last_verified",""),c["id"])):
    lines.append(f"- `{c['id']}` [{c['current_status']}] آخر تحقق {c.get('last_verified')} — {c['description'][:80]}")
open(os.path.join(ROOT,"catalog/USAGE_REPORT.md"),"w",encoding="utf-8").write("\n".join(lines)+"\n")
print(f"usage records={len(log)} used={len(used)} dead_candidates={len(dead)}")
