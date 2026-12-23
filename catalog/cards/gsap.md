# GSAP (animation library) — rank #21 overall

- **ID:** `gsap` · **Type:** Library · **Status:** TESTED · **Score:** 80
- **Domains:** animation, reels, video, design, hooks, ready-templates, transitions, viral-reels-makers, motion-graphics, design-styles · **Evidence:** TESTED · **Last verified:** 2026-12-22
- **What it solves:** JavaScript animation library: timelines, easing, SVG/CSS/canvas/WebGL property animation; deterministic seek for frame rendering.
- **Official source:** https://github.com/greensock/GSAP
- **License:** Proprietary GSAP standard license, 100% free incl. all plugins and commercial use per official README (verified 2026-12-22; 32,826 stars); NOT open source, no LICENSE file in repo root · **Commercial rights:** free commercial use per vendor license (Webflow); terms can change - re-verify before production adoption · **Output rights:** yours
- **License layers:** code=Proprietary GSAP standard license, 100% free incl. all plugins and commercial use per official README (verified 2026-12-22; 32,826 stars); NOT open source, no LICENSE file in repo root · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_PROPRIETARY · **Limits:** unlimited local under current vendor terms
- **Platforms:** Linux · **Hardware:** CPU-only; node_modules 6.4MB measured
- **Install:** npm i gsap@3.15.1 in isolated project (tested); pin exact version, never CDN @latest in production renders
- **Recommended for:** deterministic timeline animation for frame-by-frame renders; SVG morph/motion-path effects if plugins needed
- **Avoid when:** where MIT purity matters and anime-js suffices
- **Known limitations:** proprietary license - free today, terms owned by vendor; overlaps anime-js (MIT, TESTED 82) - prefer MIT unless GSAP timeline/plugins prove better
- **Alternatives:** primary=anime-js · secondary=motion · offline=anime-js (MIT)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** 2026-12-22 isolated npm install gsap 3.15.1 (6.4MB): paused timeline seek deterministic - x=57.81@0.5s, 87.50@1s, 100@2s with power2.out. No rendered-Reel A/B vs anime-js yet, hence TESTED not APPROVED. · **Security:** SECURITY_REVIEWED (zero dependencies; vendor license is the main risk, not code) · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** gsap.timeline({paused:true}).to(obj,{x:100,duration:2}); tl.seek(t) لكل إطار (مجرّب معزول 2026-12-22)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
