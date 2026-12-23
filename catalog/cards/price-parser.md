# price-parser — rank #44 overall

- **ID:** `price-parser` · **Type:** Programming Library · **Status:** TESTED · **Score:** 76
- **Domains:** monetization, productivity, automation · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** استخراج مبلغ وعملة من نصوص أسعار فوضوية
- **Official source:** https://github.com/scrapinghub/price-parser
- **License:** BSD-3-Clause (355 stars verified 2026-11-02) · **Commercial rights:** allowed (BSD-3-Clause code) · **Output rights:** UNKNOWN
- **License layers:** code=BSD-3-Clause · weights=UNKNOWN · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=UNKNOWN - local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** pip install price-parser (isolated venv, pin version)
- **Recommended for:** استخراج مبلغ وعملة من نصوص أسعار فوضوية
- **Avoid when:** بدون فحص عينة قبل التسليم
- **Known limitations:** اختبار مصغر واحد؛ اعتماد أوسع بعد كتالوج حقيقي
- **Alternatives:** primary=openpyxl/pandas scripts · secondary=UNKNOWN · offline=openpyxl/pandas scripts
- **Fallback:** Keep openpyxl/pandas catalog script; candidate optional. · **Rollback:** Remove isolated install; catalog pipeline unchanged.
- **Test results:** Isolated test 2026-12-23: $1,299.00 parsed correctly; Arabic-Indic ١٢٫٥٠ ر.س parsed as 12 only (decimal lost) - Arabic prices need our normalizer first. · **Security:** Source documented 2026-12-23; audit skill scripts/deps before any install; least privilege. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** Price.fromstring("$1,299.00")

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
