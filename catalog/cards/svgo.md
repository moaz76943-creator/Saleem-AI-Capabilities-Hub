# SVGO (SVG optimizer) — rank #111 overall

- **ID:** `svgo` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** images, design, reels, marketing · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Node.js SVG optimizer CLI/library: removes metadata/comments, minifies paths and numbers.
- **Official source:** https://github.com/svg/svgo
- **License:** MIT (LICENSE verified 2026-12-23) · **Commercial rights:** MIT allows commercial use with notice · **Output rights:** Optimized SVG keeps input asset rights
- **License layers:** code=MIT (LICENSE verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Node) · **Hardware:** Node, trivial CPU
- **Install:** npx svgo@4 (pin exact version in projects)
- **Recommended for:** shrink icon/diagram SVG before embedding in Reels/apps
- **Avoid when:** animated SVG without plugin review
- **Known limitations:** aggressive plugins can break animations/IDs - use safe preset for animated SVG
- **Alternatives:** primary=manual minify · secondary=inkscape export cleanup · offline=inkscape
- **Fallback:** Keep original SVG; optimization is a copy, delete output to roll back. · **Rollback:** Remove isolated install / pin previous version; library never auto-updates production.
- **Test results:** Tested 2026-12-23 isolated /tmp: synthetic SVG 185->132 bytes (-28.6%), rect converted to path, comment removed; env deleted after. 22,884 stars. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-22 · **Example:** npx svgo in.svg -o out.svg

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
