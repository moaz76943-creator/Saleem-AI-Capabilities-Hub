#!/usr/bin/env python3
"""Metadata guard for scheduled Reels (ours, MIT, stdlib only).

schedule_gate.py checks the card (judge/hash/account/slot) but never the
post text. This checks title/description/hashtags before scheduling:
identity-language match (Arabic title on the English account = cross-
schedule defect), platform length limits, hashtag count, banned terms,
owner name / contact leak, duplicate title vs a titles file.
Exit 1 on any defect. JSON in (file arg or stdin), JSON out.
"""
import json, re, sys

LIMITS = {  # title, description chars (platform-published maxima)
    "youtube": (100, 5000), "tiktok": (2200, 2200), "instagram": (2200, 2200),
    "facebook": (255, 63206), "pinterest": (100, 800), "x": (280, 280),
}
BANNED = ["alcohol", "wine", "beer", "whisky", "vodka", "cigarette", "vape",
          "خمر", "كحول", "تدخين", "سيجارة", "فيب", "saleem", "سليم",
          "سر التصميم", "deep focus", "deepfocus"]
AR = re.compile(r"[\u0600-\u06FF]")
LAT = re.compile(r"[A-Za-z]")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE = re.compile(r"\+?\d[\d\s-]{7,}\d")
TAG = re.compile(r"#(\S+)")

def script_ratio(text):
    ar, lat = len(AR.findall(text)), len(LAT.findall(text))
    return ar, lat

def check(card, known_titles=()):
    defects, warnings = [], []
    lang = card.get("language"); plat = (card.get("platform") or "").lower()
    title = (card.get("title") or "").strip()
    desc = (card.get("description") or "").strip()
    if lang not in ("ar", "en"): defects.append(f"language {lang!r} not ar/en")
    if plat not in LIMITS: defects.append(f"platform {plat!r} unknown")
    if not title: defects.append("empty title")
    tlim, dlim = LIMITS.get(plat, (10**9, 10**9))
    if len(title) > tlim: defects.append(f"title {len(title)} > {plat} limit {tlim}")
    if len(desc) > dlim: defects.append(f"description {len(desc)} > {plat} limit {dlim}")
    ar, lat = script_ratio(title)
    if lang == "ar" and title and ar <= lat:
        defects.append(f"Arabic identity but title mostly Latin (ar={ar} lat={lat})")
    if lang == "en" and title and lat <= ar:
        defects.append(f"English identity but title mostly Arabic (ar={ar} lat={lat})")
    if title and "?" not in title and "؟" not in title:
        warnings.append("title has no question mark (hook=open question rule)")
    tags = TAG.findall(title + " " + desc)
    if not (3 <= len(tags) <= 5):
        defects.append(f"hashtags {len(tags)} outside 3-5 rule")
    if len(set(t.lower() for t in tags)) != len(tags):
        defects.append("duplicate hashtag")
    blob = (title + " " + desc).lower()
    for b in BANNED:
        if b in blob: defects.append(f"banned/identity term in metadata: {b}")
    if EMAIL.search(blob): defects.append("email address in public metadata")
    if PHONE.search(desc): defects.append("phone-like number in description")
    norm = re.sub(r"\s+", " ", title.lower())
    if norm and norm in {re.sub(r"\s+", " ", t.lower()) for t in known_titles}:
        defects.append("duplicate title already used")
    return {"ok": not defects, "defects": defects, "warnings": warnings,
            "metrics": {"title_chars": len(title), "desc_chars": len(desc),
                        "hashtags": len(tags), "ar_chars": ar, "lat_chars": lat}}

def main(argv):
    known = []
    args = [a for a in argv if not a.startswith("--")]
    if "--titles" in argv:
        known = open(argv[argv.index("--titles") + 1], encoding="utf-8").read().splitlines()
    raw = open(args[0], encoding="utf-8").read() if args else sys.stdin.read()
    result = check(json.loads(raw), known)
    print(json.dumps(result, ensure_ascii=False, indent=1))
    return 0 if result["ok"] else 1

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
