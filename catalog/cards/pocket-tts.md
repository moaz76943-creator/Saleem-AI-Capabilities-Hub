# Pocket TTS (Kyutai 100M CPU English) — rank #100 overall

- **ID:** `pocket-tts` · **Type:** AI Model · **Status:** TESTED · **Score:** 74
- **Domains:** voice-generation, audio, reels, ai-models · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** صوت إنجليزي تجاري 100M على CPU بنص مباشر دون G2P يدوي؛ وضوح ASR بمستوى Kokoro وأعلى من mesm، صمت رأس صفر، لكن أوزان CC-BY وملاحظة بيانات تدريب NC جزئياً وحجم 198MB.
- **Official source:** https://github.com/kyutai-labs/pocket-tts
- **License:** Weights CC-BY-4.0 (commercial with attribution), code MIT; sherpa-onnx Apache-2.0 (README+LICENSE read 2026-12-25) · **Commercial rights:** allowed with attribution (CC-BY-4.0); training-data taint note: 4/8 corpora NC/research-only per third-party audit, weights CC-BY regardless · **Output rights:** yours (transcribed audio keeps its own rights)
- **License layers:** code=MIT (Kyutai) / Apache-2.0 (sherpa-onnx) · weights=CC-BY-4.0, commercial yes with attribution · data=mixed corpora, 4/8 NC/research-only per audit - taint note · audio=CC-BY-4.0 weights; reference voice CC0 · fonts=UNKNOWN · service=local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (model downloads from Hugging Face)
- **Platforms:** Linux · **Hardware:** CPU int8 198MB set; measured here 0.72-1.01x realtime (2 threads, shared CPU) vs Kokoro 0.5-0.9x, mesm 12-16x
- **Install:** Isolated venv pip sherpa-onnx==2.0.4 + pinned int8 ONNX set, tested 2026-12-25; venv+model deleted after test
- **Recommended for:** Kokoro challenger/backup English male narration after human listening A/B + speed test + attribution line
- **Avoid when:** Arabic narration; female voices (Saleem rule); production before human listening; replacing locked factory voice without Saleem decision
- **Known limitations:** CC-BY attribution required; training-data NC taint documented - license chain weaker than Kokoro/mesm Apache; 198MB int8 set vs Kokoro 92MB, mesm 5.3MB/voice; RT only ~1x on shared CPU; WPM 169-214 above factory 150-165 target; speed control untested; voice = reference-audio conditioning; use only CC0/consented male references, female excluded by Saleem rules; does NOT replace Saleem-locked Kokoro factory voice without his decision + human listening
- **Alternatives:** primary=kokoro-tts TESTED 73 (factory-locked quality candidate, Apache clean) · secondary=mesm-tts TESTED 72 (5.3MB fast draft, weaker intelligibility) · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-25-pocket-voice.md (head-to-head same sentences; Whisper-tiny near-exact, above mesm; human listening pending) · **Security:** REVIEWED narrow: CC-BY weights data files, sherpa-onnx Apache wheel, isolated venv, no repo code run · **Next review:** 2027-01-01
- **Last activity:** 2026-12-25 · **Example:** bill_boerst ref + same 3 hook sentences as Kokoro/mesm -> 2.24-2.56s audio, head 0.000s tail 0.11-0.19s, WPM 169-214 (speed param untested)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
