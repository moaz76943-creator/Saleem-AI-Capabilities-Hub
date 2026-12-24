# SFX guard simulation — 2026-12-24 (sfx-clean cycle 09:26)

Tool: templates/sfx-clean/sfx_guard.py (stdlib, MIT ours). Gap: our SFX are
generated and measured, but nothing checked an arbitrary SFX wav before
mixing — clipping, peak competing with the Arabic voice, sustained tonal
energy reading as music, late head silence, or masking at placement.

Simulation: 300 good variants (our pop/tick/whoosh/ding, gain -6..+3 dB)
-> 0 false positives. Planted defects, 100 each, all detected: clipping,
peak -2 dBFS, 1.2 s tonal, 0.5 s flat tonal, 200 ms head silence, DC
offset 0.08, tail silence. Masking: loud whoosh (RMS -21.4) over voice
(RMS -26.2) flagged; same whoosh at -24 dB peak passed.
Pitch strength (autocorrelation): whoosh 0.083, pop 0.732, ding 0.975 but
decaying so it passes; flat tone >0.85 with flat envelope is flagged.
First version used ZCR regularity and false-flagged our own low-passed
whoosh every time — replaced before scoring, per misuse-before-judgment.
Limit: synthetic only; "reads as music" final judge is a human ear.
Next: run on every SFX placed in a real Reel with --voice/--at.

Pending resolved same cycle: aiogram TESTED 70 narrow — isolated venv
aiogram==3.22.0 (MIT, 45 MB, 19 packages, deleted): Dispatcher+Router+
CommandStart handler registered offline; no live bot/token tested. Its
card had copy-paste wrong fields (Apache-2.0/hyperframes/ffmpeg) — fixed.
Kenney UI Audio clone was refused by the execution-risk check and deleted
untested; stays UNDER_REVIEW, no removal. Waitlist (pending cap full):
wyzowl/sfx-kit CC0 320 SFX, romainsimon/uisfx MIT — test after cap drops.
Discovery fix: github_stars sfx-clean topics sound-effects+audio returned
transformers/TTS (0/10 relevant); now sound-effects+sfx, earshot top.
