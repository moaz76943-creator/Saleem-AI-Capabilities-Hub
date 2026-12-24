# Retention exit analyzer — 2026-12-24 (capability 5: measure + fix exit point)
- Simulation: 300 synthetic 32s curves, planted exit 4–25s (drop 0.10–0.20), background decay 0.002–0.012/s, seed 7.
- Result: biggest-step drop located planted exit within 1s in 300/300 (1.000).
- A/B same curve, exit drop 0.18 vs fixed 0.06 at 12s: mean retention 0.7567→0.8336, completion 0.564→0.684, winner B correct.
- Percent CSV + sparse points: parsed, warning emitted (median gap >2s = interpolated exit window).
- Limit: synthetic only; next = real per-second export from a published Reel. No virality claim.
