# Lucide Icons (SVG icon set) — rank #48 overall

- **ID:** `lucide-icons` · **Type:** Dataset · **Status:** TESTED · **Score:** 78
- **Domains:** images, design, applications, marketing, arabic-assets · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** 2000+ consistent stroke SVG icons, usable in apps, thumbnails and marketing graphics.
- **Official source:** https://github.com/lucide-icons/lucide
- **License:** ISC (LICENSE verified 2026-12-23) with a Feather-derived MIT section in same LICENSE; keep notices · **Commercial rights:** ISC/MIT allow commercial use with notice · **Output rights:** Icons usable commercially with notice kept
- **License layers:** code=ISC (LICENSE verified 2026-12-23) with a Feather-derived MIT section in same LICENSE; keep notices · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=ISC (LICENSE verified 2026-12-23) with a Feather-derived MIT section in same LICENSE; keep notices · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local files, no quotas
- **Platforms:** any (SVG) · **Hardware:** none
- **Install:** download individual SVGs from repo release (pin tag) - do not hotlink
- **Recommended for:** app UI icons; Reels diagram pictograms; store listing graphics
- **Avoid when:** as a logo/trademark
- **Known limitations:** stroke style only, no filled variants for most; brand icons limited/removed by policy; no SVG renderer in this VM (rsvg/inkscape absent) - pair with resvg/browser render before production use
- **Alternatives:** primary=tabler-icons (MIT, 7000+ icons, 23,102 stars - documented, not separately registered) · secondary=custom drawing in inkscape · offline=tabler-icons
- **Fallback:** Swap icon files; no runtime dependency to roll back. · **Rollback:** Remove isolated install / pin previous version; library never auto-updates production.
- **Test results:** benchmarks/RESULTS-2026-12-23-maker-gate.md · **Security:** SECURITY_REVIEWED (static SVG assets only, no scripts in icons; pin version) · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** npm pack lucide-static@1.96.0 (isolated /tmp): 2537 SVG icons, avg 484B, ISC LICENSE in package; render SVG->PNG needs a renderer (none here)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
