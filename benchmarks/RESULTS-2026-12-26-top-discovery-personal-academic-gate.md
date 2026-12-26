# Top-discovery cycle 2026-12-26 20:26 — personal/academic/eval/Pro gate

Question: what do I need for a million-view Reel? Capability 1
(topic/discovery research that earns a test slot). Gap: the exceptional
list passed tools that are not truly free/commercial in our use when the
restriction was phrased as personal/academic/research/evaluation-only or
an upgrade-to-Pro funnel, despite a clean MIT SPDX id.

- Before, planted sample 5 noise + 1 clean: all 6 kept as exceptional
  ("free for personal use, commercial license available", "for academic
  use only", "evaluation only build", "upgrade to Pro for export",
  "for research purposes only").
- Fix: phrases in daily_top_tools BAD — "free for personal use",
  "academic use only", "research purposes", "evaluation only",
  "upgrade to pro". Phrases, not bare words, so a clean commercial
  control ("no watermark, commercial use allowed") still passes.
- After, same sample: only the clean control kept, bad_keyword=5.
  Locked by DailyTopGate.test_personal_academic_eval_upgrade_filtered.
- Limit: phrase gate only; a clean description over a personal-use
  funnel still needs license-layer audit before adoption. Bare
  "research purposes" also drops research-*capable* tools whose
  description uses the phrase — acceptable, discovery is a filter,
  not a ban; a real candidate can be documented manually.

Simulation: simulate.py workers=2, 16 trials in 82.9s, best proxy 40
capped by repeated scene on the synthetic proxy — ffmpeg line stays
primary, no production claim.

Pending resolved before any addition: flux1-schnell UNDER_REVIEW ->
EXPERIMENTAL, unscored, no code/weights executed or downloaded. Live
web audit 2026-12-26: FLUX.1 schnell 12B, Apache-2.0 code+weights,
commercial use allowed, 1-4 steps; dev weights non-commercial
excluded. Weights are now HF-gated (free account/token) despite
Apache-2.0. This VM: 4 vCPU / 7GB RAM / no GPU vs 8-16GB VRAM
quantized floor (bf16 ~24GB), so hero-image quality/time vs the
current Flow/Nano Banana route are unmeasured; Flow route stays
primary. Excellent model kept, not removed for non-use. Retest: real
GPU, pinned revision+checksum, same hero prompt A/B vs Flow, no
faces/people/women per owner rules. Pending 30->29, cap 30->29
(shotcut cap-history gap 31->30 closed in the same edit).
audar-tts stays behind the human-listening gate.

Live search: github_stars top-discovery = awesome lists only, no
candidate. daily_top_tools: nothing exceptional (known=11,
documented_no_add=4, bad_keyword=2). No addition.

Registry 310 (29 UNDER_REVIEW); generate+validate 0 errors;
unittest 67 OK; golden 9 pass / 3 skip.
