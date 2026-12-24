# arabic-voice template — tashkeel gate

`python3 templates/arabic-voice/tashkeel_gate.py script.txt` (or stdin).
Stdlib only, MIT (ours). Flags undiacritized words, tanween on ال,
shadda without vowel, and diacritic coverage < 0.85 before TTS synthesis.
PASS = safe to synthesize and listen; human listening stays the final judge.
Measured 2026-12-23: vocalized hook PASS coverage 0.923, same hook
undiacritized REJECT 0.0, one bare word REJECT 0.778, tanween-on-ال caught.
See `benchmarks/RESULTS-2026-12-23-tashkeel-gate.md`.
