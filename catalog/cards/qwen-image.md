# Qwen-Image — rank #160 overall

- **ID:** `qwen-image` · **Type:** AI Model · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** image-generation, reels, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** Text-to-image + editing, Apache-2.0
- **Official source:** https://github.com/QwenLM/Qwen-Image
- **License:** Apache-2.0 · **Commercial rights:** per license_layers; verify before shipping · **Output rights:** per weights license; verify
- **License layers:** code=Apache-2.0 · weights=Apache-2.0 (20B base weights; Qwen-Image-2.1 research license excluded) · data=UNKNOWN - training data rights not documented here · audio=UNKNOWN · fonts=UNKNOWN · service=local only; hosted APIs excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** Local hardware; GPU-class model, CPU-only untested
- **Platforms:** Linux · **Hardware:** 20B MMDiT + Qwen2.5-VL encoder: bf16 ~41GB weights, FP8 ~24GB VRAM, GGUF Q4 ~14GB VRAM; this VM 4 vCPU/7GB RAM/no GPU, CPU unmeasured
- **Install:** Do not install yet: isolated CPU test first, pinned revision + checksum
- **Recommended for:** صور ونص داخل الصورة؛ أوزان Apache
- **Avoid when:** shipping in app before weights-license + CPU test; faces/people/women per owner rules
- **Known limitations:** 20B heavy; no GPU here, CPU untested; repo HEAD 2026-02-10, development moved to successors with different licenses; Arabic text quality unmeasured; training-data rights UNKNOWN
- **Alternatives:** primary=programmatic scenes (ffmpeg/manim/gsap) · secondary=UNKNOWN · offline=programmatic scenes
- **Fallback:** Keep programmatic pipeline; generation is additive only · **Rollback:** Discard weights/output; prior pipeline unchanged
- **Test results:** AUDIT ONLY 2026-12-26, no code/weights executed or downloaded, unscored: GitHub connector confirms QwenLM/Qwen-Image 8,564 stars, Apache-2.0 LICENSE file, HEAD 6b5e1f5 2026-02-10; web audit: 20B weights Apache-2.0 commercial, ~57.7GB download, FP8 needs ~24GB VRAM. No GPU/7GB RAM here so quality/time/Arabic-text unmeasured; Flow/Nano Banana stays primary. Excellent model kept EXPERIMENTAL, not removed for non-use; successor 2.1 research-license excluded from this entry. · **Security:** No independent security audit; pin revision + checksum weights · **Next review:** 2026-12-30
- **Last activity:** 2026-12-26 · **Example:** UNKNOWN - retest on real GPU: hero scene + Arabic text-in-image A/B vs Flow/Nano Banana, pinned revision+checksum

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
