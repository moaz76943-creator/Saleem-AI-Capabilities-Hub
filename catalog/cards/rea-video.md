# rea-video — rank #143 overall

- **ID:** `rea-video` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** reels-critique-repair, video-reverse-engineering, top-discovery · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-25
- **What it solves:** Reverse-engineer any video shot-by-shot in open VIDEO.md; structural learning only, no copying protected content.
- **Official source:** https://github.com/JuneYaooo/rea-video
- **License:** Apache-2.0 (GitHub API 2026-12-23, ~21k stars signal) · **Commercial rights:** Apache-2.0 commercial allowed, no per-render fees · **Output rights:** UNKNOWN
- **License layers:** code=Apache-2.0 (GitHub API 2026-12-23, ~21k stars signal) · weights=UNKNOWN - verify per model · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=local; paid APIs excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** UNKNOWN - audit official source, isolated pinned install + checksum before any run (copy-paste wrong-tool command removed 2026-12-25)
- **Recommended for:** إطار HTML/CSS+GSAP إلى MP4 حتمي للوكلاء، Apache-2.0 بلا رسوم رندر، قوالب جاهزة
- **Avoid when:** يحتاج Node 22+ وChrome headless؛ كلفة CPU غير مقاسة عندنا; قوالب/نماذج Pro مدفوعة خارج الاستخدام؛ الأساسي فقط
- **Known limitations:** يحتاج Node 22+ وChrome headless؛ كلفة CPU غير مقاسة عندنا; قوالب/نماذج Pro مدفوعة خارج الاستخدام؛ الأساسي فقط; 2026-12-23: not installed/run in this CPU env during critique test; no intelligence score claimed; Agent skill+CLI (ffmpeg+Python3.10), needs vision-capable agent to judge shots; not standalone deterministic; untested here.; 2026-12-25 connector audit @f5226ae: ~55 Python modules in rea_video/ (cli.py 78KB, generation.py 96KB, packaging.py 115KB) + scripts/install_skill.sh shell installer + vlm.py/gemini.py/claude_reader.py vision-LLM modules; not executed (unaudited code volume + VLM dependence), stays UNDER_REVIEW unscored
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Discovered 2026-12-23 daily_top_tools (GitHub stars signal only); simulation test before any score/adoption. · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-24 · **Example:** UNKNOWN - not tested yet

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
