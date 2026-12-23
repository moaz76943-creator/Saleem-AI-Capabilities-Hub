#!/usr/bin/env python3
"""Leaderboard from simulation results + tested registry scores. Numbers only, no invented scores."""
import json, collections, pathlib
root=pathlib.Path(__file__).resolve().parent.parent
rows=[json.loads(l) for l in (root/'benchmarks/simulation/results.jsonl').read_text().splitlines() if l.strip()]
caps=json.loads((root/'registry/capabilities.json').read_text())['capabilities']
out=['# لوحة الصدارة بالأرقام','مولّدة بـ scripts/leaderboard.py من benchmarks/simulation/results.jsonl والسجل. لا درجة بلا اختبار.','',
f'## محاكاة الريلزات ({len(rows)} تجربة)','| التركيبة | درجة | رندر ث | ذاكرة MB |','|---|---|---|---|']
for r in sorted(rows,key=lambda x:-x['score'])[:10]:
 v=r['variant']; out.append(f"| حركة={v['motion']} مشهد={v['scene_change']} تأخير هوك={v['hook_delay_s']}ث صمت={v['silence_s']}ث | {r['score']} | {r['render_s']} | {r['peak_ram_mb']} |")
fast=min(rows,key=lambda x:x['render_s']); out+=['',f"الأسرع رندراً: {fast['variant']['id']} في {fast['render_s']}ث (درجة {fast['score']}) — السرعة وحدها لا تعني جودة.",'']
out+=['## أفضل مختبر/معتمد بكل قسم (درجة اختبارنا)','| القسم | الأفضل | درجة | الحالة |','|---|---|---|---|']
by=collections.defaultdict(list)
for c in caps:
 if c['current_status'] in ('APPROVED','TESTED') and c.get('quality_score'):
  for d in c['domains']: by[d].append(c)
for d in sorted(by):
 b=max(by[d],key=lambda c:c['quality_score']); out.append(f"| {d} | {b['id']} | {b['quality_score']} | {b['current_status']} |")
out+=['','أقسام بلا مختبر بعد لا تظهر — مرشحوها في domains/*/RANKING.md بلا درجات.']
(root/'catalog/LEADERBOARD.md').write_text('\n'.join(out)+'\n')
print('wrote catalog/LEADERBOARD.md',len(rows),'sim rows,',len(by),'domains with tested')
