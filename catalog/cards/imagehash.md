# ImageHash (perceptual image hashing) — rank #56 overall

- **ID:** `imagehash` · **Type:** Library · **Status:** TESTED · **Score:** 78
- **Domains:** hooks, quality-gates, video-reverse-engineering · **Evidence:** TESTED_LOCAL · **Last verified:** 2026-12-23
- **What it solves:** Perceptual hash (pHash/dHash/aHash/colorhash) hamming distance between frames: cheap proxy for visual meaning change in the first 2s hook and every ~2s. 3,900 stars, pushed 2026-12-13 (GitHub API 2026-12-23).
- **Official source:** https://github.com/JohannesBuchner/imagehash
- **License:** BSD-2-Clause (GitHub SPDX + PyPI license field verified 2026-12-23; version 5.0.3) · **Commercial rights:** allowed (BSD-2-Clause) incl. shipping in app with notice · **Output rights:** yours
- **License layers:** code=BSD-2-Clause (verified 2026-12-23) · weights=none (no model) · data=none · audio=none · fonts=none · service=none (local library)
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** CPU trivial: 5 synthetic 540x960 frames hashed in 203ms (2026-12-23 isolated venv)
- **Install:** pip install imagehash==5.0.3 in isolated venv (tested 2026-12-23, venv deleted after)
- **Recommended for:** hook static-risk gate: phash distance over first 2s; meaning-change curve every ~2s vs exit-point analytics
- **Avoid when:** as sole quality gate; human/Gemini judgment and real retention decide
- **Known limitations:** proxy only: measures pixel-structure change, not comprehension or retention; luminance hashes ignore color (use colorhash alongside); threshold for 'meaning changed' uncalibrated on real Reels
- **Alternatives:** primary=pyscenedetect + ffmpeg scene score (registered, TESTED) · secondary=scikit-image SSIM (BSD-3-Clause verified 2026-12-23, 6,663 stars; not registered: heavier deps and worse brightness/caption discrimination in 2026-12-23 A/B) · offline=itself (local)
- **Fallback:** Keep pyscenedetect/ffmpeg scene detection; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** ISOLATED TEST 2026-12-23 (synthetic 540x960 frames, venv deleted): pHash hamming A->caption-change 12/64, A->object-moved 28/64, A->new-scene 38/64, A->brightness-only 2/64; 5 frames 203ms. A/B vs scikit-image 0.26.0 SSIM same frames: SSIM missed caption change (0.9751) and false-alarmed on brightness (0.8573) = pHash better meaning-change proxy and far lighter. No score: synthetic only, real-Reel retention correlation unmeasured. PROMOTED TESTED 78 on 2026-12-23 (ready-templates cycle): same A/B evidence; score capped <81 because synthetic frames only and retention correlation unmeasured; excellent candidate kept, not removed for non-use. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-13 · **Example:** pip install imagehash==5.0.3 (isolated venv); from PIL import Image; import imagehash; d=imagehash.phash(Image.open('frame_a.png'))-imagehash.phash(Image.open('frame_b.png'))  # hamming/64: caption-change 12, object-moved 28, new-scene 38, brightness-only 2 (2026-12-23 synthetic A/B; calibrate threshold on real Reels before gating)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
