# Caption Guard Checker (ours) — rank #24 overall

- **ID:** `caption-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** captions-rtl, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: حارس كابشن عربي RTL كاراوكي قبل الحرق — تداخل، 2-3 كلمات، مدة، سرعة قراءة، فجوات، بداية متأخرة، لاتيني/بيدي، كابشن عالق
- **Official source:** templates/captions-rtl
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python stdlib) · **Hardware:** very light CPU
- **Install:** none - stdlib script in repo
- **Recommended for:** فحص كل SRT عربي قبل حرقه في الريلز
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** اصطناعي فقط؛ المزامنة مع الصوت الفعلي والجمال حكم بشري; SRT فقط، لا ASS كاراوكي بوسوم \k
- **Alternatives:** primary=cut_guard.py timing + human viewing · secondary=scripts/reels_critique.py · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-caption-guard.md: 300 good 0 FP; 10 planted defect types 50/50 each · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/captions-rtl/caption_guard.py captions.srt --duration 32 -> JSON pass/defects/warnings (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
