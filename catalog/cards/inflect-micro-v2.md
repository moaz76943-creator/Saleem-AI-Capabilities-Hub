# Inflect-Micro-v2 (9.36M English male TTS ONNX) — rank #76 overall

- **ID:** `inflect-micro-v2` · **Type:** AI Model · **Status:** TESTED · **Score:** 76
- **Domains:** voice-generation, audio, reels, ai-models · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-26
- **What it solves:** صوت إنجليزي ذكري ثابت 9.36M على CPU؛ أول مرشح يجتاز بوابة Whisper-tiny بدقة 3/3 على جمل الهوك الموحدة، 37.8MB وتحكم سرعة مقاس، لكن صمت رأس 0.18-0.32s ومصدر بيانات تدريب غير معلن وواجهة espeak GPL خارجية فقط.
- **Official source:** https://huggingface.co/owensong/Inflect-Micro-v2
- **License:** Code+weights Apache-2.0 (HF card+LICENSE read 2026-12-26); frontend phonemizer/espeak-ng GPL-3.0 external-only seam · **Commercial rights:** allowed (Apache-2.0 weights); training corpus private/undisclosed per DATA_AND_VOICE.md - provenance taint note · **Output rights:** yours (transcribed audio keeps its own rights)
- **License layers:** code=Apache-2.0 (frontend espeak GPL-3.0 external) · weights=Apache-2.0, commercial yes · data=private corpus undisclosed - taint note · audio=Apache-2.0 weights, synthetic fixed voice · fonts=UNKNOWN · service=local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (model downloads from Hugging Face)
- **Platforms:** Linux · **Hardware:** CPU ONNX 37.8MB graphs; measured 0.86-1.07x realtime incl per-process startup vs Kokoro 0.5-0.9x, Pocket 0.72-1.01x
- **Install:** Isolated venv + sha256-verified official ONNX graphs, tested 2026-12-26; venv+model deleted after test
- **Recommended for:** strongest measured Kokoro challenger/backup English male narration after human listening A/B + head-trim
- **Avoid when:** Arabic narration; production before human listening; replacing locked factory voice without Saleem decision; shipping espeak frontend inside an app
- **Known limitations:** head silence 0.18-0.32s needs trim before hook use (Pocket 0.000, Kokoro 0.42); training-data provenance undisclosed - weaker chain than Kokoro Apache-clean; espeak-ng GPL frontend: external tool only, never ship in app; single fixed synthetic male voice, English only, names/homographs may mispronounce; does NOT replace Saleem-locked Kokoro factory voice without human listening A/B + his decision
- **Alternatives:** primary=kokoro-tts TESTED 73 (factory-locked, Apache clean chain) · secondary=pocket-tts TESTED_NARROW 74 (head-silence zero, CC-BY+198MB) · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-26-inflect-voice.md (Whisper-tiny 3/3 EXACT, first candidate; human listening pending) · **Security:** REVIEWED narrow: runner+frontend source read (no network/subprocess/eval), graphs sha256 vs official checksums, isolated venv · **Next review:** 2027-01-09
- **Last activity:** 2026-12-26 · **Example:** same 3 hook sentences as Kokoro/Pocket -> 2.74-3.58s audio, head 0.18-0.32s (trim required), WPM 151-194, speed 0.85 -> 169 WPM measured

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
