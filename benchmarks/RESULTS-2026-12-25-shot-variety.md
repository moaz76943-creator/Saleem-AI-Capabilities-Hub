# editing/transitions: shot-variety guard — fake/jump cut + reused shot (2026-12-25)

## Live search (axis: editing/transitions)
- carlok/uncut (MIT, 5 stars, created 2026-12-06, commit 59cf7bd):
  recovers a finished video's edit from its rushes (cuts, source
  in/out, speed, EDL/OTIO, SSIM rebuild verify), stdlib+ffmpeg only.
  Documented no-add: UNDER_REVIEW cap 52/52 full, and its job
  (provenance vs rushes) overlaps render_receipt + shot_list for our
  own renders where the plan is known. ONE lesson transfers and is
  applied below: fingerprint excluding captions, compare pixels after
  removing brightness/contrast so a grade/re-encode cannot fake change.
- rea-video (Apache-2.0): already UNDER_REVIEW in registry, no new
  evidence; OmniShotCut/TransNetV2: already documented heavy vs scdet
  exact on our files (2026-12-25 12:14 cycle).

## Gap measured before fix
shot_list_guard's own card lists it: "scdet may miss cuts between
near-identical frames" — and even when scdet fires, nothing measures
WHAT changed at the cut. GOLDEN renders 10-12 same-anchor stills, so
near-identical consecutive framing (jump/fake cut, no new visual
beat) is a designed-in risk. A reused shot later also passed every
guard (takecheck catches exact segment replay only).

## Calibration (honey stills, 54x96 gray, caption band excluded)
- Real consecutive shots, honey-golden-v1+v2 (21 pairs): corr <= 0.611,
  MAD >= 29.2.
- identical / brightness+0.08 / zoom 1.05 / caption-only change:
  corr 1.0 / 1.0 / 0.925 / 1.0 (MAD 0 / 17.0 / 13.2 / 0.02 — MAD alone
  would pass the brightness fake).
- zoom 1.15 / pan 3% (real reframing): corr 0.734 / 0.79, passes.

## Fix: shot_variety_guard.py (templates/editing + system-gate copy)
Mid-shot fingerprint per shot (scdet cuts, or --plan boundaries so a
fake cut scdet never fires on is still judged); consecutive
corr >= 0.88 defect, >= 0.80 warning; non-consecutive corr >= 0.92
reused-shot defect, first/last loop pair exempt. Exit 1 on defect.

## Head-to-head, same planted sample (test_variety.py, goal
## hidden_files reels-tools-research/2026-12-25-1644-editing)
- Defect video (img0, img0 zoom1.05, img1, img2, img1 again, img3;
  2.0s shots): OLD shot_list PASS blind (cuts exact, durations in
  band) -> NEW FAIL both: fake cut 0->1 corr 0.925, reused shot 2
  at 4 corr 1.000.
- Brightness-only fake cut (plan mode): NEW FAIL corr 1.000.
- Good video (4 distinct + loop return to first): PASS both,
  loop pair correctly exempt.
- Real honey-golden-v1 (11 shots) and v2 (12 shots): PASS, max
  consecutive corr 0.611 / 0.504, no false fire.
Registered shot-variety-guard-check TESTED 80, registry 303,
validate OK. Factory lock unchanged; gate runs pre-scheduling.
Next axis: clean SFX.
