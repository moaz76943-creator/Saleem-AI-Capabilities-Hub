# Model Card Guard Checker (ours) — rank #36 overall

- **ID:** `model-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** ai-models, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: حارس بطاقة نموذج قبل التنزيل — ترخيص أوزان منفصل/غير تجاري/UNKNOWN، حجم مقابل RAM، GPU مقابل CPU، عربي صريح
- **Official source:** templates/ai-models
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python stdlib) · **Hardware:** very light CPU
- **Install:** none - stdlib script in repo
- **Recommended for:** فحص أي نموذج قبل تنزيله أو اعتماده تجارياً/داخل تطبيق
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** اصطناعي فقط؛ جودة النموذج الفعلية اختبار منفصل; يفحص البطاقة المعلنة لا يتحقق من صدقها
- **Alternatives:** primary=llmfit (hardware fit ranking) · secondary=manual license read · offline=manual script read-aloud
- **Fallback:** human frame scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-model-guard.md: 300 clean 0 FP; 9 planted defect types 50/50 each · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/ai-models/model_guard.py manifest.json -> JSON pass/defects/warnings (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
