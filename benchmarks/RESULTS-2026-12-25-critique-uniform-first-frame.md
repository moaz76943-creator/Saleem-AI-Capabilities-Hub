# Critique cycle 2026-12-25 14:26 — uniform/blank first frame capped

Capability served: 2 (hook understood instantly in first 2s) + 5
(measure/repair). A solid colour card wastes the hook second and the
feed thumbnail, exactly like the black first frame fixed earlier.

## Defect, planted sample before/after
Before: `scripts/reels_critique.py` only flagged black first frames
(mean<12). On identical 6s 270x480 planted clips (0.5s card + testsrc2
+ sine): clean scored 40, white-first 55, blue-first 55 — the uniform
card inflates hook_motion (48/45 vs 6) and fakes a semantic change,
erasing defects. Mean cannot catch it: blue luma ~28, gray ~128.

After: `first_frame_std(path)` measures spatial std of frame 0 at
54x96 gray; std<=2.0 (and not already black) is a defect + hard cap
20, flowing into simulate rank and maker_gate via score_caps.
Measured separation: solid white 0.0, blue 0.1, gray 0.1 vs gradient
16.7, checker 100.1, heavy noise 4.5, real honey Reel frame 50.0,
clean planted clip 64.19. 8x8 std was rejected: heavy noise averages
down to 1.9 there and would false-fire. Same planted clips after:
clean 40 (unchanged), white-first 55->20, blue-first 55->20.
Locked by CritiqueUniformFirstFrame.test_white_and_blue_cards_capped_textured_passes.
Limit: a blurred near-uniform macro close-up (planted honey-colour
blurred noise std 1.4) would flag; that frame carries no readable
phenomenon either, but the threshold is documented for review.

## Pending resolution / discovery
rea-video (only UNDER_REVIEW in reels-critique-repair) stays pending:
the 2026-12-25 connector audit @f5226ae recorded unaudited code volume
(~55 modules + shell installer) and vision-LLM dependence; no new
evidence this cycle answers that reason, so no status change and no
addition. Live github_stars reels-critique-repair: rea-video /
PySceneDetect / VideoPipe / claude-real-video / claude-video-vision /
reelbench — all registered or documented no-add. daily_top_tools:
nothing exceptional (known=11, documented_no_add=4, fork=0).
