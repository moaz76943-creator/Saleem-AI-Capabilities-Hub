# DuckDB — rank #7 overall

- **ID:** `duckdb` · **Type:** Tool · **Status:** TESTED · **Score:** 85
- **Domains:** monetization, productivity, automation · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** SQL على CSV/Excel: كشف تكرار SKU ومقارنة كتالوجين وتقارير فروقات
- **Official source:** https://github.com/duckdb/duckdb
- **License:** MIT (44,332 stars verified 2026-12-23) · **Commercial rights:** allowed (MIT code) · **Output rights:** UNKNOWN
- **License layers:** code=MIT · weights=UNKNOWN · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=UNKNOWN - local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** pip install duckdb (isolated venv, pin version)
- **Recommended for:** SQL على CSV/Excel: كشف تكرار SKU ومقارنة كتالوجين وتقارير فروقات
- **Avoid when:** بدون فحص عينة قبل التسليم
- **Known limitations:** اختبار مصغر واحد؛ اعتماد أوسع بعد كتالوج حقيقي
- **Alternatives:** primary=openpyxl/pandas scripts · secondary=UNKNOWN · offline=openpyxl/pandas scripts
- **Fallback:** Keep openpyxl/pandas catalog script; candidate optional. · **Rollback:** Remove isolated install; catalog pipeline unchanged.
- **Test results:** Isolated test 2026-12-23: distinct SKU count over 1000 rows correct in 0.09s. · **Security:** Source documented 2026-12-23; audit skill scripts/deps before any install; least privilege. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** duckdb.sql("select count(distinct sku) from catalog")

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
