# ComfyUI — rank #141 overall

- **ID:** `comfyui` · **Type:** AI Model · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** image-generation, reels, ai-models, viral-reels-makers · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-25
- **What it solves:** Node-based runner for open image/video models; partner/paid nodes excluded
- **Official source:** https://github.com/comfyanonymous/ComfyUI
- **License:** GPL-3.0 code · **Commercial rights:** per license_layers; verify before shipping · **Output rights:** per weights license; verify
- **License layers:** code=GPL-3.0 (LICENSE @f288702 verified 2026-12-25) external tool only · weights=per loaded model - separate commercial gate each, UNKNOWN until named · data=UNKNOWN - training data rights not documented here · audio=UNKNOWN · fonts=UNKNOWN · service=local only; partner nodes (closed/paid) and cloud excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** Local hardware; GPU-class model, CPU-only untested
- **Platforms:** Linux · **Hardware:** GPU-class; CPU-only 4vCPU/8GB untested, likely very slow/OOM
- **Install:** Do not install yet: isolated CPU test first, pinned revision + checksum, no custom nodes without audit
- **Recommended for:** مشغّل نماذج صور/فيديو بعقد؛ بوابة تشغيل موحدة بلا API مدفوع
- **Avoid when:** shipping in app before weights-license + CPU test; faces/people/women per owner rules
- **Known limitations:** GPU-class per official README (4GB VRAM floor for big models); CPU-only unmeasured here; custom nodes = code execution, audit each before install; GPL-3.0 code: external tool only, never embed in app; partner nodes/cloud = paid closed models, excluded; weights license separate per model
- **Alternatives:** primary=programmatic scenes (ffmpeg/manim/gsap) · secondary=UNKNOWN · offline=programmatic scenes
- **Fallback:** Keep programmatic pipeline; generation is additive only · **Rollback:** Discard weights/output; prior pipeline unchanged
- **Test results:** Source-audited 2026-12-25 via connector, no code executed: README @74f3d6c + LICENSE GPL-3.0 @f288702 + HEAD 9d14e33. Official README: local engine saturating GPU, biggest models on as low as 4GB VRAM+8GB RAM; partner nodes = closed/paid models (Nano Banana/Seedance) excluded; cloud excluded. No GPU here and CPU-only path unmeasured, so EXPERIMENTAL unscored; reconsider only with an isolated CPU run of a named commercially-licensed weights set, pinned+checksummed, custom nodes audited one by one (each is code execution). · **Security:** No independent security audit; pin revision + checksum weights · **Next review:** 2026-12-30
- **Last activity:** 2026-12-25 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
