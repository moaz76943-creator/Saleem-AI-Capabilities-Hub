# captions: flicker-gap + orphan-punctuation gate (2026-12-25)

## Live search
- lattifai-captions 0.4.17 (Apache-2.0, 25+ formats, word-level ASS
  karaoke, broadcast validator: min_gap 80ms anti-flicker, CPS,
  min/max duration): sdist download failed the execution-risk check,
  deleted unrun, documented no-add (UNDER_REVIEW cap 52/52 full).
  Its validator overlaps caption_guard (CPS/duration/gap-max already
  gated) except ONE rule we lacked: minimum gap.
- cornball-ai/subtitles (R, MIT, 2026-11): pixel-width pre-computed
  line breaks so words stay in place as karaoke appends; filters
  punctuation-only tokens. R stack = no-add; punctuation lesson applied.
- reel-captions-ass already rejected duplicate (2026-12-25 02:14);
  baskeboler/karaoke-ass + Bolcap/clippings-vids: song/Hinglish,
  whisper-heavy, no advantage over fairforth-align + caption_guard.

## Gap measured before fix
caption_guard checked gap >0.5s (dead screen) but never gap too
SMALL: a 0.02s gap blinks the caption off for 1-2 frames between
chunks. Real file honey-reference captions.ass PASSED with nine
0.02s flicker gaps (golden/v2/v4 use 0 / 0.12 / 0.24 / 0.39s, clean).
Punctuation-only chunk ("...") also passed.

## Fix: caption_guard v2.2 (templates/captions-rtl)
- 0.005s < gap < 0.08s = defect "flicker gap (extend previous chunk)".
- chunk with no alphanumeric = defect "punctuation-only chunk (orphan)".

## Head-to-head, same planted sample (test_flicker.py, goal hidden_files
## reels-tools-research/2026-12-25-1544-captions)
- flicker 0.02 / flicker 0.05 / orphan "...": old PASS 3/3 blind ->
  new FAIL 3/3 named.
- good contiguous / sentence gap 0.12 / gap 0.4: PASS both, no false fire.
- Real files: captions-golden 5->5 defects, captions-v2 4->4,
  captions-v4 0->0, captions.ass 0->9 (all flicker, fix = extend
  previous chunk end to next start at build time).

Registry 302 validate OK, golden 9 pass. Factory lock unchanged;
gate runs pre-burn-in on the .ass the factory emits.
