# Tesseract caption OCR — isolated test 2026-12-25 (TESTED_NARROW 76)

Domain rotation: reels-critique-repair. Gap (capability 5 measure/repair +
2 hook understood instantly): `scripts/reels_critique.py` was blind to
burned-caption text — merged words ("Honeynever") and wrong words passed
every pixel/audio check. Tesseract was the oldest resolvable UNDER_REVIEW
in this domain (openmontage/rea-video are heavy agent frameworks already
audited, not caption gates).

## Setup (isolated /tmp, no system install, deleted after)
- `pip install tesserocr==2.13.0` in a venv (49MB): the manylinux wheel
  bundles Tesseract 5.5.4 + Leptonica 1.87.0, so no apt/JDK/root needed
  (apt has no package lists in this VM — `apt-get download` fails).
- `eng.traineddata` from official `tesseract-ocr/tessdata_fast` (4.1MB,
  sha256 7d4322bd2a7749724879683fc3912cb542f19906c83bcc1a52132556427170b2).
- License layers: Tesseract code Apache-2.0, tessdata models Apache-2.0,
  Leptonica BSD-2-Clause — commercial use explicit, CPU-only, offline.
  tesserocr wrapper MIT. No network at runtime, no private data.

## Sample (same for every method)
7 synthetic 1080x1920 caption frames, white/yellow bold text with black
outline on a noisy gradient, caption band y≈1020: clean, merged-words,
wrong-word, karaoke-highlight, small (30px), low-contrast, hook line.
Ground truth known by construction.

## Result — preprocessing decides, not the engine
| method | exact reads | note |
|---|---|---|
| full frame | 5/7 | karaoke word dropped, merged read as-is |
| caption crop, 2x upscale | 3/7 | wrong/small read empty, low-contrast garbled |
| caption crop 1x | 5/7 | small empty, low-contrast conf 46 |
| **crop + gray + threshold 170** | **7/7** | conf 93–96, ~0.13s/frame |

Merged frame reads back "Honeynever spoils" and wrong-word reads "Honey
never boils" — i.e. OCR faithfully exposes both defects against the
script line instead of normalizing them away.

## Applied in critique (before/after, same synthetic reels)
`reels_critique.py --expect-caption "Honey never spoils" --caption-at 3
--tessdata <dir>`: before, merged-caption reel had no caption defect;
after, merged and wrong-word reels are flagged with the exact read-back,
clean and karaoke reels pass with no caption defect, and missing
tesserocr/tessdata is an explicit defect (never a silent pass). Locked
by `CritiqueCaptionOcr` unit test (pure word matcher).

## Limits (why NARROW, why 76)
Synthetic frames only — no real Reel frame yet; English only (Arabic
ara traineddata untested, RTL order is a known upstream issue); assumes
bright caption text in the y 49–65% band (our caption zone); dark-on-light
captions would need inverted threshold. Next: run on a real GOLDEN frame
and an Arabic frame before any score rise.
