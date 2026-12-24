# Arabic commercial voice axis — 2026-12-24 20:14

Gap: no commercially-approved Arabic Reel voice (Hamed/Charon quota+terms
unverified; Audar/Habibi/SILMA pending listening). Live search found 5
unregistered candidates; none was in the registry (searched voxcpm/moss/
chatterbox/libra/styletts = 0 hits).

## Head-to-head on declared cards (model_guard.py, reels use, CPU-only, 6GB RAM, Arabic required)
Sizes for Chatterbox/Libra/Audar are ESTIMATED from params; guard checks the
declared card, not its truth.
- **MOSS-TTS-Nano PASS** — 0.1B, 0.24GB checkpoint, ar+en+de in 20 languages,
  Apache-2.0 code (LICENSE read) + Apache-2.0 weights (HF card), ONNX CPU
  path without PyTorch (upstream claim: 4-core streaming). Wider than Audar
  (custom license, 553M) on license clarity + size + German; narrower on
  Arabic-first focus. Added UNDER_REVIEW, no score (pending 63→64/64).
- **VoxCPM2 FAIL guard** — Apache-2.0 ar, but 2B/5.0GB, ~8GB VRAM, CUDA path:
  gpu_required + size >80% RAM on this CPU VM. Waitlist for GPU only, no slot.
- **StyleTTS2-76M-Arabic FAIL guard** — Apache weights claim but corpus
  license discrepancy (CC BY 4.0 declared vs older commercial-agreement
  notice in archive, per its own card): commercial not explicit. Rejected
  until corpus rights settle.
- **Chatterbox Multilingual V3 PASS card, waitlist** — MIT code+weights, ar in
  23 languages, 500M torch; but retired/unmaintained since 2026-08 (upstream
  README via secondary sources), watermarking, cloning-centric. No slot:
  MOSS is smaller, maintained, ONNX.
- **Libra-TTS PASS card, waitlist** — Apache-2.0 307M ONNX ar/en/de, but
  single-author, distilled from Qwen3-TTS (which itself lists no Arabic),
  Arabic quality entirely unproven. No slot.

## Test attempt — blocked, honestly
Isolated clone of OpenMOSS/MOSS-TTS-Nano (commit dc75ef9, 2026-11-28) failed
the execution-risk check; per safety rule nothing was run/installed/imported
and the clone was deleted. Synthesis sample NOT produced; no score claimed.
Next: same diacritized hook sample (MOSS vs Audar vs Habibi-MSA) in an
approved sandbox route, then human listening — pronunciation is a human gate.

Registry 267→268, under-review 64/64, validate 0 errors, unittest 42 OK.
Sources: github.com/OpenMOSS/MOSS-TTS-Nano, huggingface.co/OpenMOSS-Team/
MOSS-TTS-Nano-100M, huggingface.co/openbmb/VoxCPM2,
huggingface.co/adlinga/styletts2-76m-arabic (all read 2026-12-24).
