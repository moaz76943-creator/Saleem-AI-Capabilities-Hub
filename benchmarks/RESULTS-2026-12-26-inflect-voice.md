# RESULTS 2026-12-26 — Voice axis: Inflect-Micro-v2 TESTED_NARROW 76; Nabra rejected (female-only)

Axis: commercial voice (English-only production order; Arabic candidates
checked too). Same 3 hook sentences as Kokoro/Pocket/mesm/Kitten/Arbo cycles.
Isolated venv, factory untouched (Kokoro locked, Muse 4 engine).

## Candidates found live (2026-12-26)
- Nabra-82M (oddadmix, Kokoro fine-tune, MSA, Apache-2.0): single voice
  `af_msa` FEMALE — rejected at Saleem's no-female-voice gate, no test.
  Egyptian/Saudi variants same family; da7ee7 male Egyptian has unstated
  dataset license — rejected at commercial gate. Piper ar_JO-kareem verdict
  stands (lessac-NC chain).
- Rumble-2-Flash: ASR, not TTS — wrong domain.
- Inflect-Micro-v2 (Owen Song, 9.36M params): fixed synthetic English MALE
  voice, Apache-2.0 code+weights, official ONNX repo
  owensong/Inflect-Micro-v2-ONNX (ungated, 37.8MB total graphs), speed
  0.5-2.0 + variation + seed controls, 24kHz. Frontend phonemizer/espeak-ng
  = GPL-3.0 seam (external tool only, never shipped). Training corpus
  private/undisclosed (DATA_AND_VOICE.md read) — provenance taint note,
  weaker than Kokoro's clean chain, comparable class to Pocket's.

## Isolated test (venv, sha256-verified graphs vs checksums.sha256, CLI per sentence)
| sentence | speed | audio | gen incl. startup | RT | peak/rms | head/tail | WPM |
|---|---|---|---|---|---|---|---|
| s1 ice float | 1.0 | 2.78s | 2.59s | 1.07x | 0.486/0.070 | 0.242/0.077s | 194 |
| s1 ice float | 0.85 | 3.20s | 3.41s | 0.94x | 0.483/0.069 | 0.268/0.060s | 169 |
| s2 orange peel | 1.0 | 3.58s | 4.17s | 0.86x | 0.414/0.050 | 0.318/0.047s | 151 |
| s3 body water | 1.0 | 2.74s | 3.19s | 0.86x | 0.543/0.073 | 0.183/0.052s | 175 |

Whisper-tiny (same gate as prior cycles, numpy-fed): ALL 3 EXACT —
s1 "Why does ice float on water instead of sinking?", s2 exact incl. "Why?",
s3 exact. First candidate to pass 3/3 exact on this gate.

## Head-to-head verdict (same sentences)
- Intelligibility (ASR proxy): Inflect 3/3 exact > Pocket near-exact >
  Kokoro s1 exact > mesm/Arbo garbled.
- Size: Inflect 37.8MB < Kokoro 92MB < Pocket 198MB (mesm 5.3MB still king).
- Speed control: measured working (194->169 WPM at 0.85; factory 150-165
  reachable ~0.8) — Pocket/Kokoro speed untested here.
- Head silence defect: 0.18-0.32s (Pocket 0.000 best, Kokoro 0.42 worst);
  needs trim in assembly, hook-risk if untrimmed.
- RT ~0.9-1.1x incl. per-process startup ≈ Kokoro/Pocket class.
- License: Apache-2.0 weights > Pocket CC-BY; data provenance undisclosed
  < Kokoro clean. espeak GPL frontend seam external-only.
- inflect-micro-v2 TESTED_NARROW 76: strongest measured Kokoro challenger
  on clarity+size+speed-control. Does NOT replace locked factory voice:
  adoption needs human listening A/B vs Kokoro am_michael + head-trim +
  Saleem decision. Spec handed to Muse 4 via registry; no factory change.
Artifacts: goals/goal/hidden_files/reels-tools-research/2026-12-26-1414-voice/
(test_inflect.py, asr.py, inflect_s*.wav; venv+model+hf deleted after test).
Sources: huggingface.co/owensong/Inflect-Micro-v2 (+ -ONNX, API+cards+
DATA_AND_VOICE+checksums read 2026-12-26), oddadmix/Nabra-82M-v0.1 card.
