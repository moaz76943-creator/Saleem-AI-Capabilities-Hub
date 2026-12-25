# Blender — rank #208 overall

- **ID:** `blender` · **Type:** Tool · **Status:** DEPRECATED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** animation, video, images, design · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-24
- **What it solves:** 3D modeling, animation, simulation, rendering; Python scripting.
- **Official source:** https://www.blender.org
- **License:** GPL-3.0-or-later · **Commercial rights:** UNKNOWN · **Output rights:** UNKNOWN
- **License layers:** code=GPL-3.0-or-later · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS · **Hardware:** CPU render possible, GPU strongly preferred for Cycles
- **Install:** UNKNOWN
- **Recommended for:** UNKNOWN
- **Avoid when:** UNKNOWN
- **Known limitations:** heavy on 4vCPU/8GB without GPU; classify separately for such environments; EEVEE software/llvmpipe killed 2026-12-24 (>391s/frame unfinished); EEVEE needs real GPU
- **Alternatives:** primary=UNKNOWN · secondary=UNKNOWN · offline=UNKNOWN
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** TESTED 2026-12-24: Cycles CPU 720x1280 2 samples ~29.5s/frame (35s Reel ~8.6h), best film look of tested routes. EEVEE_NEXT via extracted libEGL+Mesa llvmpipe: frame 1 unfinished after 391s, KILLED on CPU-only VM (external: software EEVEE ~40x slower than Cycles). benchmarks/RESULTS-2026-12-24-godot-eevee-3d.md · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
