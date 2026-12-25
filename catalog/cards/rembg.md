# rembg (background removal) — rank #177 overall

- **ID:** `rembg` · **Type:** Tool · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** images, design, reels, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-22
- **What it solves:** Python background-removal tool (ONNX models: u2net/isnet/birefnet family) for cutouts in thumbnails/design assets.
- **Official source:** https://github.com/danielgatis/rembg
- **License:** MIT code (LICENSE.txt verified 2026-12-22; 26,322 stars); model weights have separate per-model licenses - verify each before commercial use · **Commercial rights:** code allowed (MIT); each model weights license must be checked before commercial use · **Output rights:** yours (verify model terms)
- **License layers:** code=MIT code (LICENSE.txt verified 2026-12-22; 26,322 stars); model weights have separate per-model licenses - verify each before commercial use · weights=per-model separate licenses; default bria-rmbg CC-BY-NC non-commercial, u2net/u2netp Apache-2.0 · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux, Windows, macOS · **Hardware:** CPU-only feasible but slow/heavy (onnxruntime + model 40-170MB class - verify); test on 4vCPU budget before adoption
- **Install:** UNKNOWN - audit model licenses/sizes and pin versions before any install; isolated venv only
- **Recommended for:** thumbnail/design cutouts if a permissive model passes CPU test
- **Avoid when:** commercial output before model-license check; bulk processing before CPU timing
- **Known limitations:** model weights licenses vary; some models non-commercial; heavy deps; CPU inference may be slow; edge quality on hair/fine detail unverified
- **Alternatives:** primary=manual masking in design tool · secondary=UNKNOWN · offline=itself after model download
- **Fallback:** Use documented alternative in this entry; keep previous stable version. · **Rollback:** Remove installed copy / pin previous version; library never auto-updates production.
- **Test results:** License audit documented 2026-12-23: code MIT, default bria-rmbg CC BY-NC non-commercial forbidden; only u2net/u2netp Apache-2.0 or BiRefNet MIT allowed. CPU cost untested. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-29
- **Last activity:** UNKNOWN · **Example:** UNKNOWN

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
