# ModCluster scene-cut detector (int8 ONNX) — rank #292 overall

- **ID:** `modcluster-scenecut` · **Type:** Model · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** editing, quality-gates · **Evidence:** TESTED · **Last verified:** 2026-12-25
- **What it solves:** 1.35MB int8 ONNX per-frame none/hard/gradual classifier (48x27). REJECTED head-to-head vs ffmpeg scdet thr=5 on planted + real Reel: equal hard cuts, worse false alarms, gradual class fires halos around cuts and in-shot 2.5D motion.
- **Official source:** https://huggingface.co/davolu/modcluster-video-suite
- **License:** Apache-2.0 (LICENSE read 2026-12-25); weights data chain ClipShots/AutoShot/Pexels unclear · **Commercial rights:** Apache-2.0 code/weights claimed; upstream data terms unverified - do not ship · **Output rights:** yours
- **License layers:** code=Apache-2.0 · weights=Apache-2.0 claimed, data chain unclear · data=ClipShots/AutoShot/Pexels - UNKNOWN terms · audio=none · fonts=none · service=none
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local, no quotas
- **Platforms:** Linux (Python+ffmpeg) · **Hardware:** light CPU (onnxruntime, 48x27 frames); 10.6s per 774f Reel measured 2 threads
- **Install:** none - rejected; test artifact deleted after benchmark, do not install
- **Recommended for:** UNKNOWN
- **Avoid when:** any cut/transition gating on our Reels - measured worse than scdet
- **Known limitations:** gradual class unusable on 2.5D motion; flash/pan false hard cuts; landscape 48x27 input squashes vertical
- **Alternatives:** primary=ffmpeg scdet thr=5 + shot-list-guard-check TESTED 80 · secondary=PySceneDetect TESTED 82 · offline=manual frame scrub
- **Fallback:** manual waveform scrub at cut points. · **Rollback:** Delete template folder; no state.
- **Test results:** benchmarks/RESULTS-2026-12-25-shot-list-guard.md: planted 10 events vs truth 4 cuts+flash+pan negatives; scdet thr=5 exact; gradual 31 runs planted / 66 runs honey-golden-v2 · **Security:** REVIEWED · **Next review:** 2027-01-01
- **Last activity:** 2026-12-14 · **Example:** REJECTED 2026-12-25: see benchmarks/RESULTS-2026-12-25-shot-list-guard.md

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
