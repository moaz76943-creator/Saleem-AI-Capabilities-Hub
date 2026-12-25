# aiogram — rank #106 overall

- **ID:** `aiogram` · **Type:** Tool · **Status:** TESTED · **Score:** 70
- **Domains:** bots · **Evidence:** TESTED · **Last verified:** 2026-12-24
- **What it solves:** بوت Telegram رسمي Python، توكن سر وأقل صلاحيات
- **Official source:** https://github.com/aiogram/aiogram
- **License:** MIT · **Commercial rights:** MIT commercial allowed · **Output rights:** yours (your bot code)
- **License layers:** code=MIT · weights=none · data=none · audio=none · fonts=none · service=Telegram Bot API free
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** local CPU; Telegram Bot API free; token is a secret, least privilege
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU light; venv 45MB measured
- **Install:** pip install aiogram==3.22.0 (isolated venv; measured 45MB/19 packages, deleted after test)
- **Recommended for:** بوت Telegram رسمي Python عند الحاجة، توكن سر وأقل صلاحيات
- **Avoid when:** بلا توكن من المالك; نشر تلقائي بلا بوابة المالك
- **Known limitations:** live polling/webhook untested - needs owner bot token; bots domain only; not a Reels capability
- **Alternatives:** primary=python-telegram-bot (untested here) · secondary=UNKNOWN · offline=none - Telegram needs network when live
- **Fallback:** Remove isolated venv; no production bot depends on it yet. · **Rollback:** Delete venv / pin previous version.
- **Test results:** Isolated 2026-12-24: aiogram==3.22.0 MIT (License-Expression), 45MB venv/19 pkgs deleted; Dispatcher+Router+CommandStart handler registered offline. No live bot/token tested. Card copy-paste fields (Apache/hyperframes/ffmpeg) corrected same cycle. · **Security:** SECURITY_REVIEWED (isolated venv, no token, no network in test) · **Next review:** 2026-12-31
- **Last activity:** 2026-12-24 · **Example:** from aiogram import Dispatcher, Router; dp=Dispatcher(); dp.include_router(Router()) (مجرّب 2026-12-24 offline)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
