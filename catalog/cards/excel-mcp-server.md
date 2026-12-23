# Excel MCP Server — rank #20 overall

- **ID:** `excel-mcp-server` · **Type:** MCP Server · **Status:** TESTED · **Score:** 80
- **Domains:** mcp, productivity, monetization, automation · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** خادم MCP لإنشاء وتحرير ملفات Excel: جداول محورية ورسوم وCSV، لخدمة كتالوجات المتاجر
- **Official source:** https://github.com/haris-musa/excel-mcp-server
- **License:** MIT (4,433 stars verified 2026-12-23) · **Commercial rights:** allowed (MIT code); model/provider terms separate · **Output rights:** UNKNOWN
- **License layers:** code=MIT · weights=UNKNOWN · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=UNKNOWN - local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** pip install excel-mcp-server (isolated venv, pin version)
- **Recommended for:** كتالوجات متاجر Excel; تقارير جداول للوكيل
- **Avoid when:** بدء بطيء ~9ث; فعّل عند الحاجة فقط لاستهلاك السياق
- **Known limitations:** بدء بطيء ~9ث; 46 أداة تستهلك سياقاً: فعّل عند الحاجة فقط; العربية RTL غير مختبرة
- **Alternatives:** primary=openpyxl/pandas scripts · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Isolated test 2026-12-23: pip install 110s, venv 89MB, stdio server listed 46 tools, create_workbook produced valid 4,755-byte xlsx; startup+call ~9s (slow). Arabic RTL untested. · **Security:** Source documented 2026-12-23; audit skill scripts/deps before any install; least privilege. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** excel-mcp-server stdio (EXCEL_FILES_PATH=<isolated dir>)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
