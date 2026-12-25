# hook/retention: grid visual-event timeline in hook_check — caption changes no longer fake a beat (2026-12-25)

## Gap
hook_check measured motion onset, pixel-motion frac and 0.5s aHash
beats, but could not tell WHAT changed in the hook window: hard cut
vs overlay/text pop vs continuous subject motion. A caption chunk
change alone produces pixel motion and aHash beats while the scene
is a still image.

## External candidate
- michaelsimunec/video-analyzer (MIT, MCP+CLI): grid measure over a
  small greyscale stream finds cuts, overlays and text popping in;
  vendor notes cut-from-busy-shot undercount. Clone failed the
  execution-risk check 2026-12-25 — deleted unrun, no code read or
  copied. Full tool also needs Node 22 + whisper.cpp ~570MB model +
  optional Gemini key + macOS-only Vision helper: heavier than our
  factory and mostly duplicate (transcript/silence/LUFS already
  gated). Documented no-add; the documented grid idea was
  implemented independently in hook_check (stdlib+ffmpeg).
- chaladshop/hookbench (MIT claim, 2026-12-21): 0-3s hook score +
  pacing scorecard via ffmpeg scene detection. Score-based, narrower
  than hook_check defect gates. Documented no-add.
- Capafy Shorts Hook & Retention QA: $9.99 paid — rejected at free
  gate. youtube-shorts-originality-firstframe-audit skill: black/
  silence scan + hook strip, duplicate of existing gates.

## Implementation (templates/hook-2s/hook_check.py)
visual_events(): gray 90x160 @10fps -> 9x16 cell means; per 0.1s
step changed cells = |diff|>12. cut >=55% cells; pop = 2-40% cells,
>=70% steady for prior 0.3s and new level persists 0.3s; else
motion. Metrics: visual_events_0_6s, longest_event_free_0_6s.
Defect: event-free stretch >2.5s inside first 6s AND pixel-static
(<0.001 changed frac) outside caption/HUD bands during it — the
pixel condition protects slow continuous subject motion, which the
grid alone misses.

## Head-to-head (same sample, old vs new)
Planted synthetic 8 cases: static [], caption pop 1.0s exact,
hard cut 1.5s exact, badge pop on moving scene 0.8s exact,
0.3s flash correctly motion-not-pop, cut from busy scene 2.0s
exact (vendor weak spot not reproduced at this scale), slow fade
no event. One honest miss: slow sliding subject reads no grid
event (cell means move <12) — pixel-motion guard prevents a false
defect (slide 0.0096 vs static shot 0.0000).
Real Reels:
- honey-golden-v2: old beats [0,1.5,2,5] + longest_static 3.0 (not
  >3.0) = PASS; new grid events cut 1.9, cut 5.0, event-free
  2.1-5.0s pixel-static outside captions = DEFECT. Frame strip
  confirms: 1.9-5.0s split water/honey still, only captions change.
  This is a real GOLDEN shot-length violation (spec 1.8-2.5s) the
  old gate passed.
- honey-golden-v1: events every <=0.7s, no defect (unchanged).
- honey-reference-en-v4: events every <=0.7s, no new defect
  (pre-existing dead-air defect unchanged).

## Verdict
Adopted as hook_check extension; registry unchanged (295), no new
tool in the locked factory — this is a measurement gate, adoption
in reel_factory remains a production decision. Limits: first 6s
only; pop classification untested on real HUD badges (synthetic
only); caption band exclusion assumes captions at y48-66%.
Rollback: hook_check_before.py in goal hidden_files
reels-tools-research/2026-12-25-1144-hook/.
