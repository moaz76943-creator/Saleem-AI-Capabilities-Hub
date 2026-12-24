# python-arabic-reshaper + python-bidi — rank #189 overall

- **ID:** `arabic-reshaper-bidi` · **Type:** Library · **Status:** REJECTED · **Score:** unscored (not tested yet - no invented score)
- **Domains:** images, design, reels, language-learning, arabic-assets · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-23
- **What it solves:** Reshapes Arabic letters to presentation forms + bidi ordering for renderers without Arabic shaping (e.g. Pillow without libraqm, some game/canvas engines).
- **Official source:** https://github.com/mpcabd/python-arabic-reshaper
- **License:** MIT (LICENSE verified 2026-12-23); python-bidi license to verify before shipping inside an app · **Commercial rights:** reshaper MIT commercial OK; bidi verify separately before in-app use · **Output rights:** Rendered text is user's
- **License layers:** code=MIT (LICENSE verified 2026-12-23); python-bidi license to verify before shipping inside an app · weights=UNKNOWN - not documented; verify before in-app/commercial use · data=UNKNOWN - not documented; verify before in-app/commercial use · audio=UNKNOWN - not documented; verify before in-app/commercial use · fonts=MIT (LICENSE verified 2026-12-23); python-bidi license to verify before shipping inside an app · service=UNKNOWN - not documented; verify before in-app/commercial use
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local library, no quotas
- **Platforms:** Linux (Python) · **Hardware:** trivial
- **Install:** pip install arabic-reshaper==3.1.0 python-bidi==0.6.12 (isolated venv)
- **Recommended for:** Arabic captions on Pillow-generated covers when libraqm unavailable
- **Avoid when:** tashkeel-critical religious/educational text; inside shipped app before python-bidi license check
- **Known limitations:** presentation-form hack: breaks search/copy, diacritics (tashkeel) placement imperfect - prefer libraqm/HarfBuzz shaping where available; mixed numbers/Latin need care; Resolved 2026-12-23: breaks Arabic with raqm and deletes tashkeel (consultation 11); do not use where raqm/Chromium exists.
- **Alternatives:** primary=Pillow with libraqm (proper shaping) · secondary=resvg/harfbuzz text layout · offline=libraqm
- **Fallback:** Remove venv; rendering pipeline unchanged. · **Rollback:** Remove isolated install / pin previous version; library never auto-updates production.
- **Test results:** Tested 2026-12-23 isolated venv: Arabic question reshaped to presentation forms with correct visual order (verified codepoints FB50-FEFF); env deleted. 453 stars. · **Security:** UNDER_REVIEW · **Next review:** 2026-12-30
- **Last activity:** 2026-12-17 · **Example:** get_display(arabic_reshaper.reshape(text)) then draw with Pillow

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
