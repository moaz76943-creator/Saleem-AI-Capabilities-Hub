# Unslop (theclaymethod) — rank #100 overall

- **ID:** `unslop` · **Type:** Agent Skill · **Status:** TESTED · **Score:** 70
- **Domains:** agent-skills, productivity, language · **Evidence:** TESTED_NARROW · **Last verified:** 2026-12-24
- **What it solves:** مهارة + ماسحات Python حتمية لكشف عبارات AI الإنجليزية وإصلاحها مع حفظ الحقائق
- **Official source:** https://github.com/theclaymethod/unslop
- **License:** MIT (SKILL.md frontmatter verified in clone 2026-12-24; no LICENSE file in root) · **Commercial rights:** MIT commercial allowed · **Output rights:** yours
- **License layers:** code=MIT (SKILL.md frontmatter verified in clone 2026-12-24; no LICENSE file in root) · weights=n/a · data=n/a · audio=n/a · fonts=n/a · service=n/a
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** English only measured; Arabic blind
- **Platforms:** Linux, Windows, macOS · **Hardware:** Python 3.8+ stdlib only, CPU
- **Install:** git clone isolated; run scripts/*.py directly, no install
- **Recommended for:** بوابة CI حتمية لنصوص إنجليزية قبل النشر; كشف عبارات AI قبل إعادة الصياغة
- **Avoid when:** نصوص عربية: أعمى مقاساً; تجاوز كاشفات أو قواعد نشر
- **Known limitations:** English only: Arabic sample scored 0 violations; own benchmark records no-ship on precision/damage bar (vendor-reported); detector-evasion framing in some modes - use as polish gate only
- **Alternatives:** primary=Humanizer skill (wait queue, English prompt-only) · secondary=plain prompt rewrite · offline=plain prompt rewrite
- **Fallback:** Keep Humanizer/plain prompt; unslop scanner optional English CI gate. · **Rollback:** Delete isolated clone; nothing installed.
- **Test results:** TESTED 2026-12-24 isolated clone: banned_phrase_scan on unified sample - English AI-slop paragraph 5 violations (4 hard/1 soft, exit 1), clean English 0 (exit 0), Arabic slop 0 (blind). Scanner file has no network calls (only a comment mentions subprocess). benchmarks/RESULTS-2026-12-24-yanal-candidates.md · **Security:** MIT skill+scripts; scanners local stdlib; contribute.py/teach flows can publish text snippets - banned for us, never run · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** python3 scripts/banned_phrase_scan.py draft.txt

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
