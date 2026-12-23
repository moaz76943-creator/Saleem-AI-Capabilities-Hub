# Presenton — rank #78 overall

- **ID:** `presenton` · **Type:** Application · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** productivity, design, mcp, ready-templates · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** مولد عروض تقديمية مفتوح بديل Gamma/Canva، API وMCP، يعمل محلياً بنموذج مرخص منفصل
- **Official source:** https://github.com/presenton/presenton
- **License:** Apache-2.0 (12,411 stars verified 2026-12-23) · **Commercial rights:** allowed (MIT code); model/provider terms separate · **Output rights:** UNKNOWN
- **License layers:** code=Apache-2.0 · weights=UNKNOWN - LLM separate · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN - check template fonts · service=UNKNOWN - hosted excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** npx hyperframes init (isolated, pin version)
- **Recommended for:** عروض تقارير/خدمات بسرعة
- **Avoid when:** ثقيل Docker; عربية RTL غير مختبرة
- **Known limitations:** ثقيل Docker; يحتاج نموذجاً مرخصاً منفصلاً; عربية RTL غير مختبرة
- **Alternatives:** primary=typst/marimo slides · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Not installed 2026-12-23: Docker-heavy, needs licensed LLM separately; Arabic RTL slide quality untested. Simulation before score. · **Security:** Source documented 2026-12-23; audit skill scripts/deps before any install; least privilege. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** UNKNOWN - not tested as-is

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
