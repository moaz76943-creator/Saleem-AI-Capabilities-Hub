# multilingual-e5-small — rank #57 overall

- **ID:** `multilingual-e5-small` · **Type:** AI Model · **Status:** TESTED · **Score:** 74
- **Domains:** ai-models · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** تضمين نصي 118M، 384 بعد، 100+ لغة منها عربي/ألماني، MIT
- **Official source:** https://huggingface.co/intfloat/multilingual-e5-small
- **License:** MIT (weights) · **Commercial rights:** MIT commercial allowed · **Output rights:** UNKNOWN
- **License layers:** code=MIT · weights=MIT · data=UNKNOWN - training data · audio=n/a · fonts=n/a · service=n/a - local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU AVX512-VNNI for qint8 file (measured); load 1.54s, ~27ms/text, peak RAM ~550MB; other CPUs fp32 onnx 470MB untested
- **Install:** isolated venv: onnxruntime==1.23.2 tokenizers==0.22.1 numpy==1.26.4 + HF intfloat/multilingual-e5-small onnx/model_qint8_avx512_vnni.onnx (118,346,824 B, sha256 dd476dd0c2514e9b...) + onnx/tokenizer.json; prefix "query: " both sides
- **Recommended for:** تضمين نصي 118M، 384 بعد، 100+ لغة منها عربي/ألماني، MIT
- **Avoid when:** سياق 512 توكن فقط; جودة عربي عندنا غير مقاسة
- **Known limitations:** سياق 512 توكن فقط; عينة اختبار 10 أزواج هوك فقط; سلبي صعب مقاس: سؤال مختلف عن نفس الشيء 0.906 كمترادف = علم مراجعة فقط، لا رفض تلقائي; ملف qint8 يحتاج AVX512-VNNI؛ غيره fp32 غير مختبر
- **Alternatives:** primary=UNKNOWN · secondary=UNKNOWN · offline=itself (local)
- **Fallback:** Keep cloud free quota / current method; candidate optional. · **Rollback:** Delete isolated model/runtime; production unchanged.
- **Test results:** benchmarks/RESULTS-2026-12-23-e5-topic-dedupe.md (isolated qint8 ONNX A/B: AUC 0.833 vs char baseline 0.292, 10 Arabic hook pairs, ~27ms/text CPU) · **Security:** SECURITY_REVIEWED (isolated venv /tmp, local ONNX inference only, no network in run, pinned versions + model sha256; deleted after test) · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** python3 templates/ai-models/topic_dedupe.py "<hook>" "<hook>" --model model_qint8.onnx --tokenizer tokenizer.json (مجرّب 2026-12-23: sim=0.893 REVIEW_DUPLICATE للمترادف)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
