# RESULTS 2026-12-25 — templates/skills/MCP axis: render receipt gate

## Candidates found live (web/GitHub search 2026-12-25)
- kinocut 2.4.0 (Apache-2.0, PyPI, formerly mcp-video) — guardrailed FFmpeg MCP, 206 tools, "Video Receipt" records what ran, overwrite protection, black/silence/loudness gates. Wheel (1.7MB, provenance) downloaded isolated but FAILED our environment execution-risk check -> deleted unrun, NOT adopted, documented no-add. Overlap anyway: our guards + video-qa-mcp + takecheck cover its QC; receipt idea adopted below.
- ffmpeg-skill (kajisho5, MIT, 41 tools + contract + MCP) — already in registry QUARANTINED since 2026-12-22 (npm package failed execution-risk check; owner approval required before processing). Not processed this cycle.
- shortsforge (MIT, zero deps, JSON->canvas Shorts) REJECTED: generated music bed (zero-music rule) + flat gradient/icon canvas (banned format).
- motion-video-styles (MIT agent skill, HTML+GSAP) REJECTED: pastel/neon/blueprint flat styles (banned), faster-whisper+QVox overlap, no photoreal path.
- yubraaj11/ffmpeg-mcp (MIT, 16 stars) + MakeMyClip/editor (MIT) documented no-add: beat/music features irrelevant, talking-head transcript editing not our assembly, overlap with tested guards.

## Applied lesson: render_receipt.py (system-gate)
Gap no guard covered: judging/scheduling a STALE render after inputs changed, or a swapped output. shortform-qc checks file properties; publisher gate checks judged hash; neither checks output-vs-inputs freshness.
`hidden_files/system-gate/render_receipt.py make OUT INPUT... -o receipt.json` records sha256+mtime of output and every input + ffprobe facts; `verify` fail-closed on: output hash mismatch (swapped), input hash changed, input newer than output, missing input/output, no audio stream, A/V drift >0.15s.

## Head-to-head (planted defects, same files; old method = no receipt, 0/5 caught)
- Good synthetic 540x960 2s + 2 inputs: PASS, verify unchanged PASS.
- Input content changed after render: FAIL (hash + newer). Input only touched newer: FAIL. Output swapped for no-audio file: FAIL (hash + no audio). No-audio output at make: FAIL. Missing input: FAIL. 5/5 defects caught, good passes.
- Real file: honey-golden-v1.mp4 with script.txt + voice-golden.wav + captions-golden.ass -> DEFECTS none (output 06:45 newer than all inputs, audio present, no drift).
- Note: rewriting an input with identical content still fails on mtime — fail-closed by design; re-render or re-make receipt deliberately.

## Verdict
Adopt render_receipt as mandatory pre-judgment step: make receipt at render finish, verify before sending to «الصور» and before scheduling. Registry unchanged (kinocut documented no-add; no score without a run test).
