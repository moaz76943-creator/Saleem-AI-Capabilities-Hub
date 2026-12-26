# 2026-12-26 templates/skills/MCP — silent font substitution gate

Candidates (live search 2026-12-26): legendaai (tiagomaker, MIT, 0 stars,
created 2026-12-01, CLI+MCP word captions via faster-whisper ASR) documented
no-add — ASR-timestamp generation is narrower than known-script + fairforth
align (MAE 47ms) + locked caption spec; presets ask Montserrat/Inter/Roboto
not bundled. yubraaj11/ffmpeg-mcp (MIT, 16 stars, 2026-12-22) no-add —
beat-synced/music features banned, Pillow captions, overlaps kinocut/
ffmpeg-skill (QUARANTINED, owner approval). AutoShorts (MIT) no-add —
long-video clipping + auto-post token custody vs Actions single exit.
Concat/schneidi (AGPL GUI editors) no-add — GUI scope, not factory.

Applied legendaai's documented trap independently: libass/fontconfig
silently substitutes a missing Fontname, so burned caption font (width/
look) differs from design and guard width estimates use wrong metrics.
Measured at 94px bold: intended Noto Sans ExtraCondensed "Why honey
folds" 598px vs Montserrat-missing fallback Noto Sans 773px (+29%);
"never splashes down" 752 vs 976px. Real exposure: 31 of our ASS files
request Cairo, not installed here (fallback Noto Sans).

caption_guard v2.6: style Fontname (+bold) and inline \fn overrides
resolved via fc-match; resolved family != requested = defect naming the
fallback; fc-match absent = unverified (no defect, portability).
Head-to-head same 5 planted ASS: old blind 3/3 missing-font cases,
new FAIL 3/3 exact; installed ExtraCondensed/DejaVu 0 false positives;
real golden captions-v3/v6 0 font defects; real Cairo captions.ass
(microwave-myth) font defect exposed. Registry unchanged 307,
validate OK, golden 9 pass.
