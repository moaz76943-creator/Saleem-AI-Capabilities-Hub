# Hugging Face Transformers — rank #56 overall

- **ID:** `transformers` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** ai-models, simulation, top-discovery · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Model framework; each model weights license separate gate, CPU cost per model measured in simulation.
- **Official source:** https://github.com/huggingface/transformers
- **License:** Apache-2.0 (GitHub API 2026-12-23, ~170k stars) · **Commercial rights:** Apache-2.0 commercial allowed, no per-render fees · **Output rights:** UNKNOWN
- **License layers:** code=Apache-2.0 (GitHub API 2026-12-23, ~170k stars) · weights=UNKNOWN - verify per model · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=local; paid APIs excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** pip install transformers + torch; model weights license separate
- **Recommended for:** إطار HTML/CSS+GSAP إلى MP4 حتمي للوكلاء، Apache-2.0 بلا رسوم رندر، قوالب جاهزة
- **Avoid when:** يحتاج Node 22+ وChrome headless؛ كلفة CPU غير مقاسة عندنا; قوالب/نماذج Pro مدفوعة خارج الاستخدام؛ الأساسي فقط
- **Known limitations:** يحتاج Node 22+ وChrome headless؛ كلفة CPU غير مقاسة عندنا; قوالب/نماذج Pro مدفوعة خارج الاستخدام؛ الأساسي فقط; not installed here; heavy deps, model licenses separate
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Discovered 2026-12-23 daily_top_tools (GitHub stars signal only); simulation test before any score/adoption. · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN - not tested yet

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
