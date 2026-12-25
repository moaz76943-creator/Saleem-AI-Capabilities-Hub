# Chotu-TTS (tiny English TTS) — rank #115 overall

- **ID:** `chotu-tts` · **Type:** Model · **Status:** TESTED · **Score:** 70
- **Domains:** voice-generation, reels · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** صوت إنجليزي عصبي صغير جداً (ONNX 0.99MB) Apache-2.0 كوداً وأوزاناً، 8 أصوات US/UK، يعمل CPU محلياً؛ مرشح صوت إنجليزي تجاري بعد سماع بشري، لا عربي.
- **Official source:** https://github.com/KingNish24/chotu-tts
- **License:** Apache-2.0 (LICENSE verified in repo 2026-12-24; weights Apache-2.0 claimed by author, distilled from Kokoro) · **Commercial rights:** allowed (Apache-2.0 code+weights); uccharan pronunciation frontend license to confirm before in-app shipping; browser bundle espeak-ng GPL excluded · **Output rights:** yours (third-party content keeps its own copyright)
- **License layers:** code=Apache-2.0 · weights=Apache-2.0 (author claim) · data=distilled from Kokoro outputs · audio=output yours · fonts=n/a · service=Hugging Face download first run
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** CPU only; 0.99MB model, first run downloads weights from Hugging Face; venv 203MB measured
- **Install:** Isolated venv from pinned source only (tested 2026-12-24, removed after test)
- **Recommended for:** local commercial English narration candidate for Curious Every Day after human listening
- **Avoid when:** Arabic narration; production before human listening; browser bundle with GPL espeak-ng
- **Known limitations:** English only - does not serve Arabic voice gap; human listening verdict pending, no production use before it; 4.2x RT measured here vs 96x claimed on author hardware; fixed voices, limited expressiveness
- **Alternatives:** primary=kokoro-tts UNDER_REVIEW (its distillation source, larger) · secondary=Charon free quota (current English/Arabic, not commercial-approved) · offline=itself after first download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-24-medhachimofficial-candidates.md (isolated English male synthesis 2026-12-24; human listening pending) · **Security:** REVIEWED narrow: Apache-2.0, local ONNX, HF download on first run only; no cloning in v0.3 · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** chotu-tts synth --voice am_michael "Why does a magnet pull iron filings..." -> 7.88s audio in 1.88s synth (4.2x RT measured), -21.9 LUFS pre-normalization

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
