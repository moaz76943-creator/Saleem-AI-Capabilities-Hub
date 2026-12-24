# ComfyUI — rank #100 overall

- **ID:** `comfyui` · **Type:** AI Model · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** image-generation, reels, ai-models, viral-reels-makers · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Node-based runner for open image/video models; partner/paid nodes excluded
- **Official source:** https://github.com/comfyanonymous/ComfyUI
- **License:** GPL-3.0 code · **Commercial rights:** per license_layers; verify before shipping · **Output rights:** per weights license; verify
- **License layers:** code=GPL-3.0 code · weights=per loaded model - separate gate each · data=UNKNOWN - training data rights not documented here · audio=UNKNOWN · fonts=UNKNOWN · service=local only; hosted APIs excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** Local hardware; GPU-class model, CPU-only untested
- **Platforms:** Linux · **Hardware:** GPU-class; CPU-only 4vCPU/8GB untested, likely very slow/OOM
- **Install:** Do not install yet: isolated CPU test first, pinned revision + checksum
- **Recommended for:** مشغّل نماذج صور/فيديو بعقد؛ بوابة تشغيل موحدة بلا API مدفوع
- **Avoid when:** shipping in app before weights-license + CPU test; faces/people/women per owner rules
- **Known limitations:** GPU-class; custom nodes = code execution, audit each; GPL code: external tool only, never embed
- **Alternatives:** primary=programmatic scenes (ffmpeg/manim/gsap) · secondary=UNKNOWN · offline=programmatic scenes
- **Fallback:** Keep programmatic pipeline; generation is additive only · **Rollback:** Discard weights/output; prior pipeline unchanged
- **Test results:** Not run; UNDER_REVIEW unscored until CPU test · **Security:** No independent security audit; pin revision + checksum weights · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
