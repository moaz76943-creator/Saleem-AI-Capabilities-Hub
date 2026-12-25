# RESULTS 2026-12-25 — Voice axis: mesm-tts (English commercial)

Incumbents: Kokoro-82M TESTED_NARROW 73 (92MB quantized, 0.5-0.9x RT under
load, Whisper-tiny s1 exact), chotu-tts TESTED_NARROW 70 (0.99MB, 4.2x RT),
Phonon-31m-en UNDER_REVIEW (teacher quality, install gate blocked),
Charon free quota (not commercial-approved).

## Candidate found live (2026-12-25)
mesm-tts (mesmertech, Show HN 2026-12-22): ten tiny English voices distilled
from Kokoro-82M af_heart (Heart, female — excluded by Saleem rules) and
Phonon-31m-en + phonon-voices (9 voices incl. male Miles/Trevor US,
Edwin/Hugh UK). LICENSE + NOTICE read in full: Apache-2.0 code+weights,
teachers all Apache-2.0, credits required, eSpeak NG GPL OOV fallback NOT
included. HF sha 40a3b2aa25ac9f1eea64b7ecb1da39891590820e.
Libra-TTS (0.3B, Apache-2.0, 16 languages incl. Arabic claim, 8 voices):
documented no-add this cycle — ONNX ~1.75GB, independent CPU test 30-60s per
short sentence under load; wrong weight class vs mesm/Kokoro for English
Reels. Arabic claim noted for a future Arabic-voice axis, unverified.

## Isolated test (existing onnxruntime, no install, no repo code run)
miles.onnx + trevor.onnx (5,340,540/5,340,541 bytes, sha256 ef9d59b4.../
ff8f8fba... verified against voices.json), tokenizer.json byte-identical to
Kokoro test, SAME manual IPA phoneme strings as Kokoro 2026-12-25-0144 test
(s3 body phoneme corrected), best of 3 runs, nice 10.

| voice/sentence | audio | synth best | RT | LUFS raw | head/tail silence |
|---|---|---|---|---|---|
| Miles s1 ice float | 3.08s | 0.190s | 16.2x | -23.9 | 0.126/0.674s |
| Miles s2 orange peel | 3.62s | 0.283s | 12.8x | -25.4 | 0.108/0.678s |
| Miles s3 body water | 3.50s | 0.287s | 12.2x | -23.4 | 0.001/0.601s |
| Trevor s1 | 3.20s | 0.224s | 14.3x | -22.3 | 0.001/0.704s |
| Trevor s2 | 3.80s | 0.286s | 13.3x | -26.1 | 0.089/0.650s |
| Trevor s3 | 3.62s | 0.287s | 12.6x | -21.9 | 0.123/0.605s |

gain_db from voices.json (Miles +2.8, Trevor +1.2) NOT applied; loudnorm to
-14 still required. Tail silence 0.60-0.70s must be trimmed (dead-air gate);
head silence near-zero to 0.126s, better than Kokoro 0.42s.

Whisper-tiny check (weak ASR, same as Kokoro test): Trevor s3 exact;
s1/s2 garbled for both voices ("flittered/flutes/fluids") where Kokoro s1 was
exact on identical phonemes — intelligibility below the Kokoro teacher on
this sample. s2 phonemes themselves carry the inherited "outer" defect.

## Head-to-head verdict (same sample)
- Speed/size: mesm 12-16x RT, 5.3MB/voice >> chotu 4.2x/0.99MB >> Kokoro
  0.5-0.9x/92MB. First route that makes Phonon-family male voices usable
  here without the blocked ptts install.
- Intelligibility (ASR proxy): Kokoro > mesm; human listening still decisive
  and pending for all three.
- mesm-tts TESTED_NARROW 72: replaces chotu as fast-draft candidate,
  does NOT replace Kokoro as quality candidate. No production adoption.
Next: misaki G2P route (Apache JS port in repo web/pv/frontend, OOV espeak
excluded) + human listening A/B Miles/Trevor vs Kokoro am_michael vs Charon.
Evidence: goals/goal/hidden_files/reels-tools-research/2026-12-25-0614-voice/
(test_mesm.py, run.log, whisper.log, mesm_*.wav, LICENSE/NOTICE/voices.json).
Sources: huggingface.co/mesmertech/mesm-tts (card+LICENSE+NOTICE read
2026-12-25), news.ycombinator.com/item?id=51000025.
