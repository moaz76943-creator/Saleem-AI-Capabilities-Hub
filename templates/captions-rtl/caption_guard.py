#!/usr/bin/env python3
"""Caption guard for Arabic RTL karaoke SRT before render (stdlib, MIT, ours).

Production rule: 2-3 words per caption, synced to voice, readable at a
glance on a phone. This guard checks the SRT itself before burning it in:

- parse errors, empty cues, out-of-order / overlapping cues;
- chunk size outside 1-3 words (karaoke rule; 1-word chunk = warning);
- cue duration < 0.35 s (flash) or > 2.0 s (stale chunk);
- reading speed > 21 chars/s (defect) / > 17 (warning);
- gap between cues > 1.0 s (dead screen) / > 0.5 s (warning);
- first cue starting after 0.5 s (hook without caption);
- with --duration: last cue ending > 0.6 s before video end;
- Latin-letter share > 40% of letters (wrong-language cue suspicion);
- bidi control characters, tatweel runs, line > 30 chars or > 2 lines;
- identical consecutive cues (stuck caption).

It cannot judge sync against the actual voice or visual beauty:
cut_guard.py timing + human viewing stay final.
"""
import argparse, json, re, sys

TS = re.compile(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)")
BIDI = set("‪‫‬‭‮⁦⁧⁨⁩‎‏")
ARABIC = re.compile(r"[؀-ۿ]")
LATIN = re.compile(r"[A-Za-z]")

def parse(text):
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

def analyze(text, duration=None):
    cues, defects = parse(text)
    warnings = []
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
            cps = len(plain) / dur
            if cps > 21:
                defects.append(f"cue {i+1}: reading speed {cps:.0f} chars/s > 21")
            elif cps > 17:
                warnings.append(f"cue {i+1}: reading speed {cps:.0f} chars/s")
        lines = c["text"].splitlines()
        if len(lines) > 2:
            defects.append(f"cue {i+1}: {len(lines)} lines > 2")
        if any(len(l) > 30 for l in lines):
            defects.append(f"cue {i+1}: line > 30 chars")
        if any(ch in BIDI for ch in plain):
            defects.append(f"cue {i+1}: bidi control character")
        if "ــ" in plain:
            defects.append(f"cue {i+1}: tatweel run")
        ar, la = len(ARABIC.findall(plain)), len(LATIN.findall(plain))
        if ar + la and la / (ar + la) > 0.4:
            defects.append(f"cue {i+1}: Latin share {la/(ar+la):.0%} > 40%")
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
    ap.add_argument("srt")
    ap.add_argument("--duration", type=float)
    a = ap.parse_args()
    with open(a.srt, encoding="utf-8") as f:
        r = analyze(f.read(), a.duration)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r["pass"] else 1)

if __name__ == "__main__":
    main()
