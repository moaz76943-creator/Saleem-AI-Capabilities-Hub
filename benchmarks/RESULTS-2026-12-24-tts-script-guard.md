# TTS script guard + Piper Arabic resolution — 2026-12-24 (14:26 cycle, voice-generation)

Capability 3 (correct, commercially licensed Arabic voice).

## New: templates/voice-generation/tts_script_guard.py (ours, MIT, stdlib)
Speakability lint before synthesis: digits/%/Latin runs/URL/emoji/markup
= defects; repeated word (same sentence only); breathless sentence
>25 words; missing terminal punctuation, parentheses, tatweel,
abbreviations = warnings. Complements tashkeel_gate (diacritics) and
voice_guard (rendered WAV).
Simulation: 300 clean scripts 0 false positives; 9 planted defect
types (digits, percent, Latin, URL, emoji, markup, repeat, breathless,
empty) caught 50/50 each. First generator repeated words adjacently
(189/300) and cross-sentence repeats flagged 22/300 — generator fixed
and guard now skips repeats across a sentence boundary; threshold kept.
Limit: synthetic; pronunciation/beauty human.

Also fixed voice_guard.py: `--script` now accepts a file path as well
as raw text (path-as-text silently counted 1 word -> false 0.23 w/s).

## Resolved pending: piper-tts TESTED 64 narrow, Arabic voice NOT commercial
Isolated venv piper-tts 1.9.2 (211MB, deleted after), voice
ar_JO-kareem-medium (63MB ONNX, 22050Hz): synthesized an 8-word
diacritized hook in ~9.2s wall incl. load -> 4.75s WAV, 1.87 words/s,
RMS -16.4 dBFS, head/tail silence 0.24/0.22s, max pause 0.07s.
voice_guard defect: peak = 1.000 full-scale (needs -1dB headroom).
License layers (verified 2026-12-24): engine GPL-3.0 (external tool
only); kareem voice fine-tuned from en_US-lessac (Blizzard 2013,
non-commercial/research) and its arabicttstrain dataset license is
unstated -> commercial = NOT APPROVED for monetized Reels/apps.
Card copy-paste fields (habibi deps/hardware) corrected.
Pending 69 -> 68, cap 69 -> 68.

## Discovery
github_stars voice-generation: top are registered (MoneyPrinterTurbo/
VoiceStudio/OpenMontage) or voice-cloning/no-Arabic (GPT-SoVITS,
Real-Time-Voice-Cloning, VoxCPM, ChatTTS, fish-speech) — waitlist only,
no addition (cap only decreases). daily_top_tools already updated today.
Registry 230 -> 231.
