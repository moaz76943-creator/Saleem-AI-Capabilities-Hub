# Lighthouse (web audit: performance/SEO/accessibility) — rank #128 overall

- **ID:** `lighthouse` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** marketing, applications, productivity, quality-gates · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Google Chrome automated auditing for web pages: performance, SEO, accessibility, best practices. Local CLI against own/public pages.
- **Official source:** https://github.com/GoogleChrome/lighthouse
- **License:** Apache-2.0 (LICENSE verified 2026-12-23; 31,416 stars; updated 2026-12-23) · **Commercial rights:** Apache-2.0 allows commercial use with notice · **Output rights:** Audit reports are yours
- **License layers:** code=Apache-2.0 (LICENSE verified 2026-12-23; 31,416 stars; updated 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas; auditing third-party pages loads them like a browser visit
- **Platforms:** Linux (Node + Chrome) · **Hardware:** Node + Chrome/Chromium (not present in this VM - untested here)
- **Install:** npm i -g lighthouse (pin exact version; audit deps first)
- **Recommended for:** audit store/landing pages before outreach; pre-release check of own web pages
- **Avoid when:** auditing with logged-in identity sessions; claiming ranking guarantees from scores
- **Known limitations:** needs Chrome - heavy download, pin + checksum; lab scores are not real-user or ranking proof; SEO category is basic checks, not keyword/content strategy
- **Alternatives:** primary=manual page review (current) · secondary=PageSpeed Insights web (external service, not registered) · offline=manual HTML/meta review
- **Fallback:** Keep manual review; Lighthouse is additive audit only. · **Rollback:** Remove isolated install; no production dependency.
- **Test results:** Not tested 2026-12-23: no Chrome/Chromium in this environment. Next: isolated install with pinned Chromium, audit a synthetic local page, record scores/time/RAM. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** lighthouse https://example.com --only-categories=seo,performance

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
