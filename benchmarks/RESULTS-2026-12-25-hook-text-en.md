# English hook-text gate — 2026-12-25 (axis: hook/retention)

## Why now
Production is English-only (Saleem 2026-12-24 23:02), but
`templates/hook-2s/hook_check.py` still gated hook text with the
Arabic-era rule: any <=9-word question passes, anything else fails.
Live research priors (correlational, not proof on our account):
the strange/specific thing must land in the first ~6-7 words /
first 2s; vague questions open no curiosity gap; concrete familiar
words beat abstract/generic ones; hook under ~12 words, ours stays
<=9 per permanent order. Sources: contentroof.com evidence review
(5,400-Shorts study, TikTok/MediaScience first-2s), skillmd
hook-retention-psychology. External rule-scorers stay rejected
(surface score, no rendered-file judgement; paid-key variants fail
the truly-free gate) — duplicate rule applied: their transferable
part (specificity, throat-clearing) is now measured defect-only in
our gate, which is wider (text + pixels + audio + beats).

## Real defect found in our own plans
- "One tiny domino can topple a giant." (real hook) FAILED the old
  gate only for being declarative.
- "Why does it do that?" / "What is this thing?" / "Did you know
  this amazing thing?" PASSED the old gate (question form, <=9w).
- Rubber-band hook (11w, 15 syllables ~3.6s spoken) and spinning-top
  hook (11w) exceed the 2.5s swipe window; word count alone cannot
  see a 7-word/24-syllable hook.

## Change (ours, MIT, stdlib)
`hook_text_defects()`: English hooks may be question OR concrete
declarative; defects = throat-clearing opener (did you know / watch
this / wait for it / in this video...), <2 concrete content words
(stopwords+generic thing/amazing/secret/trick excluded), >14
syllables (~2.5s at 4.2 syll/s), >9 words (unchanged). Arabic path
unchanged (question form required). Metrics hook_syllables +
hook_content_words added to JSON.

## Head-to-head, same 12 hooks (4 real plan hooks + 8 planted)
Old: 4/12 wrong (1 false-reject domino, 3 false-pass vague).
New: 12/12 — slinky 13 syll PASS, domino 11 syll/5 content PASS,
vague/throat hooks FAIL with named reason, rubber/top FAIL length,
7-word photosynthesis FAIL 24 syllables, Arabic pair unchanged.
Integration: large_move.mp4 + domino hook -> ok:true, exit 0.
Library validate OK (287 capabilities, 0 errors).

Limits: syllable estimator is vowel-group heuristic (doesn't=2
counted in 14 for spinning-top); content-word list is a prior —
a concrete-but-boring hook still passes, peer/«الصور» judgement
unchanged. Next axis: editing/transitions.
