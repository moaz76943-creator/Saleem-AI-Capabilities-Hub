# Scrapling — rank #139 overall

- **ID:** `scrapling` · **Type:** Application · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** research, productivity · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** Adaptive web scraping parser/spiders, markdown/MCP/CLI; wider than trafilatura, equal on Arabic sample test 2026-12-24 (both extracted 3/3 lines, ~1.2s import+parse).
- **Official source:** https://github.com/D4Vinci/Scrapling
- **License:** BSD-3-Clause · **Commercial rights:** verify license_layers · **Output rights:** yours
- **License layers:** code=BSD-3-Clause · weights=UNKNOWN - verify · data=UNKNOWN - verify · audio=UNKNOWN - verify · fonts=UNKNOWN - verify · service=UNKNOWN - verify
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** UNKNOWN - isolated test first, pinned version
- **Recommended for:** allowed-page research extraction
- **Avoid when:** إعادة كتابة جارية؛ classic هو القابل للاستخدام; ثقيل متصفح/ملفات كبيرة؛ غير مختبر عندنا
- **Known limitations:** stealth/CAPTCHA bypass forbidden in our use; fetchers add Playwright deps - audit before shipping
- **Alternatives:** primary=trafilatura TESTED 84 · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** UNKNOWN - comparison documented in daily-log 2026-12-24 · **Security:** DOCUMENTED - review before install · **Next review:** 2026-12-31
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN - not tested yet

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
