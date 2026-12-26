# jsfxr (procedural 8-bit SFX) — rank #129 overall

- **ID:** `jsfxr` · **Type:** Tool · **Status:** TESTED · **Score:** 66
- **Domains:** sfx-clean, audio · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** مكتبة JS تولّد مؤثرات 8-bit إجرائياً (click/blip) بلا عيّنات؛ Unlicense، 72KB، لكن presets عشوائية المدة/الذروة وتحتاج تثبيت معاملات وتطبيعاً
- **Official source:** https://github.com/chr15m/jsfxr
- **License:** Unlicense · **Commercial rights:** Unlicense (public domain dedication); generated sounds unrestricted per project site · **Output rights:** yours (synthesized, no samples)
- **License layers:** code=Unlicense · weights=n/a · data=n/a · audio=synthesized output, unrestricted · fonts=n/a · service=n/a - local
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local library; Pro web extras are paid and not used
- **Platforms:** Linux, Windows, macOS · **Hardware:** CPU; scales with resolution/filters
- **Install:** npm install jsfxr@1.4.1 (isolated; 72KB node_modules measured)
- **Recommended for:** retro click/blip flavour with serialized fixed params + normalization
- **Avoid when:** whoosh/pop transitions (use templates/sfx-clean); unserialized random presets in production; any preset a listener could hear as music
- **Known limitations:** random presets: uncontrolled duration/peak - serialize fixed params; 8-bit retro tonal sounds; no whoosh/pop; tonal presets can read as music - ear gate before Reels use
- **Alternatives:** primary=templates/sfx-clean (own deterministic pop/tick/whoosh/ding) · secondary=kenney-ui-audio (CC0 clicks, untested locally) · offline=templates/sfx-clean
- **Fallback:** Use templates/sfx-clean deterministic SFX; jsfxr is optional retro flavour only. · **Rollback:** Remove isolated npm package; production pipeline unchanged.
- **Test results:** Isolated 2026-12-23: jsfxr@1.4.1, 72KB. 20 random generations each: click duration 0.002-0.633s (median 0.081), blipSelect 0.025-0.133s, pickupCoin 0.046-0.561s; peaks reached 1.0 (clipping risk); 8-bit unsigned buffer. Correct use: serialize one fixed parameter set, reject >0.35s, peak-normalize to -12dBFS before mixing. No whoosh/pop; retro tonal character may read as musical - human/Gemini ear gate required. Score capped 66. · **Security:** SECURITY_REVIEWED (isolated npm install, no network calls in generation test) · **Next review:** 2026-12-30
- **Last activity:** 2026-12-23 · **Example:** node: import {sfxr} from 'jsfxr'; sfxr.toBuffer(sfxr.generate('click')) -> 8-bit unsigned samples (مجرّب 2026-12-23، 20 توليداً لكل preset)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
