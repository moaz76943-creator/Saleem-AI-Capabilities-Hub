# Silero VAD (voice activity detection) — rank #52 overall

- **ID:** `silero-vad` · **Type:** Model · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** audio, arabic-voice, reels, quality-gates, video-reverse-engineering, hooks, ai-models, reels-critique-repair · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Pre-trained VAD for trimming silence / segmenting speech before alignment. 10,962 stars 2026-12-23. PyPI base package still requires torch; onnx-cpu extra adds onnxruntime.
- **Official source:** https://github.com/snakers4/silero-vad
- **License:** MIT (LICENSE verified 2026-12-23, code+model as shipped in repo) · **Commercial rights:** allowed (MIT) as documented; re-verify model file provenance before shipping in app · **Output rights:** yours
- **License layers:** code=MIT (LICENSE verified 2026-12-23, code+model as shipped in repo) · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** CPU; torch dependency heavy, ONNX route preferred; unmeasured
- **Install:** UNKNOWN - pinned version isolated, prefer ONNX model file with checksum over torch stack
- **Recommended for:** A/B silence trimming vs ffmpeg on Arabic voiceover
- **Avoid when:** when ffmpeg silencedetect already meets the measured need
- **Known limitations:** torch weight for a tiny model; Arabic speech segment accuracy unmeasured; 2026-12-23: not installed/run in this CPU env during critique test; no intelligence score claimed
- **Alternatives:** primary=ffmpeg silencedetect/auto-editor (registered) · secondary=sherpa-onnx VAD · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** NOT TESTED 2026-12-23: documented only, no score. Next: ONNX model pinned+checksum on synthetic speech/silence vs ffmpeg silencedetect, boundary error ms. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** detect speech segments to cut >0.22s silence without clipping sentence starts

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
