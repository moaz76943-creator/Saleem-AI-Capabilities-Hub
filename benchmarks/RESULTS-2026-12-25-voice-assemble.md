# Voice (English commercial): voice_assemble TESTED 80 — raw-clip silence fakes gaps, WPM and caption times (2026-12-25)

## External scan (live)
December-2026 commercial-safe TTS lists (ttsnavi re-checked 2026-12-11,
gpuwerk 2026-11-07) add no CPU-feasible challenger beyond what the
registry already holds: Ming-3.0-tts-0.5B MIT (highest permissive Elo,
but ~0.5B / under-3GB weights, GPU class), Dia2 / Sesame CSM-1B
Apache-2.0 (1B class), Qwen3-TTS 0.6B/1.7B and MOSS-TTS-Nano already
registered, LongCat/Spero GPU-rejected in earlier cycles, VoXtream3
NC rejected. Kokoro-82M stays the only tested CPU voice; Pocket 74 /
mesm 72 unchanged. Documented no-add for Ming/Dia2/Sesame (size class,
not license).

## Defect measured (current GOLDEN pipeline, render_v2 settings)
Same 10 honey sentences, Kokoro am_fenrir speed 0.88, raw clips +
declared 0.24s gaps + head 0.04 + tail 0.06:
- Every raw clip carries internal head silence mean 0.045s and tail
  silence mean 0.118s (max 0.212s).
- Effective inter-sentence silence: mean 0.408s, max 0.482s, sum
  3.68s — vs declared 0.24s each / 2.16s sum, and vs GOLDEN rule
  (cut >0.16 to 0.10-0.12, sum <=1.20s). Even a declared 0.11s gap
  would land at ~0.27s effective.
- Caption boundary error vs true speech: head mean 0.045s, tail mean
  0.118s, max 0.212s — beyond the 0.10s caption/voice drift gate,
  invisible because that gate compares captions to the same declared
  clip-boundary times.
- Old total 25.81s / 165 WPM wall looked GOLDEN-adjacent only because
  3.68s of it was silence.

## Applied: templates/voice-generation/voice_assemble.py
Trim each clip to voiced span (5ms RMS, -40 dBFS, 10ms pad), insert
exact gap (default 0.11s), exact head 0.04 / tail 0.25 (judge tail
band 0.20-0.30), emit voice-times with true onset/offset + WPM wall.

## Head-to-head (same clips, same sentences)
- Gaps: old effective mean 0.408 / max 0.482 / sum 3.68s -> new exact
  0.11 / sum 0.99s (passes GOLDEN sum <=1.20).
- Caption boundary error: old up to 0.212s -> new <=0.010s pad.
- Honest total at speed 0.88: 23.41s / 182 WPM — OUTSIDE GOLDEN
  (27.0-29.5s, 150-165 WPM). Speed probe (3 sentences, trimmed):
  0.88 -> est. total 23.4s; 0.80 -> 27.3s (~156 WPM, inside GOLDEN);
  0.76 -> 30.3s; 0.72 -> 31.5s. So the honey script needs speed
  ~0.80 with trimmed assembly, not 0.88 with padded silence.
Artifacts: goal hidden_files/reels-tools-research/2026-12-25-2044-voice/
(measure.py, test_assemble.py, voice-times-new.json).
Registry voice-assemble-check TESTED 80. Factory lock unchanged:
Kokoro stays the voice; this fixes its assembly arithmetic. Adopting
it in reel_factory changes total/WPM, so speed must be re-solved per
script (probe above) before the next GOLDEN render.
