# VTracer (raster to SVG) — rank #84 overall

- **ID:** `vtracer` · **Type:** Tool · **Status:** TESTED · **Score:** 76
- **Domains:** images, design, reels · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** Converts raster images (PNG/JPG) to vector SVG paths; useful to turn generated/diagram assets into scalable Reels graphics.
- **Official source:** https://github.com/visioncortex/vtracer
- **License:** MIT (LICENSE file verified 2026-12-23); output SVG is user's own asset - input image rights remain separate · **Commercial rights:** MIT allows commercial use with notice · **Output rights:** No restriction from tool; input asset rights apply
- **License layers:** code=MIT (LICENSE file verified 2026-12-23); output SVG is user's own asset - input image rights remain separate · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CLI/library, no quotas
- **Platforms:** Linux, macOS, Windows · **Hardware:** CPU only, light
- **Install:** pip install vtracer==1.0.0 (isolated venv; pin version)
- **Recommended for:** vectorize flat diagrams/icons for Reels; scalable thumbnails
- **Avoid when:** photorealistic images; unlicensed input images
- **Known limitations:** photo-like images produce huge path counts; color clustering quality varies; tested on flat synthetic diagram only
- **Alternatives:** primary=inkscape (trace bitmap) · secondary=potrace (mono) · offline=inkscape
- **Fallback:** Keep Inkscape tracing; remove binary to roll back. · **Rollback:** Remove isolated install / pin previous version; library never auto-updates production.
- **Test results:** Isolated 2026-12-23: vtracer 1.0.0 convert_file on synthetic flat 540x960 hook PNG -> 1070-byte SVG, 3 paths, 0.52s, venv 19MB. First attempt used a non-existent API name (our misuse, corrected via module dir()). Score capped 76: flat synthetic only, photo/gradient untested. · **Security:** SECURITY_REVIEWED (isolated venv, local file conversion, no network in test) · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** python3 -c "import vtracer; vtracer.convert_file('hook.png','hook.svg')" (مجرّب 2026-12-23: PNG مسطح 540x960 -> SVG 1070B، 3 مسارات، 0.52ث)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
