# Hook motion onset / changed-pixel gate — 2026-12-24 (axis: hook/retention)

## External candidates (live search, rejected with reason)
- hsnmzhrr/hook-analyzer: rule-based script scoring, English only
  (author-stated), surface mechanics only (direct address, numbers,
  sentence length, Flesch) — cannot judge Arabic hooks or the rendered
  file. REJECTED for our Arabic rendered-Reel gate; our question-word/
  word-count gate already covers the transferable part.
- shortform-analyzer (MCP): MIT but requires an OpenAI API key —
  fails the truly-free rule. REJECTED.
- MediaAttention / UNISAL saliency: Apache-2.0 code+weights, predicts
  first-seconds fixation (CC 0.616 SALICON; Ads v1 CC 0.752 posters),
  3.7M params. Promising for first-frame focus, but heavy torch stack
  and text-heavy layouts are its weakest case (CC 0.53) — our hooks are
  text+subject. UNDER_REVIEW candidate for a later isolated test; not
  adopted, no score. DeepGaze MR (MIT) rejected for hook use: first 15
  frames return None, exactly our decision window.

## Gap vs library
`templates/hook-2s/hook_check.py` measured hook motion by 8x8 aHash
0-vs-1/2s. Documented limit: a small moving subject scored 0. Worse,
it cannot see WHEN motion starts — a subject frozen 1.5s then moving
passes, wasting the swipe-decision window.

## Change (ours, MIT, stdlib+ffmpeg)
`hook_motion_detail()`: 10fps, 135x240 gray, per-0.1s changed-pixel
fraction (pixels changing >25 gray levels). Gates: motion onset
(first step frac>=0.0005) must be <=0.6s; static defect only when
aHash<6 AND mean frac<0.0005 AND cumulative frac<0.004; weak-motion
defect when aHash<6 and mean frac<0.0015 (slow drift = slideshow).

## Head-to-head, same 6 synthetic 4s videos (540x960, planted cases)
| case | old aHash verdict | new frac/onset | new verdict |
|---|---|---|---|
| static | 0 FAIL static | 0.0000 / never | FAIL static+onset |
| small subject 60px @80px/s | 3 FAIL static (false) | 0.0030 / 0.0s | hook PASS |
| large subject | 10 PASS | 0.0102 / 0.0s | PASS |
| delayed motion (starts 1.5s) | 6 PASS (missed) | 0.0034 / 1.4s | FAIL onset |
| grain/noise only | 0 FAIL static | 0.0000 / never (MAD 0.72) | FAIL static+onset |
| slow small drift 18px/s | 0 FAIL static | 0.0007 / 0.0s, cum 0.0076 | FAIL weak motion |
Old: 1 false static + 1 missed delayed-motion. New: 6/6 correct.
Key design proof: raw MAD would call grain "motion" (0.72 > small
subject 0.34); the >25-level changed-pixel floor separates them
(0.0000 vs 0.0030).

Limits: synthetic only; thresholds (onset 0.6s, frac 0.0005/0.0015)
are priors to recalibrate on real Reels + retention-exit data.
Beat-cadence static-stretch still uses aHash (small-subject meaning
change stays a human/peer call). Next: run on every rendered Reel
pre-scheduling; isolated UNISAL first-frame focus test.
