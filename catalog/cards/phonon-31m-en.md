# Phonon 31m English (Gradium) — rank #160 overall

- **ID:** `phonon-31m-en` · **Type:** AI Model · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** voice-generation, audio, reels, ai-models · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-25
- **What it solves:** صوت إنجليزي محلي 31M: أوزان+أصوات+tokenizer Apache-2.0 تجاري صريح، ~100 صوت، 24kHz؛ كل نماذج 40m CC BY-NC ممنوعة تجارياً.
- **Official source:** https://huggingface.co/gradium/phonon-31m-en
- **License:** Apache-2.0 (weights+tokenizer+voices, official HF card read 2026-12-25); runtime MIT OR Apache-2.0 · **Commercial rights:** allowed for 31m-en only; all 40m Phonon models CC BY-NC 4.0 forbidden commercially · **Output rights:** yours (transcribed audio keeps its own rights)
- **License layers:** code=MIT OR Apache-2.0 (runtime) · weights=Apache-2.0 31m-en only · data=UNKNOWN · audio=output yours · fonts=n/a · service=local only; cloning via Gradium studio
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (model downloads from Hugging Face)
- **Platforms:** Linux · **Hardware:** CPU q8 64.5MB, vendor claims realtime on Raspberry Pi 5 - unmeasured here
- **Install:** BLOCKED: ptts 0.10.1 wheel failed execution-risk check 2026-12-25, deleted unrun; needs a route that passes the gate
- **Recommended for:** isolated English commercial voice test once an install route passes the gate
- **Avoid when:** any 40m Phonon model for monetized work; production before isolated test + human listening
- **Known limitations:** English only (31m); 40m variants CC BY-NC - license trap; vendor Elo 2098 not independently reproduced here; cloning/design only via Gradium studio
- **Alternatives:** primary=kokoro-tts TESTED_NARROW 73 · secondary=chotu-tts TESTED 70 · offline=itself after model download
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** Not run locally; UNDER_REVIEW unscored (benchmarks/RESULTS-2026-12-25-kokoro-phonon-voice.md) · **Security:** UNDER_REVIEW - install artifact failed execution-risk check, not executed · **Next review:** 2027-01-01
- **Last activity:** 2026-12-25 · **Example:** UNKNOWN - not run locally

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
