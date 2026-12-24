# voice-generation template — TTS script guard

`python3 templates/voice-generation/tts_script_guard.py script.txt`
(or `--text "..."` / stdin). Stdlib only, MIT (ours). Checks the script
is speakable before any voice model runs: digits/%/Latin/URL/emoji/
markup defects, repeated word, breathless sentence >25 words, missing
terminal punctuation warning. Complements `templates/arabic-voice/
tashkeel_gate.py` (diacritics) and `voice_guard.py` (rendered WAV).
PASS = safe to synthesize and listen; human listening stays final.
Measured 2026-12-24: 300 clean scripts 0 false positives; 9 planted
defect types caught 50/50 each. See
`benchmarks/RESULTS-2026-12-24-tts-script-guard.md`.
