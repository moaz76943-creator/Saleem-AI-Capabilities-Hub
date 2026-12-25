# Best in reels-critique-repair — مرتب من الأفضل للأقل

معيار الترتيب (دائم): الخاملة ⏳ (لا تحديث >12 شهراً، last_activity) تنزل آخر طبقتها.  1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[FFmpeg](../../catalog/cards/ffmpeg.md)** (`ffmpeg`) [TESTED/90] ترخيص: LGPL-2.1+ / GPL depending on build configuration - verify your build — وظيفته هنا: تجميد/صمت/علو صوت مقاس
2. **[auto-editor (automatic silence/loudness cutting)](../../catalog/cards/auto-editor.md)** (`auto-editor`) [TESTED/84] ترخيص: Unlicense / public domain — وظيفته هنا: إصلاح سكتات آلي
3. **[Reels Visual Critic](../../catalog/cards/reels-visual-critic.md)** (`reels-visual-critic`) [APPROVED/84] ترخيص: MIT — وظيفته هنا: نقد بصري وإصلاح
4. **[PySceneDetect (scene cut detection)](../../catalog/cards/pyscenedetect.md)** (`pyscenedetect`) [TESTED/82] ترخيص: BSD-3-Clause — وظيفته هنا: تغير مشهد معنوي
5. **[Film Scene Method (ours)](../../catalog/cards/film-scene-method.md)** (`film-scene-method`) [TESTED/80] ترخيص: MIT — وظيفته هنا: تشخيص أقل تغيير مقاس
6. **[Frame Guard Checker (ours)](../../catalog/cards/frame-guard-check.md)** (`frame-guard-check`) [TESTED/80] ترخيص: MIT — وظيفته هنا: قياس عيب محدد بمكانه: نعومة/ضغط/تباين
7. **[Silero VAD (voice activity detection)](../../catalog/cards/silero-vad.md)** (`silero-vad`) [TESTED/80] ترخيص: MIT — وظيفته هنا: سكتات/كلام
8. **[video-qa-mcp (motion/facts critique gate)](../../catalog/cards/video-qa-mcp.md)** (`video-qa-mcp`) [TESTED/79] ترخيص: MIT — وظيفته هنا: Zero-dependency Node CLI+MCP over ffmpeg/ffprobe: static-span/sparse-windows, uniform-drift (frame-diff CV), crowded moving blocks, mid-film black, silent/quiet audio vs -14 LUFS, platform safe-zone edge intrusion, hook/attention/cover probes, facts unverified-number check, blind-review pack.
9. **[Retention Exit Analyzer (ours)](../../catalog/cards/retention-exit-analyzer.md)** (`retention-exit-analyzer`) [TESTED/78] ترخيص: MIT — وظيفته هنا: Per-second retention CSV -> hook 2s, completion, mean, biggest drop, 3s exit window, A/B winner; plus signal_calibration.py backtesting whether trusted pre-publish signals predict real outcomes on mature published Reels.
10. **[shortform-qc (pre-publish short-form QC gate)](../../catalog/cards/shortform-qc.md)** (`shortform-qc`) [TESTED/78] ترخيص: Apache-2.0 — وظيفته هنا: Zero-dependency Node CLI over ffmpeg/ffprobe: -14 LUFS/true-peak, Rec.709 triple-tag+limited range, resolution/fps/duration/A-V sync, exact frame count, duplicated-frame ratio + freezes, SRT readability (42 chars/line, 2 lines, 17 cps), platform safe-zone + license helpers.
11. **[reelbench-skills (video-shots/video-sync/video-scrub)](../../catalog/cards/reelbench-skills.md)** (`reelbench-skills`) [TESTED/76] ترخيص: Apache-2.0 — وظيفته هنا: جدول لقطات وبوابات جودة قبل/بعد الإصلاح
12. **[YouTube Agent Skill (11 skills + 6 local Python tools)](../../catalog/cards/youtube-agent-skill.md)** (`youtube-agent-skill`) [TESTED/76] ترخيص: MIT — وظيفته هنا: ترتيب outlier مقابل وسيط القناة نفسها وقراءة تسرب الاحتفاظ؛ الهوك العربي لا يعمل فيها
13. **[faster-whisper (CTranslate2 Whisper ASR)](../../catalog/cards/faster-whisper.md)** (`faster-whisper`) [TESTED/72] ترخيص: MIT code — وظيفته هنا: توقيت كلمات ونطق
14. **[moviepy (Python video editing)](../../catalog/cards/moviepy.md)** (`moviepy`) [TESTED/72] ترخيص: MIT — وظيفته هنا: إعادة رندر إصلاح برمجياً بعد نقد؛ ffmpeg يبقى الأساسي وأخف.
15. **[whisper.cpp (local Whisper ASR, C/C++)](../../catalog/cards/whisper-cpp.md)** (`whisper-cpp`) [TESTED/58] ترخيص: MIT code — وظيفته هنا: فحص نطق محلي
16. **[rea-video](../../catalog/cards/rea-video.md)** (`rea-video`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 — وظيفته هنا: هندسة عكسية لقطة بلقطة
17. **[Higgsfield Film Take Check](../../catalog/cards/higgsfield-film-take-check.md)** (`higgsfield-film-take-check`) [EXPERIMENTAL/unscored] ترخيص: UNKNOWN — وظيفته هنا: عيب بتوقيت ← إصلاح السطر المسؤول فقط
18. **[Tesseract OCR (on-screen text extraction)](../../catalog/cards/tesseract-ocr.md)** (`tesseract-ocr`) [UNDER_REVIEW/unscored] ترخيص: Apache-2.0 code and tessdata models — وظيفته هنا: نص هوك/كابشن من إطار
19. **[OpenMontage](../../catalog/cards/openmontage.md)** (`openmontage`) [UNDER_REVIEW/unscored] ترخيص: AGPL-3.0 — وظيفته هنا: تحرير/إصلاح بوكلاء
