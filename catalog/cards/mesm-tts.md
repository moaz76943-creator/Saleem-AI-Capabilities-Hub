# mesm-tts (tiny distilled English voices) — rank #109 overall

- **ID:** `mesm-tts` · **Type:** AI Model · **Status:** TESTED · **Score:** 72
- **Domains:** voice-generation, audio, reels, ai-models · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-25
- **What it solves:** أصوات إنجليزية مقطرة صغيرة جداً (ONNX 5.3MB/صوت) Apache-2.0 كاملة، 4 أصوات رجالية (Miles/Trevor/Edwin/Hugh) مقطرة من Phonon-31m-en؛ سريعة محلياً، بانتظار سماع بشري.
- **Official source:** https://huggingface.co/mesmertech/mesm-tts
- **License:** Apache-2.0 (LICENSE+NOTICE read 2026-12-25; teachers Kokoro/Paradee/Phonon-31m-en/phonon-voices/misaki all Apache-2.0, credits required) · **Commercial rights:** allowed (Apache-2.0 weights+code); eSpeak NG GPL OOV fallback excluded from any shipped bundle · **Output rights:** yours (transcribed audio keeps its own rights)
- **License layers:** code=Apache-2.0 · weights=Apache-2.0, commercial yes, keep upstream credits · data=teacher-rendered audio Apache-2.0 per NOTICE · audio=Apache-2.0 weights, commercial yes · fonts=UNKNOWN · service=local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (model downloads from Hugging Face)
- **Platforms:** Linux · **Hardware:** CPU ONNX 5.3MB per voice; measured here 12.2-16.2x realtime (best of 3, nice 10) vs Kokoro 0.5-0.9x under load and chotu 4.2x
- **Install:** No install: pinned ONNX voice files (sha256 verified vs voices.json) on existing onnxruntime, tested 2026-12-25; tts.py not run (needs misaki install), manual IPA ids identical to Kokoro test
- **Recommended for:** fast local commercial English male narration candidate for Curious Every Day after misaki G2P + human listening A/B vs Kokoro/Charon
- **Avoid when:** Arabic narration; female voices (Saleem rule); production before human listening; shipping GPL eSpeak fallback inside an app
- **Known limitations:** English only; female voices excluded by Saleem rules - male Miles/Trevor/Edwin/Hugh only; Whisper-tiny check garbled more than Kokoro on identical phonemes (s1) - intelligibility below teacher, human listening decisive; tail silence 0.60-0.70s must trim; raw -22..-26 LUFS needs gain_db+loudnorm to -14; manual G2P defect source shared with Kokoro; production needs misaki route; new 2026-12-22, single maintainer, AI-built hillclimbing - provenance documented in NOTICE
- **Alternatives:** primary=kokoro-tts TESTED 73 (quality candidate, 92MB, slower) · secondary=chotu-tts TESTED 70 (0.99MB draft) / phonon-31m-en UNDER_REVIEW (teacher, install gate blocked) · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-25-mesm-voice.md (head-to-head same phonemes vs Kokoro/chotu; Whisper-tiny intelligibility worse than Kokoro s1 exact; human listening pending) · **Security:** REVIEWED narrow: Apache-2.0, local ONNX data files only, sha256 pinned, no install/code from repo executed · **Next review:** 2027-01-01
- **Last activity:** 2026-12-25 · **Example:** Miles/Trevor same 3 hook sentences as Kokoro test -> 3.1-3.8s audio, -21.9..-26.1 LUFS raw (gain_db not applied), head 0.001-0.126s tail 0.60-0.70s (trim+loudnorm gates)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
