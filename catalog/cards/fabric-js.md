# Fabric.js (canvas editor library) — rank #164 overall

- **ID:** `fabric-js` · **Type:** Programming Library · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** images, design, applications · **Evidence:** UNVERIFIED · **Last verified:** 2026-12-23
- **What it solves:** Interactive canvas object model: editors, template designers, SVG-to-canvas and canvas-to-SVG; browser-first.
- **Official source:** https://github.com/fabricjs/fabric.js
- **License:** MIT (LICENSE file verified 2026-12-22; 31,598 stars) · **Commercial rights:** allowed (MIT) · **Output rights:** yours
- **License layers:** code=MIT (LICENSE file verified 2026-12-22; 31,598 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, Windows, macOS · **Hardware:** light in browser; Node native deps heavier (verify)
- **Install:** UNKNOWN - browser-first; audit before install, pin version
- **Recommended for:** interactive design-template editor if Konva proves insufficient
- **Avoid when:** headless batch rendering (use resvg-js/sharp)
- **Known limitations:** overlaps Konva; adopting both needs justification; Node-side rendering needs native canvas; Arabic text editing/shaping in canvas unverified
- **Alternatives:** primary=Konva (TESTED 80, already registered) · secondary=resvg-js SVG templates (TESTED 84) for non-interactive rendering · offline=itself (fully offline)
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** Not tested: overlaps Konva (TESTED 80) already registered. Next only if a template-editor need beats Konva: import test + Arabic text object render. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
