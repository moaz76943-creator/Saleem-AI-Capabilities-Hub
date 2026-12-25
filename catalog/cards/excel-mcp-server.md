# Excel MCP Server — rank #26 overall

- **ID:** `excel-mcp-server` · **Type:** MCP Server · **Status:** TESTED · **Score:** 80
- **Domains:** mcp, productivity, monetization, automation · **Evidence:** TESTED · **Last verified:** 2026-12-23
- **What it solves:** خادم MCP لإنشاء وتحرير ملفات Excel: جداول محورية ورسوم وCSV، لخدمة كتالوجات المتاجر
- **Official source:** https://github.com/haris-musa/excel-mcp-server
- **License:** MIT (4,433 stars verified 2026-12-23) · **Commercial rights:** allowed (MIT code); model/provider terms separate · **Output rights:** UNKNOWN
- **License layers:** code=MIT · weights=UNKNOWN · data=UNKNOWN · audio=UNKNOWN · fonts=UNKNOWN · service=UNKNOWN - local only
- **Cost:** FREE_OPEN_SOURCE_LOCAL · **Limits:** UNKNOWN
- **Platforms:** Linux, Windows, macOS, Android/Termux · **Hardware:** CPU; scales with resolution/filters
- **Install:** pip install excel-mcp-server (isolated venv, pin version)
- **Recommended for:** تحرير/فحص ملف Excel واحد غير قياسي تفاعلياً (pivot/رسم/إصلاح موضعي)
- **Avoid when:** بدء بطيء ~9ث; فعّل عند الحاجة فقط لاستهلاك السياق; محرك خدمة كتالوجات $1/50; تنظيف دفعات منتجات
- **Known limitations:** بدء بطيء ~9ث; 46 أداة تستهلك سياقاً: فعّل عند الحاجة فقط; العربية RTL غير مختبرة; لا ينظف كتالوجاً وحده: تكرار قريب 0/35; أبطأ 10-44x من openpyxl/pandas في خط الكتالوج; حقن صيغ: =2+2 تُخزن صيغة; فرز بأسماء الترويسات فشل
- **Alternatives:** primary=openpyxl/pandas scripts · secondary=UNKNOWN · offline=ffmpeg
- **Fallback:** Keep current ffmpeg/GSAP pipeline; candidate is optional. · **Rollback:** Remove isolated install; production pipeline unchanged.
- **Test results:** Isolated test 2026-12-23: pip install 110s, venv 89MB, stdio server listed 46 tools, create_workbook produced valid 4,755-byte xlsx; startup+call ~9s (slow). Arabic RTL untested. Catalog benchmark 2026-12-23 (50/200/1000 messy synthetic products, Arabic/English): MCP warm 4.68/2.98/9.33s vs openpyxl/pandas 0.095/0.205/1.232s (10-44x slower), cold start 9.8-26.3s, equal output quality because cleaning logic was ours; native remove_duplicates removed 0/35 near-duplicates at 200; ~23.8k context tokens for a $1/50 task. VERDICT: NOT adopted as catalog engine for $1/50 service (~55/100 for that use); optional narrow interactive editor only with --allow-dir and reduced --tools. · **Security:** Source documented 2026-12-23; audit skill scripts/deps before any install; least privilege. · **Next review:** 2026-12-29
- **Last activity:** 2026-12-22 · **Example:** excel-mcp-server stdio (EXCEL_FILES_PATH=<isolated dir>)

Agent guidance: use only if it solves your current problem and beats your current method. Approved+scored first; unscored are candidates, not recommendations. Project/owner rules override this card.
