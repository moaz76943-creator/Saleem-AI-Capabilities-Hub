# faster-whisper (CTranslate2 Whisper ASR) — rank #105 overall

- **ID:** `faster-whisper` · **Type:** Library · **Status:** TESTED · **Score:** 72
- **Domains:** reels, video, audio, language, video-reverse-engineering, ai-models, reels-critique-repair · **Evidence:** VERIFIED · **Last verified:** 2026-12-23
- **What it solves:** Whisper reimplementation on CTranslate2, word timestamps, CPU int8. 27,729 stars 2026-12-23. Lighter alternative to whisperx (torch) for caption sync; model weights license separate gate.
- **Official source:** https://github.com/SYSTRAN/faster-whisper
- **License:** MIT code (LICENSE verified 2026-12-23); Whisper model weights separate - verify per model before commercial use · **Commercial rights:** code allowed (MIT); weights UNVERIFIED per-model · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=MIT code (LICENSE verified 2026-12-23); Whisper model weights separate - verify per model before commercial use · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=UNKNOWN - not documented; verify before in-app/commercial use · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** CPU int8 feasible claimed; RAM/time per model unmeasured here
- **Install:** UNKNOWN - pinned pip version in isolated venv, model revision pinned with checksum
- **Recommended for:** lightweight word-timestamp sync if Arabic test passes
- **Avoid when:** commercial use before weights license verified
- **Known limitations:** Arabic accuracy per model size unmeasured; weights download = supply-chain surface, pin revision; 2026-12-23: not installed/run in this CPU env during critique test; no intelligence score claimed
- **Alternatives:** primary=whisper-cpp (registered) · secondary=whisperx (registered) · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** TESTED 2026-12-23 faster-whisper 1.2.1 tiny int8 CPU: file-path transcribe FAILED (PyAV 19.1 incompatibility metadata_errors), numpy-audio workaround works; 5.5s synthetic audio 45.7s under shared CPU, RSS 280MB, 0 segments (no speech, no hallucination). Arabic accuracy unmeasured. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-21 · **Example:** WhisperModel("tiny",device="cpu",compute_type="int8").transcribe(numpy_audio,language="ar",word_timestamps=True)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
