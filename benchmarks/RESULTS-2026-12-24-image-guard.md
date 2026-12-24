# Image guard simulation — 2026-12-24 (cycle 12:26, image-generation)
Capability 2+4: instant hook image and scene-meaning change across >=6 distinct generated images.
- 60 good synthetic sets (6 distinct 540x960 images each, subject above bottom UI zone): 0 false-positive sets.
- First generator let shapes spill into the bottom 16% UI zone and 44/60 sets tripped busy-bottom — generator/design-rule flaw (subject must stay above platform UI), fixed in generator before judging; threshold kept.
- 10 planted defect types caught each: blank, near-black, blown white, landscape aspect, tiny width, blurred (edge density 0.0000), identical duplicate (file hash + aHash 0), busy bottom UI zone, too few (<6), unreadable.
- Limit: synthetic only; beauty, meaning, anatomy and safety are human/peer gates. aHash is coarse.
