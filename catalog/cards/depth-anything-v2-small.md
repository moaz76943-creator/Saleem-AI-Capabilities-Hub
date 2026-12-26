# Depth Anything V2 Small (ONNX depth parallax) — rank #90 overall

- **ID:** `depth-anything-v2-small` · **Type:** AI Model · **Status:** TESTED · **Score:** 74
- **Domains:** 3d-motion, reels, ai-models · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-26
- **What it solves:** عمق أحادي من صورة واحدة لبارالاكس 2.5D مستمر: على صورة عسل GOLDEN فصل نظيف (موضوع 0.918 مقابل خلفية 0.455)، حركة داخل الموضوع std 0.63px مقابل 0 لطبقتَي rembg، وخ seam أنعم (max grad 11.5 مقابل 19.6)؛ كلفة 99MB و6-7s/صورة CPU وسقف إدخال 308 (518 OOM).
- **Official source:** https://huggingface.co/onnx-community/depth-anything-v2-small
- **License:** Apache-2.0 Small code+weights ONLY (Base/Large/Giant CC-BY-NC-4.0 - never use) · **Commercial rights:** allowed for Small checkpoint (Apache-2.0); larger checkpoints non-commercial · **Output rights:** yours (depth maps of your own images)
- **License layers:** code=Apache-2.0 · weights=Apache-2.0 Small only, commercial yes; Base/Large/Giant CC-BY-NC-4.0 · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=none · fonts=none · service=local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local after pinned model download; cap input short side <=308 on this VM (518 OOM-killed)
- **Platforms:** Linux · **Hardware:** CPU only, no torch/GPU; fp32 ONNX 99MB; infer 5.5-6.2s/image warm at short-side 308 on this VM; 518 OOM-killed twice
- **Install:** Isolated /tmp venv onnxruntime 1.32.0 + pinned onnx-community/depth-anything-v2-small fp32 ONNX (sha256 afb6a5c2..df10c), tested 2026-12-25; delete venv+model to roll back
- **Recommended for:** Continuous depth parallax 2.5D from one Nano Banana/Flow still for post-GOLDEN candidate track; Softer seam than rembg 2-layer on hero stills
- **Avoid when:** locked GOLDEN factory renders (five tools only) until a judged >85 prototype adopts it; parallax amp >18px@1080; larger DA2 checkpoints (non-commercial)
- **Known limitations:** Small checkpoint ONLY is Apache-2.0; Base/Large/Giant CC-BY-NC-4.0 never use; input short side <=308 on this VM (518 OOM-killed twice); subject depth saturates: intra-subject motion small (std 0.63px); keep parallax amp <=18px@1080 to avoid edge-sliver stretch; one still tested (honey); no full-Reel judged prototype yet
- **Alternatives:** primary=rembg u2netp 2-layer 2.5D (locked GOLDEN factory method) · secondary=flat pan / HUD motion when depth seam defects appear · offline=itself after pinned model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-25-depth-parallax.md (intra-subject std 0.63px vs rembg 0.00; seam max grad 11.5 vs 19.6; 518 OOM) + benchmarks/RESULTS-2026-12-26-raymarch-steps-float.md (ray16 PSNR +0.7..0.9dB vs naive; float depth no gain; hybrid killed slower) · **Security:** REVIEWED narrow: ONNX data model in isolated venv, no repo code run, local images only · **Next review:** 2027-01-01
- **Last activity:** 2026-12-26 · **Example:** depth=infer(honey still @308 short side) -> subject 0.918 vs background 0.455; 2s/60f parallax amp<=18px@1080

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
