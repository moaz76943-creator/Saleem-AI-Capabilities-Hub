#!/usr/bin/env python3
"""Fail-closed phoneme gate for the Kokoro English voice pipeline.

Why: kokoro-onnx phonemizes text with espeak-ng (GPL, external tool only),
not misaki (Kokoro's own Apache-2.0 G2P). Measured 2026-12-25, espeak
silently picks the wrong heteronym reading (lead-metal -> li:d, close-verb
-> kloʊs, bass-fish -> beɪs, read-past -> ri:d, minute-adj -> mɪnɪt,
content-adj stress) and mangles $5 ("dollar five") and kg (letter names).
ASR/WER cannot catch heteronyms (same spelling), so the phoneme string
itself must be gated before synthesis.

Rule: any heteronym-risk word in the script is a defect unless the job
declares the intended phonemes for it; the declared phonemes must then
actually appear in the phonemized output, otherwise the corrected phoneme
string (known wrong variant replaced) is returned for is_phonemes synthesis.
Currency symbols and unit abbreviations are defects (write them out).
Digits and % are allowed: espeak expansion measured correct
(100, 3.5, 50%, 2026, 32 degrees).
"""
import re, sys, json

# word -> known espeak variants (wrong/right both listed; declaration decides)
HETERONYMS = {
    "read": ["ɹˈiːd", "ɹˈɛd"], "lead": ["lˈiːd", "lˈɛd"],
    "close": ["klˈoʊs", "klˈoʊz"], "bass": ["bˈeɪs", "bˈæs"],
    "minute": ["mˈɪnɪt", "maɪnjˈuːt"], "content": ["kˈɑːntɛnt", "kəntˈɛnt"],
    "live": ["lˈɪv", "lˈaɪv"], "tear": ["tˈɪɹ", "tˈɛɹ"],
    "wind": ["wˈɪnd", "wˈaɪnd"], "present": ["pɹˈɛzənt", "pɹɪzˈɛnt"],
    "polish": ["pˈɑːlɪʃ", "pˈoʊlɪʃ"], "desert": ["dˈɛzɚt", "dɪzˈɜːt"],
    "wound": ["wˈuːnd", "wˈaʊnd"], "row": ["ɹˈoʊ", "ɹˈaʊ"],
    "bow": ["bˈoʊ", "bˈaʊ"], "dove": ["dˈʌv", "dˈoʊv"],
    "refuse": ["ɹˈɛfjuːs", "ɹɪfjˈuːz"], "object": ["ˈɑːbdʒɛkt", "əbdʒˈɛkt"],
    "record": ["ɹˈɛkɚd", "ɹɪkˈɔːɹd"], "produce": ["pɹˈoʊduːs", "pɹədˈuːs"],
    "sewer": ["sˈuːɚ", "sˈoʊɚ"],
    # "does" excluded: auxiliary dʌz is the only realistic Reel reading;
    # flagging it false-fired on the real honey hook (measured 2026-12-25).
}
UNIT_ABBR = {"kg", "g", "mg", "km", "cm", "mm", "ml", "hz", "khz", "mph", "dr", "mr", "mrs", "etc", "vs"}

def check(text, phonemes, overrides=None):
    """overrides: {word: intended_phonemes}. Returns (defects, corrected_phonemes)."""
    overrides = {k.lower(): v for k, v in (overrides or {}).items()}
    defects, corrected = [], phonemes
    words = re.findall(r"[A-Za-z]+", text.lower())
    if "$" in text or "€" in text or "£" in text:
        defects.append("currency symbol: espeak reads '$5' as 'dollar five' - write 'five dollars'")
    for w in sorted(set(words)):
        if w in UNIT_ABBR:
            defects.append(f"unit/abbreviation '{w}': espeak spells or pauses on it - write it out")
        if w in HETERONYMS:
            want = overrides.get(w)
            if not want:
                defects.append(f"heteronym '{w}' undeclared: declare intended phonemes {HETERONYMS[w]} or rewrite")
            elif want not in phonemes:
                wrong = [v for v in HETERONYMS[w] if v != want and v in corrected]
                if wrong:
                    corrected = corrected.replace(wrong[0], want, 1)
                    defects.append(f"heteronym '{w}': phonemizer gave {wrong[0]}, intended {want} - use corrected phonemes")
                else:
                    defects.append(f"heteronym '{w}': intended {want} not in phonemes and no known variant to replace")
    return defects, corrected

if __name__ == "__main__":
    # stdin JSON: {"text":..., "phonemes":..., "overrides":{...}}
    job = json.load(sys.stdin)
    defects, corrected = check(job["text"], job["phonemes"], job.get("overrides"))
    print(json.dumps({"defects": defects, "corrected_phonemes": corrected}, ensure_ascii=False))
    sys.exit(1 if defects else 0)
