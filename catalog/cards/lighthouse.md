# Lighthouse (web audit: performance/SEO/accessibility) — rank #95 overall

- **ID:** `lighthouse` · **Type:** Tool · **Status:** TESTED · **Score:** 74
- **Domains:** marketing, applications, productivity, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-25
- **What it solves:** Google Chrome automated auditing for web pages: performance, SEO, accessibility, best practices. Local CLI against own/public pages.
- **Official source:** https://github.com/GoogleChrome/lighthouse
- **License:** Apache-2.0 (LICENSE verified 2026-12-23; 31,416 stars; updated 2026-12-23) · **Commercial rights:** Apache-2.0 allows commercial use with notice · **Output rights:** Audit reports are yours
- **License layers:** code=Apache-2.0 (LICENSE verified 2026-12-23; 31,416 stars; updated 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas; auditing third-party pages loads them like a browser visit
- **Platforms:** Linux (Node + Chrome) · **Hardware:** Node + Chrome; isolated test: lighthouse 94MB node_modules + chrome-headless-shell 131.0.6778.204 242MB, ~14-16s/page on shared CPU
- **Install:** isolated: npm install --ignore-scripts lighthouse@13.9.1 + @puppeteer/browsers chrome-headless-shell@131.0.6778.204; CHROME_PATH=<shell> (system Meta Chromium refuses direct launch: Hatch WebGL policy)
- **Recommended for:** audit store/landing pages before outreach; pre-release check of own web pages
- **Avoid when:** auditing with logged-in identity sessions; claiming ranking guarantees from scores
- **Known limitations:** heavy: 94MB + 242MB headless shell; pin both versions; lab scores are not real-user or ranking proof; SEO category is basic checks, not keyword/content strategy; performance category not tested this cycle (local synthetic page only)
- **Alternatives:** primary=manual page review (current) · secondary=PageSpeed Insights web (external service, not registered) · offline=manual HTML/meta review
- **Fallback:** Keep manual review; Lighthouse is additive audit only. · **Rollback:** Remove isolated install; no production dependency.
- **Test results:** TESTED_NARROW 2026-12-25: local synthetic good page seo/accessibility/best-practices 100/100/100 zero failed audits; planted-defect page 82/53/92, 7/7 planted defects caught (color-contrast, html-has-lang, image-alt, landmark-one-main, doctype, charset, meta-description). benchmarks/RESULTS-2026-12-25-lighthouse.md · **Security:** SECURITY_REVIEWED (official Google npm package, --ignore-scripts install, local pages only, no logged-in sessions) · **Next review:** 2027-01-25
- **Last activity:** 2026-12-25 · **Example:** CHROME_PATH=<chrome-headless-shell> lighthouse http://127.0.0.1:8931/good.html --only-categories=seo,accessibility,best-practices --chrome-flags='--no-sandbox --disable-gpu' (مجرّب 2026-12-25)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
