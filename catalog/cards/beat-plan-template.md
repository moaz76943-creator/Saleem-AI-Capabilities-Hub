# Beat Plan Template (ours) — rank #19 overall

- **ID:** `beat-plan-template` · **Type:** Template · **Status:** TESTED · **Score:** 82
- **Domains:** ready-templates, reels, hooks, simulation · **Evidence:** TESTED · **Last verified:** 2026-12-25
- **What it solves:** قالبنا: خطة نبضات ريلز 25-40ث ومدققها — تغيّر معنى كل ~2.5ث، هوك ≤9 كلمات، كابشن 2-3، ≥6 صور و≥2 رسم متحرك، سؤال حلقة
- **Official source:** templates/ready-templates
- **License:** MIT (ours) · **Commercial rights:** Apache-2.0, commercial use allowed · **Output rights:** Your databases/data are yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python) · **Hardware:** very light
- **Install:** pip pinned (tested 3.39) in venv; removed after test
- **Recommended for:** فحص خطة كل ريلز قبل التوليد/الرندر
- **Avoid when:** بديلاً عن حكم بشري على الجمال والفهم
- **Known limitations:** هيكل فقط: خطة تمر قد تبقى مملة؛ الجمال والفهم حكم بشري; لا يقيس احتفاظاً حقيقياً — يُربط بمحلل نقطة الخروج بعد النشر
- **Alternatives:** primary=python sqlite3 stdlib (current) · secondary=Datasette (not registered) · offline=sqlite3 CLI
- **Fallback:** Stdlib sqlite3 scripts. · **Rollback:** Remove venv; .db files standard SQLite.
- **Test results:** benchmarks/RESULTS-2026-12-24-beat-plan.md: 300 good plans 0 FP; 11 defect types 100/100; benchmarks/RESULTS-2026-12-25-shot-recipe.md: shot-recipe diversity gate (consecutive/distinct<60%/>2 uses/partial declaration) planted old PASS 4/4 monotony -> new FAIL 4/4, varied+legacy PASS · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-24 · **Example:** python3 templates/ready-templates/beat_plan.py --init 32 > plan.json && python3 templates/ready-templates/beat_plan.py plan.json

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
