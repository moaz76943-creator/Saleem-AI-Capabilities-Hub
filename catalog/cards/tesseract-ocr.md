# Tesseract OCR (on-screen text extraction) — rank #82 overall

- **ID:** `tesseract-ocr` · **Type:** Tool · **Status:** TESTED · **Score:** 76
- **Domains:** video-reverse-engineering, reels, quality-gates, ai-models, reels-critique-repair · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** LSTM OCR engine, 100+ languages incl. Arabic (ara traineddata). Reverse-engineering use: extract burned-in captions/hook text from keyframes of successful Reels to learn structure (timing, word count, placement) - structural learning only, never copying protected content. Also a caption QA gate on our own frames.
- **Official source:** https://github.com/tesseract-ocr/tesseract
- **License:** Apache-2.0 code and tessdata models (LICENSE verified 2026-12-23; ~78k stars); Leptonica BSD-2-Clause · **Commercial rights:** allowed (Apache-2.0 code + Apache-2.0 tessdata models; Leptonica BSD-2-Clause; tesserocr wrapper MIT) · **Output rights:** yours (recognized text; source media rights separate)
- **License layers:** code=Apache-2.0 (Tesseract) + MIT (tesserocr wrapper) · weights=Apache-2.0 (tessdata/tessdata_fast traineddata, eng verified 2026-12-25) · data=Apache-2.0 traineddata; no other data · audio=n/a · fonts=n/a (reads rendered text, ships no fonts) · service=none - fully local/offline
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, Windows, macOS · **Hardware:** CPU-only CLI, light; Arabic accuracy on stylized captions unmeasured
- **Install:** isolated venv: pip install tesserocr==2.13.0 (manylinux wheel bundles Tesseract 5.5.4+Leptonica, no apt/root) + eng.traineddata from tesseract-ocr/tessdata_fast (sha256 7d4322bd2a7749724879683fc3912cb542f19906c83bcc1a52132556427170b2); rollback = delete venv
- **Recommended for:** hook/caption text extraction from keyframes; caption QA gate on own Reels
- **Avoid when:** copying protected content text verbatim into production; unpinned old versions (advisories)
- **Known limitations:** TESTED_NARROW: synthetic English frames only; no real Reel frame or Arabic ara test yet; Arabic RTL word order in output can reverse (known upstream issue); assumes bright caption text in y 49-65% band; dark-on-light needs inverted threshold; 2x-upscaling the caption crop destroys accuracy (3/7) - crop 1x + gray + threshold 170 is the tested recipe
- **Alternatives:** primary=manual keyframe reading · secondary=docling OCR (registered, weights gate) · offline=itself (local)
- **Fallback:** Manual reading of keyframes; library never auto-updates production. · **Rollback:** Remove isolated install; existing pipeline untouched.
- **Test results:** TESTED_NARROW 2026-12-25: isolated tesserocr 2.13.0 (bundles Tesseract 5.5.4) + eng.traineddata tessdata_fast sha256 7d4322bd; caption crop+gray+threshold170 read 7/7 planted frames exactly (clean/merged/wrong/karaoke/small/low-contrast/hook, ~0.13s) vs 3/7 for 2x-upscaled crop; merged/wrong caption defects exposed in reels_critique before/after. benchmarks/RESULTS-2026-12-25-tesseract-caption-ocr.md · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-21 · **Example:** python3 scripts/reels_critique.py reel.mp4 --expect-caption "Honey never spoils" --caption-at 3 --tessdata <dir-with-eng.traineddata> (مجرّب 2026-12-25: merged/wrong flagged, clean/karaoke pass, OCR missing = explicit defect)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
