# Clean SFX whitelist/provenance guard — 2026-12-26 11:44 cycle (sfx-clean)

Live search: sfx-kit/foleykit/free-sfx-library/Meta-open-sound/Kenney
Impact/Reza verdicts stand (already TESTED/documented). New lead
Barty-Bart/motion-graphics sound-effects skill (bundled per-file CC0
provenance table, Freesound+Kenney OGGs, peak-normalised -3 dBFS = hot)
— clone failed execution-risk check, deleted unrun, documented no-add;
its per-file provenance lesson applied independently below. doorlessai
stickman library noted (CC BY subset + music/stingers = red-line risk,
not adopted).

## Gap measured
Our audited Kenney whitelist (WHITELIST-2026-12-26.md, 10 tick/pop
accents, gain -22 dB) was prose only. sfx_guard measures audio, not
identity: excluded mouseclick1 peak-normalised to -12 dBFS PASSES
sfx_guard (pass=true, 0 defects), and a renamed copy defeats any name
check. Nothing stopped an excluded/unknown/hot SFX entering a mix.

## Built: system-gate/sfx_whitelist_guard.py
Pins the 10 audited source files by sha256, requires declared gain_db
<= -20 (audit -22), fail-closed on missing/unparsable.
Head-to-head planted: good click1+switch12 @-22 PASS; renamed excluded
(mouseclick1 as click1.wav) FAIL; normalised excluded FAIL; hot gain
-6 FAIL; no gain FAIL (first version crashed IsADirectoryError on
no-colon spec — root-fixed numeric-gain parse, retest PASS); missing
FAIL. Old stack: 0/5 of these defects caught (normalised excluded
passed sfx_guard outright).
Limit, honest: hash pins SOURCE file — a legitimately normalised
whitelist copy FAILS, so declare the source + gain and let the mixer
apply gain; never pre-normalise whitelist files. Physical Foley gap
(water/thud/whoosh) unchanged; accent-only rule stands.
Registry unchanged (308).
