# Trafilatura (web text extraction) — rank #17 overall

- **ID:** `trafilatura` · **Type:** Library · **Status:** TESTED · **Score:** 84
- **Domains:** research, productivity, reels · **Evidence:** TESTED · **Last verified:** 2026-12-22
- **What it solves:** Python library/CLI to gather main text and metadata from web pages (crawling, extraction, CSV/JSON/MD/TXT output); strips nav/ads/footers.
- **Official source:** https://github.com/adbar/trafilatura
- **License:** Apache-2.0 (LICENSE file verified 2026-12-22; 7,364 stars) · **Commercial rights:** allowed (Apache-2.0); extracted content copyright separate · **Output rights:** yours (extracted third-party content keeps its own copyright)
- **License layers:** code=Apache-2.0 (LICENSE file verified 2026-12-22; 7,364 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** CPU-only, 45MB venv measured
- **Install:** pip install trafilatura==2.4.0 in isolated venv (tested); pin version+hash for production
- **Recommended for:** research source cleanup; corpus building for language/reels fact-checking
- **Avoid when:** paywalled/private content, ignoring robots/terms
- **Known limitations:** extraction quality varies by site layout; no JS rendering (pair with a browser/crawler when needed)
- **Alternatives:** primary=current browser fetch tools · secondary=Crawl4AI (JS-heavy pages, heavier) · offline=itself on saved HTML (fully offline extraction)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** 2026-12-22 isolated venv: trafilatura 2.4.0 extracted clean main text from synthetic EN and Arabic articles (nav/footer stripped, Arabic intact) in 0.003s; venv 45MB. No real-web A/B vs current fetch yet, hence TESTED not APPROVED. · **Security:** SECURITY_REVIEWED (local extraction; fetching arbitrary URLs = SSRF/robots care, never feed private URLs) · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** python3 -c "import trafilatura;print(trafilatura.extract(html))" (مجرّب venv معزول 2026-12-22)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
