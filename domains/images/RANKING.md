# Best in images — مرتب من الأفضل للأقل

معيار الترتيب (دائم): 1) المعتمدة/المختبرة بدرجة مختبرة تنازلياً. 2) قيد المراجعة بلا درجة مخترعة، مرتبة بـ domain_priority الصريح في السجل (ملاءمة لضعفنا الموثق + صيانة + ترخيص؛ الافتراضي 50 إن غاب). 3) المهجورة ثم المحجورة/المرفوضة آخراً مع السبب. كل سطر: الاسم، الحالة، الدرجة، الترخيص، وملاحظة وظيفة القسم (domain_notes) أو الوصف.

1. **[Language Data Audit](../../catalog/cards/language-data-audit.md)** (`language-data-audit`) [APPROVED/88] ترخيص: MIT — وظيفته هنا: Read-only audit of language datasets and image/translation links, hash-proven unchanged.
2. **[sharp](../../catalog/cards/sharp.md)** (`sharp`) [TESTED/86] ترخيص: Apache-2.0 — وظيفته هنا: Fast image resize/composite/format conversion (libvips) for thumbnails, Reel covers, dataset images.
3. **[Pillow](../../catalog/cards/pillow.md)** (`pillow`) [TESTED/85] ترخيص: MIT-CMU — وظيفته هنا: تحويل الصور للتطبيق وضبط المقاسات · lossless WebP thumbnails 256/512
4. **[ImageMagick](../../catalog/cards/imagemagick.md)** (`imagemagick`) [TESTED/84] ترخيص: ImageMagick License — وظيفته هنا: تركيب الصور ومعاينة الهاتف · composite and resize a phone preview
5. **[@resvg/resvg-js (resvg SVG renderer)](../../catalog/cards/resvg-js.md)** (`resvg-js`) [TESTED/84] ترخيص: MPL-2.0 — وظيفته هنا: Rust resvg SVG-to-PNG renderer via napi-rs: deterministic rendering with explicit font files, no system fontconfig dependence.
6. **[Inkscape](../../catalog/cards/inkscape.md)** (`inkscape`) [TESTED/81] ترخيص: GPL-2.0-or-later — وظيفته هنا: رسم وتصدير طبقات شفافة للأنيميشن · SVG to transparent PNG overlays
7. **[python-arabic-reshaper + python-bidi](../../catalog/cards/arabic-reshaper-bidi.md)** (`arabic-reshaper-bidi`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: Reshapes Arabic letters to presentation forms + bidi ordering for renderers without Arabic shaping (e.g. Pillow without libraqm, some game/canvas engines).
8. **[Blender](../../catalog/cards/blender.md)** (`blender`) [UNDER_REVIEW/unscored] ترخيص: GPL-3.0-or-later — وظيفته هنا: 3D modeling, animation, simulation, rendering; Python scripting.
9. **[Fabric.js (canvas editor library)](../../catalog/cards/fabric-js.md)** (`fabric-js`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: Interactive canvas object model: editors, template designers, SVG-to-canvas and canvas-to-SVG; browser-first.
10. **[Lucide Icons (SVG icon set)](../../catalog/cards/lucide-icons.md)** (`lucide-icons`) [UNDER_REVIEW/unscored] ترخيص: ISC — وظيفته هنا: 2000+ consistent stroke SVG icons, usable in apps, thumbnails and marketing graphics.
11. **[OxiPNG (PNG optimizer)](../../catalog/cards/oxipng.md)** (`oxipng`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: Multithreaded lossless PNG optimizer in Rust; shrinks app/store/Reels PNG assets without quality loss.
12. **[rembg (background removal)](../../catalog/cards/rembg.md)** (`rembg`) [UNDER_REVIEW/unscored] ترخيص: MIT code — وظيفته هنا: Python background-removal tool (ONNX models: u2net/isnet/birefnet family) for cutouts in thumbnails/design assets.
13. **[Satori (HTML/CSS to SVG)](../../catalog/cards/satori.md)** (`satori`) [UNDER_REVIEW/unscored] ترخيص: MPL-2.0 — وظيفته هنا: Vercel library converting HTML/CSS (JSX-like) to SVG, built for OG/social images; pair with resvg/sharp to rasterize.
14. **[SVGO (SVG optimizer)](../../catalog/cards/svgo.md)** (`svgo`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: Node.js SVG optimizer CLI/library: removes metadata/comments, minifies paths and numbers.
15. **[VTracer (raster to SVG)](../../catalog/cards/vtracer.md)** (`vtracer`) [UNDER_REVIEW/unscored] ترخيص: MIT — وظيفته هنا: Converts raster images (PNG/JPG) to vector SVG paths; useful to turn generated/diagram assets into scalable Reels graphics.
