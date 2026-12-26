# OxiPNG (PNG optimizer) — rank #80 overall

- **ID:** `oxipng` · **Type:** Tool · **Status:** TESTED · **Score:** 76
- **Domains:** images, design, applications · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** Multithreaded lossless PNG optimizer in Rust; shrinks app/store/Reels PNG assets without quality loss.
- **Official source:** https://github.com/oxipng/oxipng
- **License:** MIT (LICENSE in release tarball verified 2026-12-23) · **Commercial rights:** MIT allows commercial use with notice · **Output rights:** Lossless output keeps input rights
- **License layers:** code=MIT · weights=n/a (no model) · data=n/a · audio=n/a · fonts=n/a · service=n/a (local binary)
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux, macOS, Windows · **Hardware:** CPU only
- **Install:** audited release binary with checksum or cargo install oxipng (pin version)
- **Recommended for:** shrink APK/store PNG assets; thumbnail weight
- **Avoid when:** when lossy WebP/AVIF is acceptable and smaller
- **Known limitations:** lossless only - lossy needs sharp/quantizers; -o6 slow (23s proxy) with zero gain over -o4 on flat frames; default -o4; single synthetic proxy frame; photo-heavy PNG gain unmeasured
- **Alternatives:** primary=sharp (PNG options) · secondary=imagemagick · offline=sharp
- **Fallback:** Keep original PNG; optimizer works on copies. · **Rollback:** Remove isolated install / pin previous version; library never auto-updates production.
- **Test results:** benchmarks/RESULTS-2026-12-23-top-discovery-gate.md: proxy 540x960 PNG 5198B -> PIL optimize 4098B -> oxipng -o2 3641B/1.07s, -o4 3027B/6.46s (-42%), -o6 same size/23.4s; pixels md5-identical all levels · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-09-02 · **Example:** oxipng -o 4 --strip safe frame.png (tested: 5198->3027B lossless; -o6 wastes 4x time for same bytes on flat frames)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
