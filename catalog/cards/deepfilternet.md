# DeepFilterNet (speech enhancement) — rank #143 overall

- **ID:** `deepfilternet` · **Type:** Model · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** audio, arabic-voice, reels, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Noise suppression via deep filtering for recorded voice cleanup. 5,277 stars 2026-12-23. PyPI deepfilternet 0.5.6; model weights license to verify separately.
- **Official source:** https://github.com/Rikorose/DeepFilterNet
- **License:** MIT OR Apache-2.0 dual (LICENSE verified 2026-12-23); weights separate gate · **Commercial rights:** code allowed (MIT/Apache-2.0); verify weights before commercial use · **Output rights:** yours (weights license may restrict)
- **License layers:** code=MIT OR Apache-2.0 dual (LICENSE verified 2026-12-23); weights separate gate · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** CPU inference claimed; unmeasured; numpy<2 pin
- **Install:** UNKNOWN - pinned deepfilternet==0.5.6 isolated; audit deepfilterlib binary wheel
- **Recommended for:** A/B denoise on noisy synthetic speech
- **Avoid when:** clean TTS output that needs no denoising
- **Known limitations:** Arabic speech artifacts unmeasured; numpy<2 conflicts with newer stacks
- **Alternatives:** primary=ffmpeg afftdn/anlmdn filters · secondary=sherpa-onnx enhancement candidate · offline=itself (local)
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** NOT TESTED 2026-12-23: documented only, no score. Next: pinned install, synthetic speech+noise vs ffmpeg afftdn, SNR/artifact listening gate. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** denoise owner-recorded voice before Reel mix (only with documented consent)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
