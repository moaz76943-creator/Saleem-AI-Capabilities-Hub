# RESULTS 2026-12-25 — Voice axis: Pocket TTS (English commercial)

Incumbents: Kokoro-82M TESTED_NARROW 73 (factory-locked by Saleem 2026-12-25,
92MB, 0.5-0.9x RT under load, manual-G2P defect, head silence 0.42s),
mesm-tts TESTED_NARROW 72 (5.3MB/voice, 12-16x RT, Whisper-tiny garbled).

## Candidates found live (2026-12-25)
- Pocket TTS (Kyutai, 100M, CPU): weights CC-BY-4.0 (commercial with
  attribution), code MIT; ungated repo kyutai/pocket-tts-without-voice-cloning
  verified via HF API (gated=false, license cc-by-4.0, male embeddings
  marius/jean/javert/michael/george...). Training-data taint documented by a
  third-party audit: 4/8 corpora NC/research-only, weights CC-BY regardless —
  legal risk note, not a clean Apache chain like Kokoro/mesm.
- Chatterbox Nano (Resemble, 110M, MIT): documented no-add — retired/
  unmaintained since 2026-08, PerTh watermark in official path, community
  ONNX ~547MiB, cloning-default voice; no advantage over Kokoro/Pocket here.
- sanoTTS: REJECTED (GPL-3.0 project, commercial by email inquiry).
- tiny-voca-english: REJECTED (Tiny Voca family banned by Saleem).

## Isolated test (venv, sherpa-onnx 2.0.4 Apache-2.0 wheel 5.2MB,
csukuangfj2/sherpa-onnx-pocket-tts-int8-2026-01-26, 198MB int8 set,
reference voice bill_boerst male voice-zero CC0 10.8s, num_threads=2,
SAME 3 hook sentences as Kokoro/mesm tests, text-in, best of 2)
| sentence | audio | gen best | RT | peak/rms | head/tail | WPM |
|---|---|---|---|---|---|---|
| s1 ice float | 2.56s | 3.54s | 0.72x | 0.249/0.034 | 0.000/0.167s | 211 |
| s2 orange peel | 2.48s | 2.63s | 0.94x | 0.246/0.036 | 0.000/0.113s | 169 |
| s3 body water | 2.24s | 2.22s | 1.01x | 0.296/0.050 | 0.000/0.187s | 214 |

Whisper-tiny (same weak ASR as prior tests, numpy-fed after PyAV mismatch):
s1 "All right, does ice float on water instead of sinking?" s2 exact minus
"Why?", s3 "Our body is mostly water, even your bones." — intelligibility
clearly above mesm (garbled s1/s2 both voices), comparable to Kokoro.

## Head-to-head verdict
- Intelligibility (ASR proxy): Pocket ≈ Kokoro > mesm.
- Frontend: Pocket text-in (SentencePiece) — no manual-G2P defect Kokoro/mesm share.
- Head silence: Pocket 0.000s < mesm ≤0.126s < Kokoro 0.42s (hook-safe).
- Speed/size: mesm 12-16x/5.3MB >> Pocket 0.7-1.0x/198MB ≈ Kokoro 0.5-0.9x/92MB.
- License chain: Kokoro/mesm Apache clean > Pocket CC-BY + NC-data taint note.
- WPM 169-214 too fast vs factory 150-165; speed param exists, untested.
- pocket-tts TESTED_NARROW 74: strongest Kokoro challenger/backup measured,
  does NOT replace the Saleem-locked factory voice. Adoption needs human
  listening A/B vs Kokoro am_michael + speed-control test + attribution line.
Artifacts: goals/goal/hidden_files/reels-tools-research/2026-12-25-1044-voice/
(test_pocket.py, pocket_bill_s*.wav, hf-*.json; venv+model deleted after test).
Sources: huggingface.co/kyutai/pocket-tts-without-voice-cloning (API),
csukuangfj2/sherpa-onnx-pocket-tts-int8-2026-01-26 (README+LICENSE read),
kyutai/tts-voices voice-zero, github.com/kyutai-labs/pocket-tts.
