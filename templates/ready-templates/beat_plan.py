#!/usr/bin/env python3
"""Beat-plan template + validator for a 25-40s science Reel (stdlib, MIT).

Capability 4 (scene meaning changes every ~2.5s, not background motion)
+ capability 2 (hook question <=9 words in first 2s).
Checks a plan BEFORE production spend: timing coverage, beat length,
meaning-change per beat, caption chunks of 2-3 words, >=6 image beats
and >=2 animated-drawing beats, closing loop/comment question.
It judges plan structure only; beauty/comprehension stay human judgment.
"""
import argparse, json, sys

BACKGROUND_ONLY = {"zoom", "pan", "background", "خلفية", "زوم", "تحريك خلفية", "حركة خلفية"}

def validate(plan):
    errs, warns = [], []
    total = plan.get("total_s", 0)
    if not (25 <= total <= 40):
        errs.append(f"total_s {total} outside 25-40")
    hook = (plan.get("hook_question") or "").strip()
    if not hook:
        errs.append("missing hook_question")
    else:
        if len(hook.split()) > 9:
            errs.append(f"hook {len(hook.split())} words > 9")
        if not hook.rstrip().endswith(("؟", "?")):
            errs.append("hook is not a question")
    beats = plan.get("beats") or []
    if not beats:
        errs.append("no beats")
        return errs, warns
    if beats[0].get("start", -1) != 0:
        errs.append("first beat must start at 0")
    kinds = {}
    for i, b in enumerate(beats):
        dur = b.get("end", 0) - b.get("start", 0)
        if dur <= 0:
            errs.append(f"beat {i}: non-positive duration")
        elif dur > 4.0:
            errs.append(f"beat {i}: {dur:.1f}s without meaning change (>4s)")
        elif dur < 1.2:
            warns.append(f"beat {i}: {dur:.1f}s very short, comprehension risk")
        mc = (b.get("meaning_change") or "").strip()
        if not mc:
            errs.append(f"beat {i}: missing meaning_change")
        elif mc.lower() in BACKGROUND_ONLY:
            errs.append(f"beat {i}: background motion only ({mc}), no meaning change")
        cw = b.get("caption_words")
        if cw is not None and not (2 <= cw <= 3):
            errs.append(f"beat {i}: caption chunk {cw} words, need 2-3")
        kinds[b.get("kind", "?")] = kinds.get(b.get("kind", "?"), 0) + 1
        if i and abs(b.get("start", 0) - beats[i-1].get("end", 0)) > 0.01:
            errs.append(f"beat {i}: gap/overlap with previous beat")
    if abs(beats[-1].get("end", 0) - total) > 0.01:
        errs.append("last beat end != total_s")
    if kinds.get("image", 0) < 6:
        errs.append(f"image beats {kinds.get('image',0)} < 6")
    if kinds.get("drawing", 0) < 2:
        errs.append(f"animated-drawing beats {kinds.get('drawing',0)} < 2")
    loop = (plan.get("loop_question") or "").strip()
    if not loop:
        errs.append("missing loop/comment question")
    elif loop == hook:
        warns.append("loop question identical to hook; vary it to earn comments")
    return errs, warns

def skeleton(total=32):
    beats, t, i = [], 0.0, 0
    kinds = ["image", "drawing", "image", "image", "drawing", "image", "image", "image", "image", "image", "image", "image", "image"]
    while t < total:
        end = min(total, t + 2.5)
        beats.append({"start": round(t, 2), "end": round(end, 2),
                      "meaning_change": "TODO: what new meaning appears here",
                      "visual": "TODO", "caption_words": 3,
                      "kind": kinds[i % len(kinds)]})
        t, i = end, i + 1
    return {"hook_question": "TODO سؤال؟", "total_s": total, "beats": beats,
            "loop_question": "TODO سؤال للتعليقات؟"}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("plan", nargs="?")
    ap.add_argument("--init", type=float, metavar="TOTAL_S")
    a = ap.parse_args()
    if a.init:
        print(json.dumps(skeleton(a.init), ensure_ascii=False, indent=1)); sys.exit(0)
    plan = json.load(open(a.plan, encoding="utf-8"))
    errs, warns = validate(plan)
    for w in warns: print("WARN", w)
    for e in errs: print("FAIL", e)
    print("PASS" if not errs else f"{len(errs)} defects")
    sys.exit(0 if not errs else 1)
