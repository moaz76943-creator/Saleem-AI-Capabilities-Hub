# Concat — rank #149 overall

- **ID:** `concat-editor` · **Type:** Tool · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** viral-reels-makers, editing, top-discovery · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-25
- **What it solves:** Open-source CapCut alternative with MCP; maturity/Arabic RTL unmeasured.
- **Official source:** https://github.com/jub0t/Concat
- **License:** AGPL-3.0 (GitHub API 2026-12-23, ~29k stars signal) · **Commercial rights:** Apache-2.0 commercial allowed, no per-render fees · **Output rights:** UNKNOWN
- **License layers:** code=AGPL-3.0 (GitHub API 2026-12-23; repo active 2026-12-25 @5e99d5e) · weights=UNKNOWN - per model, voice-cloning excluded · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=local GUI; sign-in/paid Pro paths excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** GPU-class GUI (wgpu); CPU-only headless untested
- **Install:** UNKNOWN - audit official source, isolated pinned install + checksum before any run (copy-paste wrong-tool command removed 2026-12-25)
- **Recommended for:** إطار HTML/CSS+GSAP إلى MP4 حتمي للوكلاء، Apache-2.0 بلا رسوم رندر، قوالب جاهزة
- **Avoid when:** GUI/GPU editor (Rust+wgpu): headless CPU export unmeasured here; not our pipeline default; AGPL-3.0: external tool only, never embed in app; voice-cloning features/topics excluded by owner rules; sign-in surfaces not used; templates/models Pro paid paths excluded; core only if ever tested
- **Known limitations:** GUI/GPU editor (Rust+wgpu): headless CPU export unmeasured here; not our pipeline default; AGPL-3.0: external tool only, never embed in app; voice-cloning features/topics excluded by owner rules; sign-in surfaces not used; templates/models Pro paid paths excluded; core only if ever tested
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Source audit only 2026-12-25 via GitHub connector @5e99d5e (no code executed): Rust GUI editor, 29,641 stars, pushed 2026-12-25, wgpu GPU playback/export path, sign-in tests in tree, voice-cloning topic excluded by owner rules. Headless CPU export of 1080x1920 unmeasured in our env, so EXPERIMENTAL unscored; ffmpeg (TESTED 90) stays primary maker path. Re-review only with an isolated pinned headless export test on the unified sample through maker_gate. · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-25 · **Example:** UNKNOWN - not run; audit only 2026-12-25, no score claimed

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
