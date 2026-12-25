# Voice (English commercial): phoneme_guard TESTED 80 — espeak heteronym defects in the Kokoro pipeline (2026-12-25)

## Gap found live
Our Kokoro pipeline (kokoro-onnx) phonemizes with espeak-ng (GPL, external
tool only), NOT misaki — Kokoro's own Apache-2.0 G2P (hexgrad/misaki,
fallback=None reports unknown words instead of guessing). misaki 0.9.4
wheel (3.6MB) failed the execution-risk check on download, deleted unrun,
documented no-add until a permitted route exists; its unk-reporting lesson
was applied independently below. MeloTTS MIT documented no-add (stale deps
do not install on Python 3.12/3.13, ~208MB checkpoint + ~440MB BERT,
voice/data provenance unstated, vs Kokoro 92MB/Pocket tested). Spero-1 and
LongCat-AudioDiT2 Apache/MIT but 8-16GB GPU class — rejected for CPU
factory. VoXtream3 weights CC BY-NC — rejected at license gate.
Tiny Voca remains owner-banned, not re-proposed.

## Measured defects (current pipeline, am_michael path phonemes)
espeak silently picks wrong heteronym readings: read-past ɹˈiːd (want
ɹˈɛd), lead-metal lˈiːd (lˈɛd), close-verb klˈoʊs (klˈoʊz), bass-fish
bˈeɪs (bˈæs), minute-adj mˈɪnɪt (maɪnjˈuːt), content-adj stress wrong.
Also $5 -> "dollar five", kg -> letter names kˌeɪdʒˈiː, Dr./U.S. pause
periods. Digits/% measured CORRECT (100, 3.5, 50%, 2026, 32 degrees) —
allowed. ASR/WER cannot catch heteronyms (identical spelling), so no
existing gate (tts-script-guard, ASR WER<=2%) sees this defect class.

## Applied: templates/voice-generation/phoneme_guard.py
Fail-closed: heteronym-risk word (21 listed) without declared intended
phonemes = defect; declared but phonemizer gave the other variant =
defect + corrected phoneme string for is_phonemes synthesis; currency
symbols and unit abbreviations = defect (write out). "does" excluded
after false-firing on the real honey hook.

## Head-to-head (same sentences, same phonemizer)
- Planted defects 8: old pipeline 0/8 caught (no gate), phoneme_guard
  8/8 (5 wrong-variant corrections, $5, kg, 1 undeclared).
- Clean real honey script 6/6 PASS after does-exclusion.
- Correction proof: lead wrong 1.56s vs corrected lˈɛd 1.45s audio,
  not identical — corrected phonemes synthesize through Kokoro.
Artifacts: goal hidden_files/reels-tools-research/2026-12-25-1514-voice/
(test_phoneme_guard.py). Registry phoneme-guard-check TESTED 80.
Factory lock unchanged: Kokoro stays the voice; this gates its input.
