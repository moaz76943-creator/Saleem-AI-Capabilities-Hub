# Caption Guard Checker (ours) — rank #24 overall

- **ID:** `caption-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** captions-rtl, reels, simulation, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** قالبنا: حارس كابشن عربي RTL كاراوكي SRT/ASS قبل الحرق — تداخل، 2-3 كلمات، مدة، سرعة قراءة بلا تشكيل، فجوات، بداية متأخرة، لاتيني/بيدي، عالق، مجموع وسوم \k مقابل مدة السطر، PlayRes
- **Official source:** templates/captions-rtl
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python stdlib) · **Hardware:** very light CPU
- **Install:** none - stdlib script in repo
- **Recommended for:** فحص كل كابشن عربي SRT/ASS قبل حرقه في الريلز
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** اصطناعي فقط؛ المزامنة مع الصوت الفعلي والجمال حكم بشري; ASS: مجموع \k فقط، لا توقيت كل كلمة مقابل الصوت
- **Alternatives:** primary=cut_guard.py timing + human viewing · secondary=scripts/reels_critique.py · offline=manual frame scrub
- **Fallback:** beat plan + human scrub. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-24-caption-guard.md: 300 good 0 FP; 10 planted defect types 50/50 each. ASS extension 2026-12-24 (reels-tools-research): 60 good ASS sets 0 FP; 8 planted ASS defect types all caught incl. \k-sum early/overrun; head-to-head caption-forge-mcp (MIT) missed both \k defects and false-flagged vocalized Arabic line/CPS · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 templates/captions-rtl/caption_guard.py captions.ass --duration 32 -> JSON pass/defects/warnings (exit 1 on defect); SRT also accepted, format auto-detected

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
