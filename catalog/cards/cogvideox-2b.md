# CogVideoX-2B — rank #152 overall

- **ID:** `cogvideox-2b` · **Type:** AI Model · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** video-generation, reels, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** 6s clips 720x480, ~4GB VRAM class
- **Official source:** https://github.com/zai-org/CogVideo
- **License:** Apache-2.0 (2B only) · **Commercial rights:** per license_layers; verify before shipping · **Output rights:** per weights license; verify
- **License layers:** code=Apache-2.0 (2B only) · weights=2B Apache-2.0; 5B custom license EXCLUDED · data=UNKNOWN - training data rights not documented here · audio=UNKNOWN · fonts=UNKNOWN · service=local only; hosted APIs excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** Local hardware; GPU-class model, CPU-only untested
- **Platforms:** Linux · **Hardware:** GPU-class; CPU-only 4vCPU/8GB untested, likely very slow/OOM
- **Install:** Do not install yet: isolated CPU test first, pinned revision + checksum
- **Recommended for:** أخف فيديو؛ 2B Apache صريح و5B مستبعد لترخيصه
- **Avoid when:** shipping in app before weights-license + CPU test; faces/people/women per owner rules
- **Known limitations:** CPU untested; quality below Wan
- **Alternatives:** primary=programmatic scenes (ffmpeg/manim/gsap) · secondary=UNKNOWN · offline=programmatic scenes
- **Fallback:** Keep programmatic pipeline; generation is additive only · **Rollback:** Discard weights/output; prior pipeline unchanged
- **Test results:** Not run; UNDER_REVIEW unscored until CPU test · **Security:** No independent security audit; pin revision + checksum weights · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
