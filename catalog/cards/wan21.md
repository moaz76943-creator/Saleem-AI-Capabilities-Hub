# Wan 2.1 — rank #149 overall

- **ID:** `wan21` · **Type:** AI Model · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** video-generation, reels, ai-models, viral-reels-makers · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-26
- **What it solves:** Text/image-to-video, 1.3B variant ~8GB VRAM
- **Official source:** https://github.com/Wan-Video/Wan2.1
- **License:** Apache-2.0 · **Commercial rights:** per license_layers; verify before shipping · **Output rights:** per weights license; verify
- **License layers:** code=Apache-2.0 · weights=Apache-2.0 code+weights (documented 2026-12-23) · data=UNKNOWN - training data rights not documented here · audio=UNKNOWN · fonts=UNKNOWN · service=local only; hosted APIs excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** Local hardware; GPU-class model, CPU-only untested
- **Platforms:** Linux · **Hardware:** GPU-class; CPU-only 4vCPU/8GB untested, likely very slow/OOM
- **Install:** Do not install yet: isolated CPU test first, pinned revision + checksum
- **Recommended for:** فيديو نص/صورة؛ أصغر نسخة 1.3B وأوزان Apache كاملة
- **Avoid when:** shipping in app before weights-license + CPU test; faces/people/women per owner rules
- **Known limitations:** GPU required practically (~8GB VRAM for 1.3B); this VM has no GPU and 7GB RAM, CPU infeasible measured 2026-12-26; Superseded upstream by Wan2.2; evaluate that first if GPU access appears
- **Alternatives:** primary=programmatic scenes (ffmpeg/manim/gsap) · secondary=UNKNOWN · offline=programmatic scenes
- **Fallback:** Keep programmatic pipeline; generation is additive only · **Rollback:** Discard weights/output; prior pipeline unchanged
- **Test results:** Not run: hardware gate measured 2026-12-26 on this VM (4 vCPU, 7GB RAM total/~1GB available, no GPU) vs 1.3B variant ~8GB VRAM documented requirement; CPU path infeasible here, weights not downloaded, no code executed. Simulation A/B same cycle: current ffmpeg pipeline proxy best score 100 render 14.67s (simulate.py round 1, workers=2) stays primary. EXPERIMENTAL unscored; retest only with real GPU access; successor Wan2.2 (Apache-2.0) noted from github_stars 2026-12-26. · **Security:** No independent security audit; pin revision + checksum weights · **Next review:** 2027-01-26
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
