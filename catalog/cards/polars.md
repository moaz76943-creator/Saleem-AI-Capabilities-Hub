# Polars — rank #5 overall

- **ID:** `polars` · **Type:** Programming Library · **Status:** TESTED · **Score:** 86
- **Domains:** monetization, productivity, automation · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** محرك تنظيف كتالوجات: CSV/Excel وتوحيد أسعار وdedupe بسرعة Rust
- **Official source:** https://github.com/pola-rs/polars
- **License:** MIT (40,857 stars verified 2026-12-23) · **Commercial rights:** allowed (MIT code) · **Output rights:** UNKNOWN
- **License layers:** code=MIT · weights=UNKNOWN · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=UNKNOWN - local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** pip install polars (isolated venv, pin version)
- **Recommended for:** محرك تنظيف كتالوجات: CSV/Excel وتوحيد أسعار وdedupe بسرعة Rust
- **Avoid when:** بدون فحص عينة قبل التسليم
- **Known limitations:** اختبار مصغر واحد؛ اعتماد أوسع بعد كتالوج حقيقي
- **Alternatives:** primary=openpyxl/pandas scripts · secondary=UNKNOWN · offline=openpyxl/pandas scripts
- **Fallback:** Keep openpyxl/pandas catalog script; candidate optional. · **Rollback:** Remove isolated install; catalog pipeline unchanged.
- **Test results:** Isolated test 2026-12-23: 1000 messy rows dedupe by SKU to 800 in 0.004s. · **Security:** Source documented 2026-12-23; audit skill scripts/deps before any install; least privilege. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** pl.read_csv(...).unique(subset=["sku"])

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
