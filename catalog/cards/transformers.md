# Hugging Face Transformers — rank #107 overall

- **ID:** `transformers` · **Type:** Tool · **Status:** TESTED · **Score:** 70
- **Domains:** ai-models, simulation, top-discovery · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** Model framework; each model weights license separate gate, CPU cost per model measured in simulation.
- **Official source:** https://github.com/huggingface/transformers
- **License:** Apache-2.0 (GitHub API 2026-12-23, ~170k stars) · **Commercial rights:** Apache-2.0 commercial allowed, no per-render fees · **Output rights:** UNKNOWN
- **License layers:** code=Apache-2.0 (GitHub API 2026-12-23, ~170k stars) · weights=UNKNOWN - verify per model · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=local; paid APIs excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** pip install transformers==4.57.3 (isolated venv; torch separate and heavy - only if a candidate truly needs it)
- **Recommended for:** tokenizer/config لمرشحي نماذج في المحاكاة قبل أي تثبيت torch
- **Avoid when:** بديلاً عن onnxruntime في التضمين المحلي الخفيف; تشغيل نموذج بلا فحص ترخيص أوزانه وكلفته على CPU
- **Known limitations:** بلا torch لا نماذج: tokenizer/config فقط؛ torch ثقيل ولم يُختبر هنا; venv ‏237MB وRAM ‏432MB لمجرد tokenizer؛ مسار onnxruntime أخف ومعتمد عندنا; ترخيص كل نموذج/أوزان بوابة منفصلة عن Apache-2.0 للكود
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Isolated /tmp venv 2026-12-23: transformers==4.57.3, venv 237MB, no torch (models unavailable, tokenizer/config only). AutoTokenizer intfloat/multilingual-e5-small (MIT weights) on 4 Arabic hooks: 13-15 tokens per 5-word hook, encode ~0.5ms/hook, RAM 432MB, first load+download 29.4s. Heavier than our onnxruntime e5 path (TESTED 74); conditional only for candidates that truly need it. Env deleted. · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** python3 -c "from transformers import AutoTokenizer; print(AutoTokenizer.from_pretrained('intfloat/multilingual-e5-small')('query: لماذا يطفو الزيت؟')['input_ids'])" (tested 2026-12-23, tokenizer only)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
