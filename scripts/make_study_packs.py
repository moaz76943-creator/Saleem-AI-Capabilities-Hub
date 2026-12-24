#!/usr/bin/env python3
"""Study packs per domain for critique models/agents: public GitHub links only, no private data."""
import json,pathlib,re
root=pathlib.Path(__file__).resolve().parent.parent
caps=json.loads((root/'registry/capabilities.json').read_text())['capabilities']
outdir=root/'documentation/study-packs'; outdir.mkdir(parents=True,exist_ok=True)
domains=sorted({d for c in caps for d in c['domains']})
index=['# حزم دراسة الأقسام للنماذج النقدية والوكلاء','روابط عامة فقط، بلا بيانات خاصة/أسرار/حسابات. تُرسل بعد استشارات Neon 18-20، Neon High + بحث، حساب الاستشارات المخصص، بلا تخفيض نموذج.','',
'آلية التحقق والتطبيق: (1) النموذج يدرس ويبحث ويقترح بدائل/إصلاحات بأدلة وروابط؛ (2) Muse يتحقق من المصدر الأصلي والترخيص والأمان؛ (3) محاكاة/اختبار مصغر قبل/بعد بالأرقام؛ (4) يُطبق المثبت فقط ويُرفض الباقي بسبب موثق؛ (5) لا إزالة ممتازة لعدم الاستخدام، والسيئة المثبتة تستبدل.','']
for d in domains:
 items=[c for c in caps if d in c['domains']]
 lines=[f'# حزمة دراسة قسم {d} ({len(items)} قدرة)','',
 'المطلوب من النموذج النقدي: ابحث وادرس الروابط العامة، قارن ببدائل مفتوحة مجانية ممتازة، حدد الأفضل والأضعف ومشاكل كل أداة وترخيصها التجاري، واقترح إصلاحات/إضافات تخدم ريلزاً مليونياً، بأدلة لا مديح. ميّز VERIFIED/DOCUMENTED/UNKNOWN.','',
 '| الأداة | الحالة | درجة اختبارنا | ترخيص | رابط عام |','|---|---|---|---|---|']
 for c in sorted(items,key=lambda x:-(x.get('quality_score') or 0)):
  url=c.get('source_repository') or c.get('official_url') or ''
  if not re.match(r'https://(github\.com|huggingface\.co)/',url): url='— (محلي/غير عام)'
  lines.append(f"| {c['id']} | {c['current_status']} | {c.get('quality_score') or 'بلا درجة'} | {c.get('license','UNKNOWN')} | {url} |")
 (outdir/f'{d}.md').write_text('\n'.join(lines)+'\n')
 index.append(f'- [{d}](study-packs/{d}.md) — {len(items)} قدرة')
(root/'documentation/STUDY_PACKS.md').write_text('\n'.join(index)+'\n')
print('packs',len(domains))
