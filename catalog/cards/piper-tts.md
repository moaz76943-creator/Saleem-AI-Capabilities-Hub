# Piper (piper1-gpl) — rank #120 overall

- **ID:** `piper-tts` · **Type:** AI Model · **Status:** TESTED · **Score:** 64
- **Domains:** voice-generation, audio, reels, ai-models · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** Fast local neural TTS, ONNX CPU, many voices
- **Official source:** https://github.com/OHF-Voice/piper1-gpl
- **License:** GPL-3.0 engine · **Commercial rights:** engine GPL-3.0 external only; ar_JO-kareem voice NOT commercial (fine-tuned from non-commercial lessac, dataset license unstated) - never monetized Reels/apps · **Output rights:** yours (transcribed audio keeps its own rights)
- **License layers:** code=GPL-3.0 engine (external tool only) · weights=ar_JO-kareem: lessac-derived, non-commercial chain; dataset license unstated · data=arabicttstrain license unstated · audio=not approved commercial · fonts=none · service=local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (model downloads from Hugging Face)
- **Platforms:** Linux · **Hardware:** CPU ONNX, voice 63MB, venv 211MB; ~9.2s wall incl. load for 4.75s audio
- **Install:** isolated venv: pip install piper-tts==1.9.2; python -m piper.download_voices ar_JO-kareem-medium; delete venv to roll back
- **Recommended for:** offline Arabic TTS experiments/drafts only, non-monetized
- **Avoid when:** monetized Reels or shipped app with kareem voice; cloning any voice without documented consent; replacing approved voice without human listening A/B
- **Known limitations:** GPL engine: external only, never embed closed app; Arabic voice commercial rights fail (lessac NC chain); peak hits 1.000 full-scale: apply -1dB headroom; pronunciation quality human-judged, not approved as Reel voice
- **Alternatives:** primary=current approved Arabic voice (edge-tts Hamed / Gemini Charon free quota) · secondary=audar-tts (UNDER_REVIEW) · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-24-tts-script-guard.md: isolated venv 211MB, ar_JO-kareem-medium 63MB ONNX, 8-word hook -> 4.75s WAV 1.87 w/s RMS -16.4dBFS, peak 1.000 defect; voice commercial NOT approved (lessac-derived NC + dataset license unstated) · **Security:** REVIEWED · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** echo "<diacritized Arabic>" | python -m piper -m ar_JO-kareem-medium --output_file out.wav

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
