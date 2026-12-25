# RESULTS 2026-12-26 — viral-reels-makers / wan21 hardware gate

Capability served: (4) scene meaning change ~every 2s + (2) instant hook — judged whether local text/image-to-video can supply it.

- A (current): `scripts/simulate.py --rounds 1 --workers 2 --budget-s 60` → 16 trials, best variant
  (motion+scene_change, hook_delay 0, silence 0) proxy score 100, render 14.67s, total 94.3s.
- B (wan21): not runnable here — measured VM: 4 vCPU, 7GB RAM total (~1GB available), no GPU
  (`nvidia-smi` absent) vs documented ~8GB VRAM floor for the 1.3B variant. Weights not downloaded,
  no code executed, no score invented.
- Verdict: wan21 UNDER_REVIEW → EXPERIMENTAL unscored, kept (excellent Apache-2.0 weights, not removed
  for non-use); retest only with real GPU access, evaluating successor Wan2.2 first.
  Current ffmpeg pipeline stays primary. Pending 47→46, WIP cap 47→46.
- Discovery: github_stars viral-reels-makers top-15 all registered or documented no-add
  (hypit face-swap/NOASSERTION, Pixelle-Video stale since 2026-06, openmotion/brag documented);
  daily_top_tools: nothing exceptional (known=11, documented_no_add=4).
