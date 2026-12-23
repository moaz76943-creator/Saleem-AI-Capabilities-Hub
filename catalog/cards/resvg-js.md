# @resvg/resvg-js (resvg SVG renderer) — rank #11 overall

- **ID:** `resvg-js` · **Type:** Library · **Status:** TESTED · **Score:** 84
- **Domains:** images, design, reels · **Evidence:** TESTED · **Last verified:** 2026-12-22
- **What it solves:** Rust resvg SVG-to-PNG renderer via napi-rs: deterministic rendering with explicit font files, no system fontconfig dependence.
- **Official source:** https://github.com/thx/resvg-js
- **License:** MPL-2.0 (LICENSE file verified 2026-12-22; 2,024 stars; core linebender/resvg 4,289 stars) · **Commercial rights:** allowed (MPL-2.0 file-level copyleft; using the library in commercial output is fine, modified MPL files stay MPL) · **Output rights:** yours
- **License layers:** code=MPL-2.0 (LICENSE file verified 2026-12-22; 2,024 stars; core linebender/resvg 4,289 stars) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, Windows, macOS · **Hardware:** CPU-only, light (part of 34MB combined test install with sharp)
- **Install:** npm install @resvg/resvg-js@2.6.2 in isolated folder (tested); pin version + lockfile for production
- **Recommended for:** Reel covers/thumbnails from SVG templates with Arabic text; deterministic infographic frames where font must not drift
- **Avoid when:** photo editing; claiming speed superiority without same-machine benchmark
- **Known limitations:** SVG input only; no raster editing/compositing (pair with sharp/ffmpeg); some SVG features unsupported by resvg (check filters/foreignObject); native binary per platform
- **Alternatives:** primary=sharp (TESTED 86; raster ops + SVG via librsvg/pango, system-font dependent) · secondary=ffmpeg drawtext / Manim text (video-side) · offline=itself (fully offline)
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** 2026-12-22 isolated install + A/B vs sharp 0.35.6 on same 1080x540 SVG with diacritized Arabic (Noto Sans Arabic): both shaped Arabic/RTL/diacritics correctly on visual inspection. Warm 1080x1920 renders sub-second for both in a noisy shared-CPU env (resvg 465-1671ms, sharp 95-965ms) - no decisive speed winner claimed. resvg advantage: explicit font files = identical output across machines. · **Security:** SECURITY_REVIEWED (own test render only; native prebuilt binary - pin version, audit before production) · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** new Resvg(svg,{font:{loadSystemFonts:false}}).render().asPng() (مجرّب معزول 2026-12-22)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
