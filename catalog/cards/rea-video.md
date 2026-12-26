# rea-video — rank #145 overall

- **ID:** `rea-video` · **Type:** Tool · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** reels-critique-repair, video-reverse-engineering, top-discovery · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** Reverse-engineer any video shot-by-shot in open VIDEO.md; structural learning only, no copying protected content.
- **Official source:** https://github.com/JuneYaooo/rea-video
- **License:** Apache-2.0 (GitHub API 2026-12-23, ~21k stars signal) · **Commercial rights:** Apache-2.0 commercial allowed, no per-render fees · **Output rights:** UNKNOWN
- **License layers:** code=Apache-2.0 (GitHub API 2026-12-23, ~21k stars signal) · weights=UNKNOWN - verify per model · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=local; paid APIs excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** UNKNOWN - audit official source, isolated pinned install + checksum before any run (copy-paste wrong-tool command removed 2026-12-25)
- **Recommended for:** إطار HTML/CSS+GSAP إلى MP4 حتمي للوكلاء، Apache-2.0 بلا رسوم رندر، قوالب جاهزة
- **Avoid when:** يحتاج Node 22+ وChrome headless؛ كلفة CPU غير مقاسة عندنا; قوالب/نماذج Pro مدفوعة خارج الاستخدام؛ الأساسي فقط
- **Known limitations:** يحتاج Node 22+ وChrome headless؛ كلفة CPU غير مقاسة عندنا; قوالب/نماذج Pro مدفوعة خارج الاستخدام؛ الأساسي فقط; 2026-12-23: not installed/run in this CPU env during critique test; no intelligence score claimed; Agent skill+CLI (ffmpeg+Python3.10), needs vision-capable agent to judge shots; not standalone deterministic; untested here.; 2026-12-26: no Chrome/Chromium in this VM; vision-LLM dependence means free-local deterministic critique unproven; EXPERIMENTAL unscored until pinned audit + same-sample A/B vs reels_critique.py
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** 2026-12-26 cycle audit (no code executed): GitHub live search 21,897 stars, Apache-2.0, pushed 2026-12-25; local gate Node v24.22.1 present but no Chrome/Chromium in VM, and the 2026-12-25 source audit found ~55 Python modules + shell installer + vision-LLM modules (vlm/gemini/claude_reader), so the deterministic free-local path without a VLM/paid API is unproven and CPU cost unmeasured. -> EXPERIMENTAL unscored (excellent, not removed for non-use); retest only after pinned audit of the installer/deps and a head-to-head vs scripts/reels_critique.py on the same Reel sample with no paid/VLM call. · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-25 · **Example:** UNKNOWN - not tested yet

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
