# Shot Edge Guard (dead start/end of moving shot) — rank #43 overall

- **ID:** `shot-edge-guard-check` · **Type:** Template · **Status:** TESTED · **Score:** 80
- **Domains:** editing, quality-gates, reels · **Evidence:** TESTED · **Last verified:** 2026-12-25
- **What it solves:** Final-file gate: per-shot 10fps MAD profile — a shot moving in its middle (mid MAD>=1.0) but still in first/last 0.4s (edge MAD<0.6 and <20% of mid) defects; whole-static shots noted, loop-tail exempt. Edge holds pass scene_pulse/freezedetect/motion_guard/shot_list.
- **Official source:** templates/editing
- **License:** MIT (ours) · **Commercial rights:** MIT (ours), commercial use allowed · **Output rights:** yours
- **License layers:** code=MIT (ours) · weights=none · data=none · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** light (CPU, 54x96 gray 10fps samples)
- **Install:** none - stdlib script in repo, ffmpeg on PATH
- **Recommended for:** فحص كل ريلز نهائي: لا بداية/نهاية ميتة داخل لقطة متحركة قبل الجدولة
- **Avoid when:** بديلاً عن حكم بشري على المعنى والجمال
- **Known limitations:** 10fps/54x96 global MAD: a small moving element in a still frame can mask an edge hold, and caption/HUD pops can fake motion; cut auto-detection MAD>18 merged >=0.9s misses cuts between grayscale-similar shots; --plan boundaries fix that; intentional hold-then-move reveal will defect — human overrides with reason; thresholds calibrated on honey v1/v2 + planted only
- **Alternatives:** primary=scene-pulse-check (2fps pulse gap) + motion_guard (strobe/stutter) + shot-list-guard-check (cuts/durations) — all measured blind to 0.6s edge holds · secondary=takecheck TESTED_NARROW 74 (frozen 500ms advisory, false-fires on real motion) · offline=manual frame scrub
- **Fallback:** manual waveform scrub at cut points. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-25-shot-edge.md: planted move-then-hold + hold-then-move old shot_list/scene_pulse/motion_guard PASS blind -> new FAIL both (edge MAD 0.00); good PASS; real honey v1/v2 PASS 0 defects (v2 static shot noted); bg-colour continuity gate killed by measurement (0.6-48.7 dE jumps on normal cuts) · **Security:** REVIEWED · **Next review:** 2027-01-01
- **Last activity:** 2026-12-25 · **Example:** python3 templates/editing/shot_edge_guard.py reel.mp4 [--plan cuts.json] -> JSON pass/defects/shots (exit 1 on defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
