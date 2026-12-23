# OxiPNG (PNG optimizer) — rank #138 overall

- **ID:** `oxipng` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** images, design, applications · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Multithreaded lossless PNG optimizer in Rust; shrinks app/store/Reels PNG assets without quality loss.
- **Official source:** https://github.com/oxipng/oxipng
- **License:** MIT (LICENSE verified 2026-12-23) · **Commercial rights:** MIT allows commercial use with notice · **Output rights:** Lossless output keeps input rights
- **License layers:** code=MIT (LICENSE verified 2026-12-23) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux, macOS, Windows · **Hardware:** CPU only
- **Install:** audited release binary with checksum or cargo install oxipng (pin version)
- **Recommended for:** shrink APK/store PNG assets; thumbnail weight
- **Avoid when:** when lossy WebP/AVIF is acceptable and smaller
- **Known limitations:** lossless only - lossy needs sharp/quantizers; high -o levels slow on large images
- **Alternatives:** primary=sharp (PNG options) · secondary=imagemagick · offline=sharp
- **Fallback:** Keep original PNG; optimizer works on copies. · **Rollback:** Remove isolated install / pin previous version; library never auto-updates production.
- **Test results:** Not tested (4,391 stars, updated 2026-12-22). Next: pinned binary vs sharp PNG on same asset, byte comparison. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-22 · **Example:** oxipng -o 4 --strip safe in.png

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
