# Scrapling — rank #101 overall

- **ID:** `scrapling` · **Type:** Application · **Status:** TESTED · **Score:** 74
- **Domains:** research, productivity · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** Adaptive web scraping parser/spiders, markdown/MCP/CLI; wider than trafilatura, equal on Arabic sample test 2026-12-24 (both extracted 3/3 lines, ~1.2s import+parse).
- **Official source:** https://github.com/D4Vinci/Scrapling
- **License:** BSD-3-Clause · **Commercial rights:** allowed (BSD-3-Clause) · **Output rights:** yours
- **License layers:** code=BSD-3-Clause · weights=UNKNOWN - verify · data=UNKNOWN - verify · audio=UNKNOWN - verify · fonts=UNKNOWN - verify · service=UNKNOWN - verify
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU, ~34MB isolated venv
- **Install:** isolated venv: pip install scrapling==0.5.4 (34MB venv measured 2026-12-24); parser-only use, no stealth fetchers
- **Recommended for:** allowed-page research extraction
- **Avoid when:** stealth/CAPTCHA bypass or ToS-violating scraping - forbidden; plain article extraction - trafilatura 84 stays primary
- **Known limitations:** stealth/CAPTCHA bypass forbidden in our use; fetchers add Playwright deps - audit before shipping
- **Alternatives:** primary=trafilatura TESTED 84 · secondary=BeautifulSoup · offline=trafilatura TESTED 84
- **Fallback:** Keep trafilatura primary for article extraction; scrapling only where CSS/XPath structure is needed. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-24-caption-style-guard.md · **Security:** SECURITY_REVIEWED narrow: parser on local HTML only; stealth/CAPTCHA bypass forbidden in our use, robots/ToS gate · **Next review:** 2026-12-31
- **Last activity:** 2026-12-23 · **Example:** from scrapling import Selector; Selector(html).css('article p::text').getall() (tested Arabic RTL sample 2026-12-24)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
