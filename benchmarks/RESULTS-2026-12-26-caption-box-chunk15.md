# Captions axis 2026-12-26 05:44 — reel-captions-ass no-add; caption_guard v2.5 box + chunk<=15

## External candidates (live search)
- reel-captions-ass 0.1.0 (PyPI 2026-12-07, MIT, pure Python zero-dep,
  Whisper word timestamps -> karaoke ASS/SRT, 5 styles): wheel failed
  execution-risk check, deleted unrun (same rule as prior cycles).
  Documented no-add even if runnable: it is a caption *generator* from
  ASR timestamps; ours are generated from known script + fairforth
  align (MAE 47ms) into locked 94px/<=860px/transparent spec with
  caption_guard gates it does not have (script-match, safe-zone,
  rail edge, flicker, held-word). No wider scope.
- shorts-caption-studio (MIT): word timing ESTIMATED by splitting cue
  duration by word length — proportional redistribution already killed
  2026-12-25 (MAE 246ms vs fairforth 47ms). Rejected on numbers.
- ai-caption-maker (MIT, Remotion render): Remotion banned in locked
  factory; ASR-first pipeline solves a problem we do not have.
- Bolcap/clippings-vids (Apache-2.0): Hinglish romanization scope,
  hosted/desktop app; no advantage for English known-script captions.

## Gap found in our guard vs locked spec (MASTER ORDER 2026-12-26)
Locked: caption 94px auto-fit, width <=860px, transparent, NO black
box; factory chunk <=15 chars. caption_guard never read BorderStyle:
an opaque-box caption (BorderStyle 3, the exact banned look) passed
with 0 defects. Line limit was 30 chars, so 18-19 char chunks passed.

## Fix: caption_guard v2.5 (templates/captions-rtl)
- Dominant/bottom caption style BorderStyle 3 with BackColour alpha
  < F0 = defect (opaque box); fully transparent alpha = warning.
- English chunk > 15 visible chars = defect (locked spec).

## Head-to-head (goal hidden_files reels-tools-research/2026-12-26-0544-captions/test_box_chunk.py)
- Good BS1/11ch: old 0 defects -> new 0.
- Planted black box BS3 opaque: old 0 (blind) -> new FAIL named.
- BS3 fully transparent: new 0 defects + 1 warning (no false block).
- Planted 19-char chunk: new adds locked-spec defect.
- Real captions-v6.ass: box false-positives 0; 8 chunks 16-19 chars
  now flagged (file already failed 31 other defects; spec debt real).
- Real legends.ass: 35 -> 35, zero new false positives.
Registry unchanged. Engine note: emit chunks <=15 chars and keep
BorderStyle 1; guard now enforces both before render.
