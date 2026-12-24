# Stable Diffusion XL 1.0 — rank #154 overall

- **ID:** `sdxl` · **Type:** AI Model · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** image-generation, reels, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Mature text-to-image ecosystem
- **Official source:** https://github.com/Stability-AI/generative-models
- **License:** CreativeML OpenRAIL++-M · **Commercial rights:** per license_layers; verify before shipping · **Output rights:** per weights license; verify
- **License layers:** code=CreativeML OpenRAIL++-M · weights=OpenRAIL++-M weights: commercial with use restrictions to pass on · data=UNKNOWN - training data rights not documented here · audio=UNKNOWN · fonts=UNKNOWN · service=local only; hosted APIs excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** Local hardware; GPU-class model, CPU-only untested
- **Platforms:** Linux · **Hardware:** GPU-class; CPU-only 4vCPU/8GB untested, likely very slow/OOM
- **Install:** Do not install yet: isolated CPU test first, pinned revision + checksum
- **Recommended for:** بديل ناضج أخف؛ OpenRAIL تجاري بقيود استخدام
- **Avoid when:** shipping in app before weights-license + CPU test; faces/people/women per owner rules
- **Known limitations:** older quality; restrictions pass downstream
- **Alternatives:** primary=programmatic scenes (ffmpeg/manim/gsap) · secondary=UNKNOWN · offline=programmatic scenes
- **Fallback:** Keep programmatic pipeline; generation is additive only · **Rollback:** Discard weights/output; prior pipeline unchanged
- **Test results:** Not run; UNDER_REVIEW unscored until CPU test · **Security:** No independent security audit; pin revision + checksum weights · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
