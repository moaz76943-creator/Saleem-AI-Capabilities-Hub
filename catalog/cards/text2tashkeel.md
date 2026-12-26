# text2tashkeel (rawi ONNX picker) — rank #270 overall

- **ID:** `text2tashkeel` · **Type:** Tool · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** reels, arabic-voice · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** مشكّل عربي ONNX بنماذج rawi مضمنة؛ خسر المقارنة المباشرة أمام ichkil على عينة الريلز
- **Official source:** https://pypi.org/project/text2tashkeel/
- **License:** Apache-2.0 code (LICENSE in wheel verified 2026-12-24); bundled model licenses not itemized (credits doc 404) · **Commercial rights:** code Apache-2.0; bundled weights rights unclear = not explicit · **Output rights:** yours
- **License layers:** code=Apache-2.0 · weights=UNKNOWN per bundled model · data=UNKNOWN · audio=n/a · fonts=n/a · service=n/a local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** unlimited local
- **Platforms:** Linux · **Hardware:** CPU, onnxruntime; 10.2ms/sentence measured
- **Install:** pip install --pre text2tashkeel (alpha; not recommended)
- **Recommended for:** UNKNOWN
- **Avoid when:** بديل ichkil حالياً: أسوأ بالأرقام وترخيص نماذجه غير مفصّل
- **Known limitations:** worse DER than ichkil on our sample; alpha version churn; bundled model licenses not itemized
- **Alternatives:** primary=ichkil (TESTED 74) · secondary=tashkeel_gate stdlib · offline=ichkil
- **Fallback:** Use ichkil; revisit only if it beats ichkil on the same sample with licenses itemized. · **Rollback:** Remove isolated install.
- **Test results:** REJECTED by comparison 2026-12-24: same 8-sentence Reel sample DER 5.41% (12/222) vs ichkil 2.25% (5/222); numbers sentence 2 real errors; alpha + per-model license opacity. benchmarks/RESULTS-2026-12-24-tashkeel-ichkil.md · **Security:** Apache-2.0 source; alpha pre-release, no provenance on PyPI files · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** from text2tashkeel import Diacritizer; Diacritizer().diacritize(text)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
