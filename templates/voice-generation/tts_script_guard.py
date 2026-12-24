#!/usr/bin/env python3
"""Pre-synthesis TTS script guard (ours, MIT, stdlib only).

Capability 3 (correct Arabic voice) fails before synthesis when the
script itself is not speakable: digits/%/units a voice reads wrong,
Latin runs, abbreviations, breathless sentences, missing terminal
punctuation (the voice never lands), repeated words, URLs/emails,
emoji/markup. tashkeel_gate.py checks diacritics; this checks
speakability. PASS = safe to synthesize and listen, never a
pronunciation guarantee; human listening stays final.

Usage: python3 tts_script_guard.py script.txt   (or stdin, or --text)
Exit 1 when any defect is found.
"""
import argparse, json, re, sys, unicodedata

AR = re.compile(r"[؀-ۿ]")
LATIN = re.compile(r"[A-Za-z]{2,}")
DIGIT = re.compile(r"[0-9٠-٩۰-۹]")
SENT = re.compile(r"[^.!؟?…\n]+[.!؟?…]?")
URL = re.compile(r"https?://|www\.|\S+@\S+\.\S+")
EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿]")
MARKUP = re.compile(r"[#*_`<>|~^\\{}\[\]]")
ABBREV = {"د", "م", "هـ", "ق", "ص", "ج", "إلخ", "الخ"}


def analyze(text):
    text = unicodedata.normalize("NFC", text).strip()
    defects, warnings = [], []
    words = text.split()
    if not words:
        return {"pass": False, "defects": ["empty script"], "warnings": [],
                "metrics": {"words": 0}}
    if DIGIT.search(text):
        defects.append("digits present: spell numbers out for TTS "
                       f"({sorted(set(DIGIT.findall(text)))})")
    if "%" in text or "٪" in text:
        defects.append("percent sign: write بالمئة in words")
    latin = LATIN.findall(text)
    if latin:
        defects.append(f"Latin runs TTS may misread: {latin[:5]}")
    if URL.search(text):
        defects.append("URL/email in script: never spoken, remove")
    if EMOJI.search(text):
        defects.append("emoji in script: remove before synthesis")
    if MARKUP.search(text):
        defects.append("markup characters (#*_`<>|...) in script")
    if "(" in text or ")" in text:
        warnings.append("parentheses: voice pauses oddly, prefer commas")
    if "ــ" in text:
        warnings.append("tatweel stretching may distort duration")
    bare = [re.sub(r"[ً-ٰٟ]", "", w).strip(".,!?؟…:؛«»\"'") for w in words]
    for raw, a, b in zip(words, bare, bare[1:]):
        if re.search(r"[.!؟?…]$", raw):
            continue  # repeat across a sentence boundary can be legitimate
        if a and a == b and len(a) > 2:
            defects.append(f"repeated word: {a}")
            break
    for w in bare:
        if w in ABBREV:
            warnings.append(f"abbreviation '{w}': spell it out")
            break
    sents = [s.strip() for s in SENT.findall(text) if s.strip()]
    longest = 0
    for s in sents:
        n = len(s.split())
        longest = max(longest, n)
        if n > 25:
            defects.append(f"breathless sentence {n} words > 25: split it")
        if n >= 4 and not re.search(r"[.!؟?…]$", s):
            warnings.append("sentence without terminal punctuation: "
                            "voice may not land the pause")
    ar_share = len(AR.findall(text)) / max(len(re.sub(r"\s", "", text)), 1)
    if ar_share < 0.5:
        warnings.append(f"Arabic share {ar_share:.0%} < 50%: wrong script?")
    return {"pass": not defects, "defects": defects, "warnings": warnings,
            "metrics": {"words": len(words), "sentences": len(sents),
                        "longest_sentence_words": longest,
                        "arabic_share": round(ar_share, 3)}}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("script", nargs="?", help="script .txt path")
    p.add_argument("--text", help="script text directly")
    a = p.parse_args()
    if a.text:
        text = a.text
    elif a.script:
        text = open(a.script, encoding="utf-8").read()
    else:
        text = sys.stdin.read()
    r = analyze(text)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r["pass"] else 1)
