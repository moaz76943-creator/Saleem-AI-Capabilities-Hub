# CogVideoX-2B — rank #202 overall

- **ID:** `cogvideox-2b` · **Type:** AI Model · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** video-generation, reels, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** 6s clips 720x480, ~4GB VRAM class
- **Official source:** https://github.com/zai-org/CogVideo
- **License:** Apache-2.0 (2B only) · **Commercial rights:** per license_layers; verify before shipping · **Output rights:** per weights license; verify
- **License layers:** code=Apache-2.0 (2B only) · weights=2B Apache-2.0; 5B custom license EXCLUDED · data=UNKNOWN - training data rights not documented here · audio=UNKNOWN · fonts=UNKNOWN · service=local only; hosted APIs excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** Local hardware; GPU-class model, CPU-only untested
- **Platforms:** Linux · **Hardware:** GPU-class; CPU-only 4vCPU/8GB untested, likely very slow/OOM
- **Install:** Do not install yet: isolated CPU test first, pinned revision + checksum
- **Recommended for:** أخف فيديو؛ 2B Apache صريح و5B مستبعد لترخيصه
- **Avoid when:** shipping in app before weights-license + CPU test; faces/people/women per owner rules
- **Known limitations:** CPU untested; quality below Wan; no GPU here; ~4GB VRAM class; 720x480 native, not 9:16 delivery; repo code stale since 2025-11 (readme-only HEAD)
- **Alternatives:** primary=programmatic scenes (ffmpeg/manim/gsap) · secondary=UNKNOWN · offline=programmatic scenes
- **Fallback:** Keep programmatic pipeline; generation is additive only · **Rollback:** Discard weights/output; prior pipeline unchanged
- **Test results:** Connector audit only, no execution (2026-12-26): zai-org/CogVideo 13,435 stars, HEAD 7a1af71 2025-11-04 (readme-only; code older), 2B weights Apache-2.0, 5B custom license excluded. No GPU on this machine (4 vCPU, 7GB RAM) and ~4GB VRAM class, so CPU render time/quality unmeasured; excellent tool kept, not removed for non-use. Retest on real GPU A/B vs Wan successor on same hook sample; 720x480 clips still need 9:16 upscale/crop judged by format_verdict. · **Security:** No independent security audit; pin revision + checksum weights · **Next review:** 2027-01-26
- **Last activity:** 2025-11-04 ⏳خاملة (لا تحديث >12 شهراً) · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
