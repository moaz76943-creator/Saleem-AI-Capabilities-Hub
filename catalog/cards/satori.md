# Satori (HTML/CSS to SVG) — rank #191 overall

- **ID:** `satori` · **Type:** Library · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** images, design, marketing, design-styles · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-23
- **What it solves:** Vercel library converting HTML/CSS (JSX-like) to SVG, built for OG/social images; pair with resvg/sharp to rasterize.
- **Official source:** https://github.com/vercel/satori
- **License:** MPL-2.0 (LICENSE file verified 2026-12-22; 14,316 stars) · **Commercial rights:** allowed (MPL-2.0 file-level copyleft) · **Output rights:** yours
- **License layers:** code=MPL-2.0 (LICENSE file verified 2026-12-22; 14,316 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, Windows, macOS · **Hardware:** CPU-only (verify footprint on install)
- **Install:** UNKNOWN - audit before install; isolated only. Arabic shaping/RTL correctness must be tested first - complex-script support is the known risk.
- **Recommended for:** HTML-template social/cover images IF Arabic test passes
- **Avoid when:** Arabic text before shaping test; full web-page screenshots
- **Known limitations:** subset of CSS (flexbox-centric); no full browser layout; Arabic/complex-script shaping unverified - do not use for Arabic covers until tested
- **Alternatives:** primary=hand-written SVG + resvg-js (TESTED 84) · secondary=sharp composite of pre-rendered text · offline=itself (fully offline)
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** Not tested: Arabic shaping/RTL unverified. Next: isolated install, render diacritized Arabic cover, visual compare vs resvg-js TESTED baseline. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
