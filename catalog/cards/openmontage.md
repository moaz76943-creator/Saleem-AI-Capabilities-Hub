# OpenMontage — rank #150 overall

- **ID:** `openmontage` · **Type:** Tool · **Status:** EXPERIMENTAL · **Score:** unscored (not tested yet - no invented score)
- **Domains:** viral-reels-makers, top-discovery, reels-critique-repair · **Evidence:** DOCUMENTED · **Last verified:** 2026-12-25
- **What it solves:** AI-agent video production from prompt; AGPL external tool, provider costs/keys audit, Arabic unmeasured.
- **Official source:** https://github.com/OpenMontageInc/OpenMontage
- **License:** AGPL-3.0 (connector audit 2026-12-25 @cdf36a0, 90,960 stars, pushed 2026-12-24) · **Commercial rights:** AGPL-3.0 external tool only; never ship inside an app. Output rights depend on providers/assets used; paid provider skills excluded. (Corrected 2026-12-25: card wrongly said Apache-2.0, copy-paste from another entry.) · **Output rights:** UNKNOWN
- **License layers:** code=AGPL-3.0 (connector audit 2026-12-25 @cdf36a0) · weights=per provider/model - verify separately, paid providers excluded · data=UNKNOWN · audio=provider music/TTS skills excluded (paid + owner no-music rule) · fonts=UNKNOWN - verify before use · service=local code; provider APIs paid, excluded
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** UNKNOWN - audit official source, isolated pinned install + checksum before any run (copy-paste wrong-tool command removed 2026-12-25)
- **Recommended for:** مرجع بنيوي لخط إنتاج فيديو بالوكلاء فقط حتى يُقاس مسار محلي مجاني كامل
- **Avoid when:** أي مسار بمفاتيح مدفوعة أو موسيقى/BGM; الشحن داخل تطبيق (AGPL + طبقة Remotion)
- **Known limitations:** AGPL-3.0 external only, never in-app; bundled provider skills need paid API keys (ElevenLabs/OpenAI/Flux topics) - excluded; music/BGM skills banned by owner no-music rule; Remotion rendering layer has its own company-license terms; free fully-local path, Arabic quality and CPU cost unmeasured; no code executed in audit
- **Alternatives:** primary=ffmpeg · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Connector source audit only 2026-12-25 @cdf36a0, no code executed, no score: Python agent video system, .env.example 7.3KB of provider keys, bundled skills incl. ElevenLabs music (paid key, music banned by owner rules) and Remotion rendering (company-license layer). Free fully-local path and CPU cost unmeasured; ffmpeg/GOLDEN pipeline stays primary. Revisit only with an isolated free-path render passing maker_gate --expect-caption. · **Security:** AUDITED_SOURCE_ONLY 2026-12-25; provider keys in .env = account/secret surface, never run with owner keys; audit deps before any isolated run. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-24 · **Example:** UNKNOWN - not tested yet

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
