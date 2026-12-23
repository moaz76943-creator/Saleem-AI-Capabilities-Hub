# MoneyPrinterTurbo — rank #64 overall

- **ID:** `moneyprinterturbo` · **Type:** Tool · **Status:** UNDER_REVIEW · **Score:** unscored (not tested yet - no invented score)
- **Domains:** viral-reels-makers, top-discovery, simulation · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Topic/keyword to HD short video automated workflow; LLM/TTS providers may be paid - local/free path only, Arabic quality unmeasured, no virality guarantee.
- **Official source:** https://github.com/harry0703/MoneyPrinterTurbo
- **License:** MIT (GitHub API 2026-12-23, ~150k stars signal) · **Commercial rights:** MIT code; output rights depend on script/materials/voice used - paid providers and BGM excluded from our path · **Output rights:** UNKNOWN
- **License layers:** code=MIT (GitHub API 2026-12-23, ~150k stars signal) · weights=UNKNOWN - verify per model · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=local; paid APIs excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** git clone + pip install -r requirements.txt in isolated env (NOT run yet); free path = custom script/Ollama + local materials + no BGM; paid providers excluded
- **Recommended for:** مرشح صانع ريلز يُختبر بمساره المحلي المجاني فقط على عينة موحدة
- **Avoid when:** بأي مزود API مدفوع أو BGM مجهول الحقوق; بديلاً عن خط ffmpeg الحالي قبل محاكاة عينة موحدة
- **Known limitations:** الافتراضي مزودو LLM/فيديو مدفوعون برعايات كثيرة؛ المسار المجاني فقط: سكربت مخصص أو Ollama محلي + مواد محلية + بلا BGM; صوت edge-tts حقوقه التجارية UNKNOWN عندنا؛ لا اعتماد صوتي منه; جودة العربية والكابشن RTL غير مقاسة؛ لا ضمان فيروسية
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Source verified 2026-12-23 (MIT, 150,487 stars signal only, active): custom script + local materials + Ollama supported per README; default/sponsored providers are paid APIs and are excluded. Not installed/run yet; simulation A/B on unified sample before any score. · **Security:** Source/license documented 2026-12-23; audit scripts/deps before running. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-23 · **Example:** UNKNOWN - not tested yet

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
