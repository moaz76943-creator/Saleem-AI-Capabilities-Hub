#!/usr/bin/env python3
"""Tashkeel gate for Arabic TTS scripts (stdlib only, MIT, ours).

Capability 3 (correct, commercially licensed Arabic voice) fails most often
before synthesis: an undiacritized or wrongly diacritized script makes any
voice mispronounce. This gate measures what a human checker would catch:

- diacritic coverage: share of Arabic letters carrying a vowel mark
  (long-vowel letters ا و ي and ة/ى endings excluded from the denominator
  only when they follow a marked letter, the normal fully-vocalized style);
- undiacritized words (zero marks) in an otherwise vocalized script;
- tanween on a word starting with ال (impossible in correct Arabic);
- shadda without a following vowel mark (TTS engines guess the vowel).

It is a flagging gate, not a grammar proof: PASS means "safe to synthesize
and listen", never "pronunciation guaranteed". Human listening stays final.
"""
import json
import re
import sys
import unicodedata

MARKS = set("ًٌٍَُِّْٰ")  # tanween, vowels, shadda, sukun, superscript alef
TANWEEN = set("ًٌٍ")
SHADDA = "ّ"
VOWELS = set("ًٌٍَُِْٰ")
WORD_RE = re.compile(r"[؀-ۿ]+")
LONG = set("اوي")


def analyze(text):
    text = unicodedata.normalize("NFC", text)
    words = WORD_RE.findall(text)
    letters = marked = 0
    undiacritized, tanween_al, bare_shadda = [], [], []
    for w in words:
        base = [c for c in w if c not in MARKS]
        marks = [c for c in w if c in MARKS]
        if len(base) >= 2 and not marks:
            undiacritized.append(w)
        plain = "".join(base)
        if plain.startswith("ال") and TANWEEN & set(marks):
            tanween_al.append(w)
        for i, c in enumerate(w):
            # canonical order is vowel-then-shadda (أَنَّ); accept either side
            if c == SHADDA and not (
                (i > 0 and w[i - 1] in VOWELS)
                or (i + 1 < len(w) and w[i + 1] in VOWELS)
            ):
                bare_shadda.append(w)
                break
        # coverage: every base letter except a long-vowel letter that
        # directly follows a marked letter (normal vocalized orthography)
        prev_marked = False
        for c in w:
            if c in MARKS:
                prev_marked = True
                continue
            if c in LONG and prev_marked:
                prev_marked = False
                continue
            letters += 1
            # marked if the next char is a mark; checked via lookahead below
            prev_marked = False
        # second pass for marked count with lookahead
        for i, c in enumerate(w):
            if c in MARKS:
                continue
            nxt = w[i + 1] if i + 1 < len(w) else ""
            nxt2 = w[i + 2] if i + 2 < len(w) else ""
            if nxt in MARKS or (nxt == SHADDA and nxt2 in VOWELS):
                marked += 1
    coverage = round(marked / letters, 3) if letters else 0.0
    defects = []
    if undiacritized:
        defects.append(f"undiacritized_words:{len(undiacritized)}")
    if tanween_al:
        defects.append(f"tanween_on_al:{len(tanween_al)}")
    if bare_shadda:
        defects.append(f"shadda_without_vowel:{len(bare_shadda)}")
    if coverage < 0.85:
        defects.append(f"low_coverage:{coverage}")
    return {
        "words": len(words),
        "coverage": coverage,
        "undiacritized": undiacritized,
        "tanween_on_al": tanween_al,
        "shadda_without_vowel": bare_shadda,
        "defects": defects,
        "verdict": "PASS" if not defects else "REJECT",
    }


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "-"
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    print(json.dumps(analyze(text), ensure_ascii=False, indent=1))
