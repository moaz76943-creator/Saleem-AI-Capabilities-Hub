# Voice guard simulation — 2026-12-24 (arabic-voice, capability 3)

Tool: `templates/arabic-voice/voice_guard.py` (stdlib, MIT, ours).
Question: can rendered Arabic narration be screened before mixing for
clipping, level, dead head/tail, internal dead air, DC, and artificial
speed (words/s vs script)?

Method: synthetic voice-like bursts (8 kHz), 300 good files
(2.0–3.2 words/s, varied amp/head/tail), 8 planted defect types ×50.

Results:
- Good: 3/300 false positives — generator artifact: last burst ends
  early so measured tail exceeded the planted tail by up to ~0.35 s;
  the guard measured the file correctly. Documented, not hidden.
- Planted: clipping 50/50, too quiet 50/50, leading silence 50/50,
  trailing silence 50/50, internal pause 0.9 s 50/50, DC 50/50,
  too fast (5 wps) 50/50, too slow (1 wps) 50/50.
- Example good file: peak 0.350, RMS -16.7 dBFS, 2.62 words/s, pass.

Limits: synthetic only; RMS is a proxy, not true LUFS; pronunciation /
tashkeel remain human-listening judgment. Next: run on a real Reel
voice WAV with its script before mixing and record defects found.
