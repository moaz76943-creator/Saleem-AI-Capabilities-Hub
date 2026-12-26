# Ichkil (Arabic tashkeel ONNX) — rank #94 overall

- **ID:** `ichkil` · **Type:** AI Model · **Status:** TESTED · **Score:** 74
- **Domains:** reels, arabic-voice, audio · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** مشكّل عربي خفيف ONNX (5.6M، 22MB، MIT): رأي ثانٍ لفحص تشكيل نص الريلز قبل توليد الصوت، CPU بلا PyTorch
- **Official source:** https://huggingface.co/ichkil/ichkil
- **License:** MIT code+weights (HF card + pip metadata verified 2026-12-24); training corpora itemized on card, per-corpus rights not itemized · **Commercial rights:** MIT weights/code commercial allowed; external production tool use; fresh data-rights review before shipping inside an app · **Output rights:** yours
- **License layers:** code=MIT · weights=MIT · data=corpora itemized, per-corpus rights UNKNOWN · audio=n/a · fonts=n/a · service=HF download first use only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local after first model download
- **Platforms:** Linux, Windows, macOS · **Hardware:** CPU, onnxruntime; 7.8ms/sentence measured
- **Install:** pip install ichkil==1.1.0 (isolated, pin)
- **Recommended for:** فحص تشكيل نص الريلز قبل الصوت: اختلاف = كلمة تُراجع، لا تُستبدل تلقائياً
- **Avoid when:** حكم نهائي على الإعراب أو النطق: السمع البشري أخير; شحن داخل تطبيق قبل مراجعة حقوق بيانات التدريب
- **Known limitations:** case endings (i'rab) weakest: flags are questions, not verdicts; strips existing diacritics before inference: QA is compare-mode only; training-data per-corpus rights not itemized despite MIT weights; young single-author project v0.3; first use needs HF download
- **Alternatives:** primary=templates/arabic-voice tashkeel_gate (stdlib, primary) · secondary=camel-tools (heavy, dediac tested) · offline=tashkeel_gate stdlib
- **Fallback:** Keep tashkeel_gate primary; ichkil is second opinion only, never auto-overwrite script. · **Rollback:** Remove isolated install + HF cache model; pipeline unchanged.
- **Test results:** TESTED 2026-12-24 isolated venv, head-to-head vs text2tashkeel 6.1.0a3 on same 8 hand-vocalized Reel MSA sentences (222 letters): ichkil DER 2.25% (5/222) vs 5.41% (12/222); numbers sentence exact; 7.8ms/call cached. benchmarks/RESULTS-2026-12-24-tashkeel-ichkil.md · **Security:** MIT source (Ichkil org); model download SHA-256 verified by client; no account/telemetry found in test · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** import ichkil; ichkil.diacritize('يطفو الزيت فوق الماء')  # compare vs script tashkeel, flag disagreements

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
