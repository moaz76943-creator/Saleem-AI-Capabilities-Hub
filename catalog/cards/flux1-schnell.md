# FLUX.1 schnell — rank #151 overall

- **ID:** `flux1-schnell` · **Type:** AI Model · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** image-generation, reels, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** Fast distilled text-to-image, Apache-2.0 weights
- **Official source:** https://github.com/black-forest-labs/flux
- **License:** Apache-2.0 · **Commercial rights:** per license_layers; verify before shipping · **Output rights:** per weights license; verify
- **License layers:** code=Apache-2.0 · weights=Apache-2.0 (schnell only; dev non-commercial excluded) · data=UNKNOWN - training data rights not documented here · audio=UNKNOWN · fonts=UNKNOWN · service=local only; hosted APIs excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** Local hardware; GPU-class model, CPU-only untested
- **Platforms:** Linux · **Hardware:** 12B GPU-class: bf16 ~24GB VRAM, quantized FP8/NF4/GGUF ~8-16GB VRAM + 16-32GB RAM; this VM 4 vCPU/7GB RAM/no GPU, CPU unmeasured
- **Install:** Do not install yet: isolated CPU test first, pinned revision + checksum
- **Recommended for:** صور بطل للمشهد بسرعة 1-4 خطوات؛ أوزان Apache تجارية
- **Avoid when:** shipping in app before weights-license + CPU test; faces/people/women per owner rules
- **Known limitations:** 12B heavy; no GPU here, CPU untested; HF-gated weights download (account/token) despite Apache-2.0; no Arabic text rendering guarantee; training-data rights UNKNOWN
- **Alternatives:** primary=programmatic scenes (ffmpeg/manim/gsap) · secondary=UNKNOWN · offline=programmatic scenes
- **Fallback:** Keep programmatic pipeline; generation is additive only · **Rollback:** Discard weights/output; prior pipeline unchanged
- **Test results:** AUDIT ONLY 2026-12-26, no code/weights executed or downloaded, unscored: live web audit confirms FLUX.1 schnell 12B, Apache-2.0 code+weights, commercial use allowed, 1-4 steps; dev weights non-commercial excluded. Weights now HF-gated (free account/token) despite Apache-2.0. No GPU and 7GB RAM here vs 8-16GB VRAM quantized floor, so hero-image quality/time vs current Flow/Nano Banana route are unmeasured; Flow route stays primary. Excellent model kept, not removed for non-use. Retest: real GPU, pinned revision+checksum, same hero prompt A/B vs Flow, no faces/people/women per owner rules. · **Security:** No independent security audit; pin revision + checksum weights · **Next review:** 2026-12-30
- **Last activity:** 2026-12-26 · **Example:** UNKNOWN - retest on real GPU: hero scene image A/B vs Flow/Nano Banana, pinned revision+checksum

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
