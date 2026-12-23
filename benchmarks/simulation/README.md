# Simulation Lab

Parallel bounded trials on unified mini-samples (reel proxy, voice, caption, image, data). Results accumulate in results.jsonl; each round mutates best; stop on stable best or budget cap. Proxy metrics only - no audience/virality claim.

Run: `python3 scripts/simulate.py --rounds 2 --workers 2`
Critique: `python3 scripts/reels_critique.py <video>`
