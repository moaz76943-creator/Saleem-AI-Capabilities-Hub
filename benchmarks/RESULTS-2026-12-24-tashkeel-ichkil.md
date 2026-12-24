# Captions/tashkeel axis — 2026-12-24 21:44 (rotation)

Gap: caption_guard checks timing/shape only; tashkeel correctness of the
vocalized script (TTS input) had no second-opinion checker — camel-tools
68 is heavy and dediac-only in our test. Live search found two new light
ONNX diacritizers; tested head-to-head, same sample, isolated venv
(goal hidden_files reels-tools-research/2026-12-24-2144-captions/,
test_tashkeel.py + results.json).

## Sample
8 Reel-style MSA sentences, hand-vocalized gold, 222 Arabic letters.
Strict DER = letters whose diacritic set differs from gold (case endings
counted; some diffs are convention, e.g. sukun on ل of ال, noted below).

## Results
- **ichkil 1.1.0 (model v0.3.0, MIT code+weights per HF card read
  2026-12-24)**: DER 2.25% (5/222). Real errors: تَذُوُّبُ shadda,
  قِطْعَةِ case ending, فَيُبْرُدُ voice, فُقَاعَات shadda dropped
  (attested variant), غَرَامَات (loanword variant). Numbers sentence
  exact: يَغْلِي الْمَاءُ عِنْدَ 100 دَرَجَةٍ. 22.3MB ONNX, 7.8ms/call
  cached CPU, downloads+SHA-verifies model on first use, then offline.
  Strips existing diacritics before inference (QA = compare mode).
  Upstream claims DER 2.14–3.08% on WikiNews/MSA/Fadel — our 2.25%
  is consistent. Registered TESTED_NARROW 74.
- **text2tashkeel 6.1.0a3 (Apache-2.0 code; bundled rawi models,
  per-model license doc unreachable 404 on PyPI page)**: DER 5.41%
  (12/222), 10.2ms/call, 9.8MB bundled offline. Numbers sentence two
  real errors (يُغْلِي, دِرَجَةَ); case-ending errors نَافِعُ,
  الدَّرْسُ; alpha version. REJECTED by head-to-head numbers +
  per-model license opacity; revisit only if it beats ichkil on this
  sample with licenses itemized.
- **tashkeel-nano-1p1m**: research-only weights (Tashkeela/GPL data) —
  rejected at license gate, not tested.
- **MMS ctc-forced-aligner (word timestamps)**: weights CC-BY-NC-4.0 —
  rejected for monetized Reels at license gate, not tested. Per-word
  caption timing vs actual audio remains open (faster-whisper 72 route).

## Caveats (ichkil)
Training data itemized on card (Sadeed-Tashkeela, Tashkeela/Fadel,
Shamela, Hadith, Wikipedia, synthetic) but per-corpus rights not
itemized; author releases weights MIT. Use = external production tool
(second-opinion tashkeel QA on our own script before TTS; disagreement
flags a word for human/model review, never auto-overwrite). Not shipped
inside an app without a fresh data-rights review. Case endings remain
the weakest part (upstream admits; our errors confirm) — a flag is a
question, not a verdict.

## Verdict
Adopt ichkil as tashkeel second-opinion checker beside tashkeel_gate
(stdlib coverage check stays primary). Next captions step: wire
disagreement flag into script QA on a real Reel script and count true
catches vs false flags before any gate status.
