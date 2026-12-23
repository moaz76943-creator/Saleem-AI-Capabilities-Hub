# RapidFuzz — rank #21 overall

- **ID:** `rapidfuzz` · **Type:** Programming Library · **Status:** TESTED · **Score:** 82
- **Domains:** monetization, productivity, automation · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** مطابقة fuzzy لعناوين/SKU عربي-إنجليزي قبل دمج التكرار القريب
- **Official source:** https://github.com/rapidfuzz/RapidFuzz
- **License:** MIT (4,262 stars verified 2026-12-22) · **Commercial rights:** allowed (MIT code) · **Output rights:** UNKNOWN
- **License layers:** code=MIT · weights=UNKNOWN · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=UNKNOWN - local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** pip install rapidfuzz (isolated venv, pin version)
- **Recommended for:** مطابقة fuzzy لعناوين/SKU عربي-إنجليزي قبل دمج التكرار القريب
- **Avoid when:** بدون فحص عينة قبل التسليم
- **Known limitations:** اختبار مصغر واحد؛ اعتماد أوسع بعد كتالوج حقيقي
- **Alternatives:** primary=openpyxl/pandas scripts · secondary=UNKNOWN · offline=openpyxl/pandas scripts
- **Fallback:** Keep openpyxl/pandas catalog script; candidate optional. · **Rollback:** Remove isolated install; catalog pipeline unchanged.
- **Test results:** Isolated test 2026-12-23: Arabic title pair with hamza difference scored 93.3. · **Security:** Source documented 2026-12-23; audit skill scripts/deps before any install; least privilege. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** fuzz.ratio(a,b)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
