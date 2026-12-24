# Cut guard simulation — 2026-12-24 (transitions cycle 08:26)

Tool: templates/transitions/cut_guard.py (stdlib, MIT ours). Gap: transition
tools registered, but nothing checked a cut against sentence/caption timing —
a sentence cut by a transition is a zero-defect-order rejection.

Simulation (seed 24): 300 good plans (8 sentences, cuts 0.25–0.5s after
sentence end) -> 0 false positives. Planted defects, 100 each, all detected:
cut inside sentence, tail 0.05s (<0.18), caption crossing cut, caption 0.4s
before speech, flash scene 0.4s, loop tail 0.2s. WAV RMS: quiet cut 0.0 vs
speech cut 0.259 (threshold 0.03).
Limit: trusts input sentence/caption timings; human listening remains final.
Next: run on a real Reel plan + voice wav before scheduling.
