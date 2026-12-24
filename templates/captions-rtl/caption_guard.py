#!/usr/bin/env python3
"""Caption guard for Arabic RTL karaoke SRT/ASS before render (stdlib, MIT, ours).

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
import argparse, json, re, sys, unicodedata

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
                cues.append({"start": start, "end": end, "text": plain,
                             "karaoke_cs": karaoke_cs})
    return cues, errors, meta


def analyze(text, duration=None):
    is_ass = "[events]" in text.lower() and "dialogue:" in text.lower()
    if is_ass:
        cues, defects, meta = parse_ass(text)
    else:
        cues, defects, meta = (*parse_srt(text), {})
    warnings = []
    if is_ass:
        if meta.get("PlayResX") != 1080 or meta.get("PlayResY") != 1920:
            warnings.append(f"PlayRes {meta.get('PlayResX')}x{meta.get('PlayResY')} != 1080x1920")
        scale = 1920 / meta["PlayResY"] if meta.get("PlayResY") else 1.0
        for st in meta.get("styles", []):
            name = st.get("name", "?")
            try:
                fs = float(st.get("fontsize", 0)) * scale
                if fs and fs < 44:
                    defects.append(f"style {name}: Fontsize {fs:.0f} scaled < 44 (unreadable on phone)")
            except ValueError:
                warnings.append(f"style {name}: unparseable Fontsize {st.get('fontsize')!r}")
            try:
                align = int(st.get("alignment", 2))
            except ValueError:
                align = 2
            if align != 2:
                warnings.append(f"style {name}: Alignment {align} != 2 (bottom-center)")
            if align in (1, 2, 3):
                try:
                    mv = float(st.get("marginv", 0)) * scale
                    if mv < 180:
                        defects.append(f"style {name}: MarginV {mv:.0f} scaled < 180 (under platform UI)")
                except ValueError:
                    warnings.append(f"style {name}: unparseable MarginV {st.get('marginv')!r}")
    if not cues:
        defects.append("no cues parsed")
        return {"pass": False, "defects": defects, "warnings": warnings, "cues": 0}
    if cues[0]["start"] > 0.5:
        defects.append(f"first cue late: {cues[0]['start']:.2f}s > 0.50s")
    for i, c in enumerate(cues):
        dur = c["end"] - c["start"]
        words = c["text"].split()
        plain = c["text"].replace("\n", " ")
        if dur <= 0:
            defects.append(f"cue {i+1}: non-positive duration")
        elif dur < 0.35:
            defects.append(f"cue {i+1}: flash duration {dur:.2f}s")
        elif dur > 2.0:
            defects.append(f"cue {i+1}: stale duration {dur:.2f}s")
        if not words:
            defects.append(f"cue {i+1}: empty text")
        elif len(words) > 3:
            defects.append(f"cue {i+1}: {len(words)} words > 3 (karaoke chunk)")
        elif len(words) == 1:
            warnings.append(f"cue {i+1}: single-word chunk")
        if dur > 0:
            cps = visible_len(plain) / dur
            if cps > 21:
                defects.append(f"cue {i+1}: reading speed {cps:.0f} chars/s > 21")
            elif cps > 17:
                warnings.append(f"cue {i+1}: reading speed {cps:.0f} chars/s")
        lines = c["text"].splitlines()
        if len(lines) > 2:
            defects.append(f"cue {i+1}: {len(lines)} lines > 2")
        if any(visible_len(l) > 30 for l in lines):
            defects.append(f"cue {i+1}: line > 30 chars")
        if any(ch in BIDI for ch in plain):
            defects.append(f"cue {i+1}: bidi control character")
        if "ــ" in plain:
            defects.append(f"cue {i+1}: tatweel run")
        ar, la = len(ARABIC.findall(plain)), len(LATIN.findall(plain))
        if ar + la and la / (ar + la) > 0.4:
            defects.append(f"cue {i+1}: Latin share {la/(ar+la):.0%} > 40%")
        if is_ass and dur > 0:
            ks = c.get("karaoke_cs") or []
            if not ks:
                warnings.append(f"cue {i+1}: no karaoke tags (static caption)")
            else:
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
        if i:
            prev = cues[i-1]
            if c["start"] < prev["end"]:
                defects.append(f"cue {i+1}: overlaps previous by {prev['end']-c['start']:.2f}s")
            gap = c["start"] - prev["end"]
            if gap > 1.0:
                defects.append(f"cue {i+1}: gap {gap:.2f}s > 1.0s")
            elif gap > 0.5:
                warnings.append(f"cue {i+1}: gap {gap:.2f}s")
            if plain and plain == prev["text"].replace("\n", " "):
                defects.append(f"cue {i+1}: identical to previous (stuck)")
    if duration is not None and duration - cues[-1]["end"] > 0.6:
        defects.append(f"last cue ends {duration-cues[-1]['end']:.2f}s before video end")
    return {"pass": not defects, "defects": defects, "warnings": warnings,
            "cues": len(cues), "span": [cues[0]["start"], cues[-1]["end"]]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("captions")
    ap.add_argument("--duration", type=float)
    a = ap.parse_args()
    with open(a.captions, encoding="utf-8") as f:
        r = analyze(f.read(), a.duration)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r["pass"] else 1)


if __name__ == "__main__":
    main()
