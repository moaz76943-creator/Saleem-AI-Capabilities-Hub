# VTracer (raster to SVG) — rank #135 overall

- **ID:** `vtracer` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** images, design, reels · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Converts raster images (PNG/JPG) to vector SVG paths; useful to turn generated/diagram assets into scalable Reels graphics.
- **Official source:** https://github.com/visioncortex/vtracer
- **License:** MIT (LICENSE file verified 2026-12-23); output SVG is user's own asset - input image rights remain separate · **Commercial rights:** MIT allows commercial use with notice · **Output rights:** No restriction from tool; input asset rights apply
- **License layers:** code=MIT (LICENSE file verified 2026-12-23); output SVG is user's own asset - input image rights remain separate · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CLI/library, no quotas
- **Platforms:** Linux, macOS, Windows · **Hardware:** CPU only, light
- **Install:** cargo install vtracer (pin version) or audited release binary with checksum
- **Recommended for:** vectorize flat diagrams/icons for Reels; scalable thumbnails
- **Avoid when:** photorealistic images; unlicensed input images
- **Known limitations:** photo-like images produce huge path counts; color clustering quality varies
- **Alternatives:** primary=inkscape (trace bitmap) · secondary=potrace (mono) · offline=inkscape
- **Fallback:** Keep Inkscape tracing; remove binary to roll back. · **Rollback:** Remove isolated install / pin previous version; library never auto-updates production.
- **Test results:** Not tested (no Rust toolchain check this cycle; 7,839 stars, updated 2026-12-23). Next: pinned binary on synthetic diagram PNG, path count/size vs Inkscape trace. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** vtracer --input in.png --output out.svg

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
