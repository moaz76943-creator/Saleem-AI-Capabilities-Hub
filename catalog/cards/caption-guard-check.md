# Caption Guard Checker (ours) — rank #23 overall

- **ID:** `caption-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** captions-rtl, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-25
- **What it solves:** قالبنا: حارس كابشن كاراوكي SRT/ASS قبل الحرق، عربي RTL وإنجليزي (كشف لغة تلقائي) — تجميع أحداث تظليل الكلمة قطعةً واحدة، تداخل، 2-3 كلمات، مدة/سرعة قراءة، فجوات، عالق، مجموع \k، منطقة أمان سفلية MarginV>=380، حجم خط إنجليزي >=64، عرض سطر مقدّر مقابل صندوق الهوامش (2026-12-25 v2)
- **Official source:** templates/captions-rtl
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python stdlib) · **Hardware:** very light CPU
- **Install:** none - stdlib script in repo
- **Recommended for:** فحص كل كابشن عربي/إنجليزي SRT/ASS قبل حرقه في الريلز (MarginV 440-560، خط 80-88، قطعة <=20 حرفاً عند 84)
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** المزامنة مع الصوت الفعلي والجمال حكم بشري/«الصور»; عرض السطر تقدير 0.58em/حرف يعتمد على الخط; ASS: مجموع \k فقط، لا توقيت كل كلمة مقابل الصوت
- **Alternatives:** primary=cut_guard.py timing + human viewing · secondary=scripts/reels_critique.py · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-25-caption-align-held.md (v2.1 held-highlight gate: >1.20s defect measured on 1018 real events, kite/swing/straw +2/+3/+3 named defects, domino +0, planted pass/fail; estimation timing killed MAE 246ms vs WordBoundary) + RESULTS-2026-12-25-caption-guard-en.md (v2 English) · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-25 · **Example:** python3 templates/captions-rtl/caption_guard.py captions.ass --duration 30 [--lang en|ar] -> JSON pass/defects/warnings (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
