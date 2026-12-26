# RESULTS 2026-12-26 — top-discovery / deepfake+clone+female-voice gate, taskwarrior

Capability served: (1) topic/tool research that earns a test slot — the
exceptional list must never spend the one test slot on a tool the owner
bans outright (cloned voices/faces, women in image or voice).

- Defect (planted sample, same 5 items before/after): a deepfake-video
  studio, a voice-clone tool (singular "voice clone"/"clone voices",
  not the covered "voice cloning"), a female-voice generator and a
  faceswap tool (no space, not the covered "face swap") all MIT SPDX
  passed `daily_top_tools.filter_candidates` as exceptional. Before:
  4/4 noise kept beside the clean caption-timing control.
- Fix: BAD phrases deepfake / voice clone / clone voice / clone voices
  / clone any voice / faceswap / female voice / undress. After: only
  the clean control kept (bad_keyword=4). Locked by
  `DailyTopGate.test_deepfake_clone_female_voice_filtered`. Limit:
  phrase gate only, and bare "deepfake" also drops detectors —
  acceptable, a detector serves none of the five capabilities; clean
  wording over a cloning funnel still needs the license-layers +
  install audit before any adoption.
- Simulation this cycle: simulate.py 1 round workers=2, 16 trials in
  75.3s, best proxy variant (motion+scene_change, hook_delay 0,
  silence 0) capped 40 by repeated-shot on the synthetic proxy —
  current ffmpeg line stays primary, no production claim. Accumulated
  226 trials.
- Pending resolved before any addition: taskwarrior UNDER_REVIEW →
  EXPERIMENTAL unscored (oldest resolvable; audar-tts stays on its
  human listening gate). Live web audit only, no code executed: 6,222
  stars, MIT, stable 3.6.0 (2026-11-25), pushed ~2026-12-21. No `task`
  binary in this VM, so urgency/report behaviour unmeasured; hooks are
  code execution and sync needs a TaskChampion backend — cron +
  tracking stays primary. Excellent tool, kept not removed for
  non-use. Pending 34→33, WIP cap 34→33.
- Discovery: github_stars top-discovery = awesome lists only, no
  candidate serving the five capabilities; daily_top_tools: nothing
  exceptional (known=11, documented_no_add=4, bad_keyword=2,
  unclear_license=1). No new UNDER_REVIEW.
- Registry 309 (33 UNDER_REVIEW); generate+validate 0 errors;
  unittest 63 OK; golden 9 pass/3 skip.
