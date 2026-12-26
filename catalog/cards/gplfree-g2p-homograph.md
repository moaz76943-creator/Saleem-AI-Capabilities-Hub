# GPL-Free Multilingual G2P + Homograph Phonemizer (Northlight) — rank #62 overall

- **ID:** `gplfree-g2p-homograph` · **Type:** AI Model · **Status:** TESTED · **Score:** 78
- **Domains:** voice-generation, audio, reels, quality-gates, ai-models · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-26
- **What it solves:** Apache-2.0 int8 ONNX (24.25MB): word G2P en/fr/es/ja + sentence-context disambiguation of 162 English homographs emitting Kokoro-alphabet phonemes; GPL-free espeak-ng replacement candidate.
- **Official source:** https://huggingface.co/northlight-ai/gpl-free-multilingual-g2p-onnx
- **License:** Apache-2.0 (LICENSE/NOTICE/LICENSES read 2026-12-26; CMUdict BSD, SLR34/WikipediaHomographData/ELECTRA Apache; no GPL/CC-BY-SA training data claimed) · **Commercial rights:** allowed (Apache-2.0 weights); keep NOTICE attribution · **Output rights:** yours (transcribed audio keeps its own rights)
- **License layers:** code=Apache-2.0 · weights=Apache-2.0 weights, commercial yes · data=UNKNOWN · audio=Apache-2.0 weights, commercial yes · fonts=UNKNOWN · service=local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local (model downloads from Hugging Face)
- **Platforms:** Linux · **Hardware:** CPU ONNX int8 24.25MB total; G2P 0.09-0.18 s/word measured here
- **Install:** No install: pinned int8 ONNX + JSON tables from HF, sha256 in benchmark; isolated only
- **Recommended for:** pre-check QA: auto-resolve heteronyms in English reel scripts before Kokoro synthesis, human declaration wins on conflict
- **Avoid when:** as sole pronunciation proof; human listening still decisive
- **Known limitations:** new/unknown publisher, 0 downloads at check - isolated ONNX only, never production-wired without re-review; word G2P alone defaults heteronyms to one sense; context model required; sentence assembly, numbers/units, OOV science terms untested; vendor speed/benchmarks not reproduced
- **Alternatives:** primary=phoneme_guard manual declarations (TESTED 80) - this auto-fills/second-opinions them · secondary=misaki Apache-2.0 G2P (documented no-add, wheel failed execution-risk check) · offline=rewrite script avoiding heteronyms
- **Fallback:** Keep previous stable version / current method; library never auto-updates production. · **Rollback:** Remove isolated install; keep existing method untouched.
- **Test results:** benchmarks/RESULTS-2026-12-26-gplfree-g2p-homograph.md: homograph context 16/16 planted senses vs espeak measured wrong on non-default senses; word G2P correct on honey-script words · **Security:** REVIEWED · **Next review:** 2027-01-09
- **Last activity:** 2026-12-25 · **Example:** homograph resolve("Yesterday I read the book","read") -> read_past ɹˈɛd (Kokoro alphabet)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
