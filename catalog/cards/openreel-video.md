# OpenReel Video — rank #181 overall

- **ID:** `openreel-video` · **Type:** Application · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** editing, reels, viral-reels-makers · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** Browser video editor WebCodecs/WebGPU, word karaoke, agent/MCP; maintained replacement candidate for OpenCut.
- **Official source:** https://github.com/Augani/openreel-video
- **License:** MIT (assets UNKNOWN) · **Commercial rights:** verify license_layers · **Output rights:** yours
- **License layers:** code=MIT (assets UNKNOWN) · weights=UNKNOWN - verify · data=UNKNOWN - verify · audio=UNKNOWN - verify · fonts=UNKNOWN - verify · service=UNKNOWN - verify
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** UNKNOWN - isolated test first, pinned version
- **Recommended for:** reel editing candidate
- **Avoid when:** إعادة كتابة جارية؛ classic هو القابل للاستخدام; ثقيل متصفح/ملفات كبيرة؛ غير مختبر عندنا
- **Known limitations:** beta; asset licenses UNKNOWN; AI layer BYOK optional - off by default; needs Chrome/WebGPU browser; not runnable headless here; Arabic RTL + 1080x1920 export unmeasured
- **Alternatives:** primary=ffmpeg TESTED 90 / hyperframes TESTED 70 · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-26-viral-makers-repeated-shot.md: connector audit @23ae196 (2026-12-26, 6869 stars) MIT LICENSE read, no execution: browser WebCodecs/WebGPU editor, no Chrome/Chromium on this machine, asset licenses UNKNOWN, AI layer BYOK optional; Arabic RTL and 1080x1920 export unmeasured. Retest in a real browser vs ffmpeg line on same sample. · **Security:** DOCUMENTED - review before install · **Next review:** 2026-12-31
- **Last activity:** 2026-12-26 · **Example:** UNKNOWN - not tested yet

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
