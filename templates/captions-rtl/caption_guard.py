#!/usr/bin/env python3
"""Caption guard for karaoke SRT/ASS before render (stdlib, MIT, ours).

v2 (2026-12-25, English-only production): language auto-detected (Latin
majority = English, Arabic majority = Arabic RTL; --lang forces).
English word-highlight ASS (one Dialogue per spoken word, same chunk
text, colour tag moves) is grouped into chunks before timing checks:
flash/CPS/stuck apply to the chunk on screen, not to each word event.
Bottom safe zone: MarginV scaled < 380 = defect (platform UI:
description/buttons/progress; documented bottom 380px), 380-439 =
warning, > 820 = warning (over the hero). English bottom style
Fontsize scaled < 64 defect / < 76 warning (small-caption defect);
Arabic keeps < 44. Estimated English line width (0.58em/char, measured DejaVu Bold 0.555-0.621) wider
than the margin box = defect (overflow), and the estimated right edge
past x=940 = defect (under the ~140px right action rail even when the
line fits its margin box). v2.3: geometry checks follow the dominant
Dialogue style at any alignment (top/middle captions were skipped);
top-aligned MarginV < 190 = defect (under top platform UI).

Production rule: 2-3 words per caption, synced to voice, readable at a
glance on a phone. This guard checks the caption file itself before
burning it in (libass/ffmpeg). SRT and ASS (the format actually burned)
are both parsed; format is auto-detected from content.

- parse errors, empty cues, out-of-order / overlapping cues;
- chunk size outside 1-3 words (karaoke rule; 1-word chunk = warning);
- cue duration < 0.35 s (flash) or > 2.0 s (stale chunk);
- reading speed > 21 chars/s (defect) / > 17 (warning), counted on
  base letters only: Arabic diacritics (tashkeel) are combining marks,
  not extra reading load, and must not inflate CPS/line length;
- gap between cues > 1.0 s (dead screen) / > 0.5 s (warning);
- first cue starting after 0.5 s (hook without caption);
- with --duration: last cue ending > 0.6 s before video end;
- Latin-letter share > 40% of letters (wrong-language cue suspicion);
- bidi control characters, tatweel runs, line > 30 chars or > 2 lines;
- identical consecutive cues (stuck caption).
ASS only:
- karaoke \\k/\\kf/\\ko/\\K segment sum vs cue duration: highlight
  finishing > 0.25 s early (stuck highlight) or > 0.25 s late (last
  words never highlight) is a defect; no \\k tags at all = warning
  (static caption, not karaoke);
- PlayRes not 1080x1920 = warning (style sizes/margins scale wrong);
- karaoke segment count < word count (highlight skips words) = defect,
  more segments than words (syllable karaoke, not our word rule) = warning,
  a \\k0 segment = defect;
- [V4+ Styles]: Fontsize scaled to 1920 height < 44 = defect (unreadable
  on a phone), bottom alignment with MarginV scaled < 180 = defect
  (caption under platform UI: title/buttons/progress), non bottom-center
  alignment = warning.

It cannot judge sync against the actual voice or visual beauty:
cut_guard.py timing + human viewing stay final.
"""
import argparse, json, re, shutil, subprocess, sys, unicodedata

TS = re.compile(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)")
BIDI = set("‪‫‬‭‮⁦⁧⁨⁩‎‏")
ARABIC = re.compile(r"[؀-ۿ]")
LATIN = re.compile(r"[A-Za-z]")
ASS_TAG = re.compile(r"\{[^}]*\}")
KARAOKE = re.compile(r"\\[kK](?:f|o)?(\d+)")
ASS_TIME = re.compile(r"(\d+):(\d+):(\d+)[.](\d+)")


def visible_len(s):
    """Length in base characters: combining marks (tashkeel) excluded."""
    return sum(1 for ch in s if not unicodedata.combining(ch))


def parse_srt(text):
    cues, errors = [], []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [l for l in block.splitlines() if l.strip()]
        if not lines:
            continue
        m = next((TS.search(l) for l in lines if TS.search(l)), None)
        if not m:
            errors.append(f"unparseable block: {lines[0][:40]!r}")
            continue
        g = [int(x) for x in m.groups()]
        start = g[0]*3600 + g[1]*60 + g[2] + g[3]/1000
        end = g[4]*3600 + g[5]*60 + g[6] + g[7]/1000
        body = [l for l in lines if not TS.search(l) and not l.strip().isdigit()]
        cues.append({"start": start, "end": end, "text": "\n".join(body).strip()})
    return cues, errors


def _ass_seconds(raw):
    m = ASS_TIME.match(raw.strip())
    if not m:
        return None
    h, mi, s, cs = (int(x) for x in m.groups())
    return h*3600 + mi*60 + s + cs/100


def parse_ass(text):
    cues, errors, meta = [], [], {}
    section, fmt, sfmt = None, None, None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("[") and line.endswith("]"):
            section = line.lower()
            continue
        if section == "[script info]":
            m = re.match(r"(PlayRes[XY])\s*:\s*(\d+)", line)
            if m:
                meta[m.group(1)] = int(m.group(2))
        elif section in ("[v4+ styles]", "[v4 styles]"):
            if line.lower().startswith("format:"):
                sfmt = [f.strip().lower() for f in line.split(":", 1)[1].split(",")]
            elif line.lower().startswith("style:") and sfmt:
                parts = line.split(":", 1)[1].split(",", len(sfmt) - 1)
                if len(parts) == len(sfmt):
                    meta.setdefault("styles", []).append(dict(zip(sfmt, [x.strip() for x in parts])))
        elif section == "[events]":
            if line.lower().startswith("format:"):
                fmt = [f.strip().lower() for f in line.split(":", 1)[1].split(",")]
            elif line.lower().startswith("dialogue:"):
                if not fmt or "text" not in fmt:
                    errors.append("Dialogue before Format line")
                    continue
                parts = line.split(":", 1)[1].split(",", len(fmt) - 1)
                if len(parts) < len(fmt):
                    errors.append(f"short Dialogue line: {line[:40]!r}")
                    continue
                row = dict(zip(fmt, parts))
                start, end = _ass_seconds(row.get("start", "")), _ass_seconds(row.get("end", ""))
                if start is None or end is None:
                    errors.append(f"bad Dialogue time: {line[:40]!r}")
                    continue
                raw = row["text"].strip()
                karaoke_cs = [int(x) for x in KARAOKE.findall(raw)]
                plain = ASS_TAG.sub("", raw).replace("\\N", "\n").replace("\\n", "\n").strip()
                def _m(k):
                    try:
                        return float(row.get(k, 0) or 0)
                    except ValueError:
                        return 0.0
                cues.append({"start": start, "end": end, "text": plain, "raw": raw,
                             "karaoke_cs": karaoke_cs,
                             "marginl": _m("marginl"), "marginr": _m("marginr"),
                             "marginv": _m("marginv"),
                             "style": row.get("style", "").strip()})
    return cues, errors, meta



def _font_fallback(requested, bold=False):
    """Resolved family list if `requested` is NOT installed (libass will
    silently substitute another font: different width/look than the
    design, legendaai preset lesson 2026-12-26; measured fallback
    29% wider than intended ExtraCondensed at 94px, and 31 of our own
    ASS files request Cairo, which is not installed here). Returns
    None when installed or when fc-match is unavailable (unverified,
    caller warns instead of failing on other platforms)."""
    if not requested or not shutil.which("fc-match"):
        return None
    q = requested + (":bold" if bold else "")
    try:
        out = subprocess.run(["fc-match", "-f", "%{family}", q],
                             capture_output=True, text=True, timeout=5)
    except (OSError, subprocess.TimeoutExpired):
        return None
    fams = [f.strip() for f in out.stdout.split(",") if f.strip()]
    norm = lambda x: re.sub(r"[^a-z0-9]", "", x.lower())
    if any(norm(f) == norm(requested) for f in fams):
        return None
    return fams[0] if fams else "?"


def _norm_words(s):
    """Word sequence for script comparison: case/punctuation/diacritic
    differences are display choices, a dropped/duplicated/reordered word
    is a defect. Internal apostrophes kept (don't != dont is display)."""
    out = []
    for w in s.replace("\\N", " ").replace("\n", " ").split():
        w = "".join(ch for ch in w if not unicodedata.combining(ch))
        w = w.strip(".,!?;:\"'()[]{}<>«»…—–-").lower().replace("’", "'")
        if w:
            out.append(w)
    return out


def analyze(text, duration=None, lang="auto", script=None):
    is_ass = "[events]" in text.lower() and "dialogue:" in text.lower()
    if is_ass:
        cues, defects, meta = parse_ass(text)
    else:
        cues, defects, meta = (*parse_srt(text), {})
    warnings = []
    if lang == "auto":
        cue_text = " ".join(c["text"] for c in cues)
        ar_n, la_n = len(ARABIC.findall(cue_text)), len(LATIN.findall(cue_text))
        lang = "en" if la_n > ar_n else "ar"
    # group word-highlight events: consecutive same plain text, contiguous,
    # raw differs (highlight moved) -> one on-screen chunk
    chunks = []
    for c in cues:
        if (chunks and c["text"] == chunks[-1]["text"]
                and abs(c["start"] - chunks[-1]["end"]) < 0.05
                and c.get("raw") != chunks[-1]["events"][-1].get("raw")):
            chunks[-1]["end"] = c["end"]
            chunks[-1]["events"].append(c)
        else:
            chunks.append({"start": c["start"], "end": c["end"],
                           "text": c["text"], "events": [c]})
    if is_ass:
        if meta.get("PlayResX") != 1080 or meta.get("PlayResY") != 1920:
            warnings.append(f"PlayRes {meta.get('PlayResX')}x{meta.get('PlayResY')} != 1080x1920")
        scale = 1920 / meta["PlayResY"] if meta.get("PlayResY") else 1.0
        meta["bottom_styles"] = []
        # v2.3: the caption style is the one most Dialogue events use,
        # whatever its alignment. Old guard skipped non-bottom styles
        # wholesale, so a top/middle caption (our honey v2 is Alignment
        # 7) escaped fontsize/safe-zone/width checks entirely; a tiny
        # 36px top caption and one under the top UI both passed.
        from collections import Counter
        dominant = Counter(c.get("style", "") for c in cues).most_common(1)
        dominant = dominant[0][0] if dominant else None
        for st in meta.get("styles", []):
            name = st.get("name", "?")
            try:
                align = int(st.get("alignment", 2))
            except ValueError:
                align = 2
            if align not in (1, 2, 3) and name != dominant:
                continue  # top brand/badge style: not the caption
            if align in (1, 3):
                warnings.append(f"style {name}: Alignment {align} != 2 (bottom-center)")
            # v2.6 silent font substitution: libass/fontconfig replaces a
            # missing Fontname without any error, so the burned caption
            # is a different font (width/look) than designed and every
            # width estimate in this guard is for the wrong metrics.
            font = st.get("fontname", "").strip()
            bold = str(st.get("bold", "0")).strip() in ("-1", "1")
            fb = _font_fallback(font, bold)
            if fb:
                defects.append(f"style {name}: font {font!r} not installed "
                               f"(libass silently falls back to {fb!r}; "
                               f"install it or rename style to an installed font)")
            # v2.5 locked spec: transparent caption, NO black box.
            # BorderStyle 3 = opaque box behind text (BackColour);
            # ASS colour alpha 00=opaque .. FF=transparent, so a
            # BorderStyle-3 style only escapes if fully transparent.
            # Guard never read BorderStyle: a boxed caption passed.
            if str(st.get("borderstyle", "1")).strip() == "3":
                m = re.match(r"&H([0-9A-Fa-f]{2})", st.get("backcolour", ""))
                alpha = int(m.group(1), 16) if m else 0
                if alpha < 0xF0:
                    defects.append(f"style {name}: BorderStyle 3 opaque box "
                                   f"(BackColour alpha {alpha:02X}) — locked spec: transparent, no black box")
                else:
                    warnings.append(f"style {name}: BorderStyle 3 but BackColour fully transparent")
            # v2.8 style-level invisibility/shrink bypasses: PrimaryColour
            # alpha (00=opaque..FF=transparent) and ScaleX/ScaleY were
            # never read, so a perfect 94px/MarginV580 style could burn
            # 75%-transparent or 50%-squashed text. Measured 2026-12-26:
            # 3 of our own styles carry PrimaryColour alpha 99.
            pm = re.match(r"&H([0-9A-Fa-f]{2})([0-9A-Fa-f]{6})",
                          st.get("primarycolour", ""))
            if pm:
                pa = int(pm.group(1), 16)
                if pa >= 0xC0:
                    defects.append(f"style {name}: PrimaryColour alpha "
                                   f"{pa:02X} >= C0 (caption near-invisible)")
                elif pa >= 0x80:
                    warnings.append(f"style {name}: PrimaryColour alpha "
                                    f"{pa:02X} >= 80 (caption washed out)")
                # Karaoke fill uses SecondaryColour: same RGB as primary
                # (or transparent) = highlight moves invisibly. Only
                # when this style is dominant AND the file really uses
                # \\k tags (title styles legitimately share colours).
                if name == dominant and any(c.get("karaoke_cs") for c in cues):
                    sm = re.match(r"&H([0-9A-Fa-f]{2})([0-9A-Fa-f]{6})",
                                  st.get("secondarycolour", ""))
                    if sm and int(sm.group(1), 16) >= 0xC0:
                        defects.append(f"style {name}: SecondaryColour alpha "
                                       f"{sm.group(1).upper()} >= C0 "
                                       f"(karaoke highlight invisible)")
                    elif sm and sm.group(2).upper() == pm.group(2).upper():
                        defects.append(f"style {name}: SecondaryColour == "
                                       f"PrimaryColour (karaoke highlight "
                                       f"indistinguishable)")
            for axis in ("scalex", "scaley"):
                try:
                    sv = float(st.get(axis, 100) or 100)
                except ValueError:
                    continue
                if sv < 70:
                    defects.append(f"style {name}: {axis} {sv:.0f}% < 70% "
                                   f"(caption squashed unreadable)")
            try:
                fs = float(st.get("fontsize", 0)) * scale
                lo, warn = (64, 76) if lang == "en" else (44, 44)
                if fs and fs < lo:
                    defects.append(f"style {name}: Fontsize {fs:.0f} scaled < {lo} (unreadable on phone)")
                elif fs and fs < warn:
                    warnings.append(f"style {name}: Fontsize {fs:.0f} scaled < {warn} (small caption)")
                ml = float(st.get("marginl", 0)) * scale
                mr = float(st.get("marginr", 0)) * scale
                meta["bottom_styles"].append((name, fs, ml, mr, align))
            except ValueError:
                warnings.append(f"style {name}: unparseable Fontsize {st.get('fontsize')!r}")
            try:
                mv = float(st.get("marginv", 0)) * scale
                if align in (7, 8, 9):
                    # MarginV counts from the TOP here; platform header/
                    # search strip is ~190px (10% of 1920, documented
                    # 2026-12-25 safe-zone sources).
                    if mv < 190:
                        defects.append(f"style {name}: top MarginV {mv:.0f} scaled < 190 (under top platform UI)")
                elif align in (1, 2, 3) and mv < 380:
                    defects.append(f"style {name}: MarginV {mv:.0f} scaled < 380 (under platform UI)")
                elif align in (1, 2, 3) and mv < 440:
                    warnings.append(f"style {name}: MarginV {mv:.0f} scaled in 380-439 (close to platform UI)")
                elif align in (1, 2, 3) and mv > 820:
                    warnings.append(f"style {name}: MarginV {mv:.0f} scaled > 820 (caption over hero)")
            except ValueError:
                warnings.append(f"style {name}: unparseable MarginV {st.get('marginv')!r}")
    if not cues:
        defects.append("no cues parsed")
        return {"pass": False, "defects": defects, "warnings": warnings, "cues": 0, "lang": lang}
    if chunks[0]["start"] > 0.5:
        defects.append(f"first cue late: {chunks[0]['start']:.2f}s > 0.50s")
    for i, c in enumerate(chunks):
        dur = c["end"] - c["start"]
        words = c["text"].split()
        plain = c["text"].replace("\n", " ")
        if dur <= 0:
            defects.append(f"cue {i+1}: non-positive duration")
        elif dur < 0.30:
            defects.append(f"cue {i+1}: flash duration {dur:.2f}s")
        elif dur < 0.40:
            warnings.append(f"cue {i+1}: short duration {dur:.2f}s")
        elif dur > 2.0:
            defects.append(f"cue {i+1}: stale duration {dur:.2f}s")
        if not words:
            defects.append(f"cue {i+1}: empty text")
        elif not any(ch.isalnum() for ch in plain):
            # v2.2 orphan punctuation chunk (cornball subtitles lesson:
            # filter punctuation-only tokens before karaoke emission)
            defects.append(f"cue {i+1}: punctuation-only chunk {plain!r} (orphan)")
        elif len(words) > 3:
            defects.append(f"cue {i+1}: {len(words)} words > 3 (karaoke chunk)")
        elif len(words) == 1:
            warnings.append(f"cue {i+1}: single-word chunk")
        if dur > 0:
            cps = visible_len(plain) / dur
            cps_hi, cps_warn = (28, 22) if lang == "en" else (21, 17)
            if cps > cps_hi:
                defects.append(f"cue {i+1}: reading speed {cps:.0f} chars/s > {cps_hi}")
            elif cps > cps_warn:
                warnings.append(f"cue {i+1}: reading speed {cps:.0f} chars/s")
        lines = c["text"].splitlines()
        if len(lines) > 2:
            defects.append(f"cue {i+1}: {len(lines)} lines > 2")
        if any(visible_len(l) > 30 for l in lines):
            defects.append(f"cue {i+1}: line > 30 chars")
        # v2.5 locked factory spec: caption chunk <= 15 chars (94px
        # auto-fit, width <= 860px). Guard allowed 30-char lines, so
        # 18-19 char chunks (real honey v6) passed this check.
        if lang == "en" and visible_len(plain) > 15:
            defects.append(f"cue {i+1}: chunk {visible_len(plain)} chars > 15 (locked caption spec)")
        if any(ch in BIDI for ch in plain):
            defects.append(f"cue {i+1}: bidi control character")
        if "ــ" in plain:
            defects.append(f"cue {i+1}: tatweel run")
        ar, la = len(ARABIC.findall(plain)), len(LATIN.findall(plain))
        if lang == "ar" and ar + la and la / (ar + la) > 0.4:
            defects.append(f"cue {i+1}: Latin share {la/(ar+la):.0%} > 40%")
        if lang == "en" and ar + la and ar / (ar + la) > 0.4:
            defects.append(f"cue {i+1}: Arabic share {ar/(ar+la):.0%} > 40% (wrong language)")
        if is_ass and dur > 0 and len(c["events"]) == 1:
            ks = c["events"][0].get("karaoke_cs") or []
            if not ks and not any(len(ch["events"]) > 1 for ch in chunks):
                warnings.append(f"cue {i+1}: no karaoke tags (static caption)")
            elif ks:
                if 0 in ks:
                    defects.append(f"cue {i+1}: karaoke segment of 0cs (word never highlights)")
                if len(ks) < len(words):
                    defects.append(f"cue {i+1}: {len(ks)} karaoke segments < {len(words)} words (highlight skips words)")
                elif len(ks) > len(words):
                    warnings.append(f"cue {i+1}: {len(ks)} karaoke segments > {len(words)} words (syllable karaoke)")
                ksum = sum(ks) / 100
                if dur - ksum > 0.25:
                    defects.append(f"cue {i+1}: karaoke ends {dur-ksum:.2f}s before cue end (stuck highlight)")
                elif ksum - dur > 0.25:
                    defects.append(f"cue {i+1}: karaoke overruns cue by {ksum-dur:.2f}s (last words never highlight)")
        if len(c["events"]) > 1:
            if len(c["events"]) < len(words):
                warnings.append(f"cue {i+1}: {len(c['events'])} highlight events < {len(words)} words")
            for e in c["events"]:
                hd = e["end"] - e["start"]
                if hd < 0.05:
                    warnings.append(f"cue {i+1}: word highlight {hd:.2f}s < 0.05s (invisible flash)")
                elif hd > 1.20:
                    # measured 2026-12-25 on 1018 real highlight events:
                    # median 0.35s, p95 0.79s; >1.20s = highlight held
                    # through a speech pause (chunk spans sentence gap)
                    defects.append(f"cue {i+1}: word highlight held {hd:.2f}s > 1.20s (stuck through pause; split chunk at sentence gap)")
                elif hd > 0.90:
                    warnings.append(f"cue {i+1}: word highlight held {hd:.2f}s > 0.90s (long hold)")
        for name, fs, ml, mr, align in (meta.get("bottom_styles", []) if lang == "en" else []):
            for l in lines:
                est = visible_len(l) * fs * 0.58
                if not fs:
                    break
                # v2.3 right action rail: fitting the margin box is not
                # enough when MarginR is small — a centred 974px line
                # with 40/40 margins fits its 1000px box yet ends at
                # x=1027, under the like/comment/share rail (~140px,
                # 13% of width, documented 2026-12-25). GOLDEN
                # MarginR 220 ends the same line at x=937.
                if align in (1, 4, 7):
                    left = ml
                elif align in (3, 6, 9):
                    left = 1080 - mr - est
                else:
                    left = (ml + 1080 - mr) / 2 - est / 2
                right = left + est
                # The margin box was a proxy for the rail before the
                # rendered edge could be computed; measured honey v2
                # lines exceed their 720px box yet end at x<=874 (safe),
                # so box overflow alone is now a warning and the actual
                # edge is the defect.
                if right > 940:
                    defects.append(f"cue {i+1}: est. line right edge {right:.0f}px > 940 (under right action rail; widen MarginR)")
                    break
                if left < 40:
                    defects.append(f"cue {i+1}: est. line left edge {left:.0f}px < 40 (clipped at frame edge)")
                    break
                if est > 1080 - ml - mr:
                    warnings.append(f"cue {i+1}: est. line width {est:.0f}px > margin box {1080-ml-mr:.0f}px (wider than planned zone, edge x={right:.0f} safe)")
                    break
        if i:
            prev = chunks[i-1]
            if prev["end"] - c["start"] > 0.03:
                defects.append(f"cue {i+1}: overlaps previous by {prev['end']-c['start']:.2f}s")
            elif c["start"] < prev["end"]:
                warnings.append(f"cue {i+1}: overlaps previous by {prev['end']-c['start']:.2f}s (rounding)")
            gap = c["start"] - prev["end"]
            if gap > 1.0:
                defects.append(f"cue {i+1}: gap {gap:.2f}s > 1.0s")
            elif gap > 0.5:
                warnings.append(f"cue {i+1}: gap {gap:.2f}s")
            elif 0.005 < gap < 0.08:
                # v2.2 flicker gap (broadcast min_gap 80ms lesson,
                # lattifai-captions documented 2026-12-25): caption
                # blinks off for 1-2 frames between chunks; extend the
                # previous chunk to this start instead. Real honey
                # captions.ass passed with seven 0.02s blinks.
                defects.append(f"cue {i+1}: flicker gap {gap:.3f}s < 0.08s (caption blinks; extend previous chunk)")
            if plain and plain == prev["text"].replace("\n", " "):
                defects.append(f"cue {i+1}: identical to previous (stuck)")
    if is_ass:
        for fn in sorted(set(re.findall(r"\\fn([^\\}]+)", " ".join(
                c.get("raw", "") for c in cues)))):
            fb = _font_fallback(fn.strip())
            if fb:
                defects.append(f"inline \\fn{fn.strip()} not installed "
                               f"(libass silently falls back to {fb!r})")
        # v2.7 inline overrides bypass every style check above: a
        # dominant-style event can \pos itself under the platform UI,
        # \fs30 shrink to unreadable, or \alpha&HFF& turn invisible
        # while its style stays a perfect 94px/MarginV580. Measured
        # 2026-12-26: 5838 \pos in our own ASS files, median y=1560
        # (alignment-5 centre, fs96 -> bottom edge ~1608, inside the
        # 380px bottom UI zone) — all passed. Dominant style only;
        # title/badge overlays legitimately position themselves.
        from collections import Counter
        _dom = Counter(c.get("style", "") for c in cues).most_common(1)
        _dom = _dom[0][0] if _dom else None
        _scale = 1920 / meta["PlayResY"] if meta.get("PlayResY") else 1.0
        _st = next((s for s in meta.get("styles", [])
                    if s.get("name") == _dom), {})
        try:
            _align0 = int(_st.get("alignment", 2))
        except ValueError:
            _align0 = 2
        try:
            _fs0 = float(_st.get("fontsize", 94)) * _scale
        except ValueError:
            _fs0 = 94.0
        _seen = set()
        for c in cues:
            if c.get("style", "") != _dom:
                continue
            raw = c.get("raw", "")
            m = re.search(r"\\an([1-9])", raw)
            align = int(m.group(1)) if m else _align0
            fs_m = re.search(r"\\fs([\d.]+)", raw)
            fs = float(fs_m.group(1)) * _scale if fs_m else _fs0
            lo = 64 if lang == "en" else 44
            if fs_m and fs < lo:
                _seen.add(f"inline \\fs{fs_m.group(1)} scaled {fs:.0f}px < {lo} "
                          f"(unreadable on phone; style Fontsize check bypassed)")
            for axis in ("fscx", "fscy"):
                m = re.search(r"\\" + axis + r"([\d.]+)", raw)
                if m and float(m.group(1)) < 70:
                    _seen.add(f"inline \\{axis}{m.group(1)} shrinks caption "
                              f"below 70% (unreadable/distorted)")
            for tag in ("alpha", "1a"):
                m = re.search(r"\\" + tag + r"&H([0-9A-Fa-f]{1,2})&?", raw)
                if m and int(m.group(1), 16) >= 0xC0:
                    _seen.add(f"inline \\{tag}&H{m.group(1).upper()}& makes "
                              f"caption near-invisible (alpha >= C0)")
            # v2.8 per-event Dialogue MarginL/R/V fields override the
            # style when non-zero (ASS spec) and were never parsed:
            # MarginV=175 events exist in our own prototypes, under
            # the platform UI, passing a perfect style. \\fad longer
            # than half the cue never reaches full opacity; \\clip
            # shorter than the font cuts the glyphs themselves.
            emv = c.get("marginv", 0) * _scale
            if emv and align in (1, 2, 3) and emv < 380:
                _seen.add(f"event MarginV {emv:.0f} scaled < 380 (under "
                          f"platform UI; style MarginV overridden)")
            if emv and align in (7, 8, 9) and emv < 190:
                _seen.add(f"event MarginV {emv:.0f} scaled < 190 (under "
                          f"top platform UI; style MarginV overridden)")
            emr = c.get("marginr", 0) * _scale
            if emr and emr < 140:
                _seen.add(f"event MarginR {emr:.0f} scaled < 140 (text "
                          f"under right action rail; style overridden)")
            dur_ms = (c["end"] - c["start"]) * 1000
            for fa, fb in re.findall(r"\\fad\((\d+),(\d+)\)", raw):
                fa, fb = int(fa), int(fb)
                if fa > 600 and fa > dur_ms / 2:
                    _seen.add(f"inline \\fad({fa},{fb}) fade-in over half "
                              f"the cue (caption never fully opaque)")
            for x1, y1, x2, y2 in re.findall(
                    r"\\clip\((-?[\d.]+),(-?[\d.]+),(-?[\d.]+),(-?[\d.]+)\)",
                    raw):
                cw = (float(x2) - float(x1)) * _scale
                ch = (float(y2) - float(y1)) * _scale
                if ch < fs * 0.8 or cw < 200:
                    _seen.add(f"inline \\clip {cw:.0f}x{ch:.0f}px cuts the "
                              f"caption glyphs (font {fs:.0f}px)")
            pts = [(float(x), float(y)) for x, y in
                   re.findall(r"\\pos\((-?[\d.]+),(-?[\d.]+)\)", raw)]
            for mv in re.findall(r"\\move\((-?[\d.]+),(-?[\d.]+),"
                                 r"(-?[\d.]+),(-?[\d.]+)", raw):
                pts += [(float(mv[0]), float(mv[1])),
                        (float(mv[2]), float(mv[3]))]
            for x, y in pts:
                y *= _scale
                # anchor row: 1-3 bottom edge at y, 4-6 centre,
                # 7-9 top edge at y (Aegisub ASS tag spec)
                bottom = y if align in (1, 2, 3) else \
                    y + fs / 2 if align in (4, 5, 6) else y + fs
                top = bottom - fs
                if bottom > 1540:
                    _seen.add(f"inline \\pos/\\move bottom edge {bottom:.0f}px "
                              f"> 1540 (under platform UI; MarginV check bypassed)")
                if top < 190:
                    _seen.add(f"inline \\pos/\\move top edge {top:.0f}px "
                              f"< 190 (under top platform UI)")
        defects.extend(sorted(_seen))
    if duration is not None and duration - chunks[-1]["end"] > 0.6:
        defects.append(f"last cue ends {duration-chunks[-1]['end']:.2f}s before video end")
    if script is not None:
        # v2.4: captions are generated from a known script (aligner input),
        # but nothing verified the burned words ARE the script words: a
        # dropped/duplicated/reordered word passed every timing/geometry
        # check. Compare grouped chunk word sequence vs script exactly.
        import difflib
        from collections import Counter
        dominant = Counter(c.get("style", "") for c in cues).most_common(1)
        dominant = dominant[0][0] if dominant else None
        # non-dominant styles are title/badge overlays, not spoken words
        # (real honey v2 Title "WATER SPLASHES. HONEY FOLDS." false-fired)
        spoken = [c for c in chunks
                  if c["events"][0].get("style", "") == dominant]
        want, got = _norm_words(script), _norm_words(
            " ".join(c["text"] for c in spoken))
        if want != got:
            shown = 0
            for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(
                    None, want, got, autojunk=False).get_opcodes():
                if tag == "equal" or shown >= 5:
                    continue
                shown += 1
                defects.append(
                    f"script mismatch at word {i1+1}: script "
                    f"{' '.join(want[i1:i2]) or '(nothing)'!r} vs caption "
                    f"{' '.join(got[j1:j2]) or '(nothing)'!r} "
                    f"(script {len(want)} words, caption {len(got)})")
    return {"pass": not defects, "defects": defects, "warnings": warnings,
            "cues": len(cues), "chunks": len(chunks), "lang": lang,
            "span": [chunks[0]["start"], chunks[-1]["end"]]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("captions")
    ap.add_argument("--duration", type=float)
    ap.add_argument("--lang", choices=["auto", "en", "ar"], default="auto")
    ap.add_argument("--script", help="file with the exact spoken script; "
                    "caption words must match it word-for-word")
    a = ap.parse_args()
    script = None
    if a.script:
        with open(a.script, encoding="utf-8") as f:
            script = f.read()
    with open(a.captions, encoding="utf-8") as f:
        r = analyze(f.read(), a.duration, a.lang, script)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r["pass"] else 1)


if __name__ == "__main__":
    main()
