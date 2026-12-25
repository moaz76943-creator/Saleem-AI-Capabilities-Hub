# Tesseract OCR (on-screen text extraction) — rank #159 overall

- **ID:** `tesseract-ocr` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** video-reverse-engineering, reels, quality-gates, ai-models, reels-critique-repair · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** LSTM OCR engine, 100+ languages incl. Arabic (ara traineddata). Reverse-engineering use: extract burned-in captions/hook text from keyframes of successful Reels to learn structure (timing, word count, placement) - structural learning only, never copying protected content. Also a caption QA gate on our own frames.
- **Official source:** https://github.com/tesseract-ocr/tesseract
- **License:** Apache-2.0 code and tessdata models (LICENSE verified 2026-12-23; ~78k stars); Leptonica BSD-2-Clause · **Commercial rights:** allowed (Apache-2.0, incl. embedding with notices) · **Output rights:** yours (recognized text; source media rights separate)
- **License layers:** code=Apache-2.0 code and tessdata models (LICENSE verified 2026-12-23; ~78k stars); Leptonica BSD-2-Clause · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, Windows, macOS · **Hardware:** CPU-only CLI, light; Arabic accuracy on stylized captions unmeasured
- **Install:** UNKNOWN - pinned distro/package build with checksum, isolated
- **Recommended for:** hook/caption text extraction from keyframes; caption QA gate on own Reels
- **Avoid when:** copying protected content text verbatim into production; unpinned old versions (advisories)
- **Known limitations:** Arabic RTL word order in output can reverse (known upstream issue); stylized/colored karaoke text may degrade accuracy; needs per-language traineddata install; 2026-12-23: not installed/run in this CPU env during critique test; no intelligence score claimed
- **Alternatives:** primary=manual keyframe reading · secondary=docling OCR (registered, weights gate) · offline=itself (local)
- **Fallback:** Manual reading of keyframes; library never auto-updates production. · **Rollback:** Remove isolated install; existing pipeline untouched.
- **Test results:** NOT TESTED 2026-12-23: documented only, no score. Next: Arabic caption frames (Cairo/Tajawal bold, karaoke highlight) accuracy vs ground truth. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-21 · **Example:** OCR hook frame + caption frames from a Reel contact sheet; verify our burned captions match script

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
