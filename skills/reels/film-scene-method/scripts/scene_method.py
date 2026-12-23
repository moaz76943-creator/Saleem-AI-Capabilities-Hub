#!/usr/bin/env python3
"""Film scene method (original, adapted method only): validate a scene plan
before spending generation/render time, and diagnose a take with the
least-change repair. No external service, no copied prompt text.
Plan JSON: {"hook": str, "refs": ["@hero", ...], "shots": [
  {"start_s":0,"end_s":2,"change":"...","camera":"...","refs":["@hero"]}]}
Rules: hook <=9 words, shots contiguous from 0, each shot states what
changes + camera + start/end state via change text, refs declared,
semantic change at least every 2.5s, no music/women terms in our examples.
Usage: scene_method.py plan.json | scene_method.py --take-check video.mp4
"""
import json, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "scripts"))
BANNED = ("music", "موسيقى", "woman", "women", "امرأة", "نساء", "girl", "بنت")
def check_plan(plan):
    errs, warns = [], []
    hook = str(plan.get("hook", "")).strip()
    if not hook: errs.append("missing hook")
    elif len(hook.split()) > 9: errs.append(f"hook {len(hook.split())} words > 9")
    refs = set(plan.get("refs") or [])
    if not refs: warns.append("no @refs declared: identity may drift between shots")
    shots = plan.get("shots") or []
    if not shots: errs.append("no shots")
    t = 0.0
    for i, s in enumerate(shots):
        if abs(float(s.get("start_s", -1)) - t) > 0.01:
            errs.append(f"shot {i}: start {s.get('start_s')} != previous end {t}")
        dur = float(s.get("end_s", 0)) - float(s.get("start_s", 0))
        if dur <= 0: errs.append(f"shot {i}: non-positive duration")
        if dur > 2.5: warns.append(f"shot {i}: {dur}s without semantic change (>2.5s)")
        if not str(s.get("change", "")).strip(): errs.append(f"shot {i}: missing change (start->end state)")
        if not str(s.get("camera", "")).strip(): errs.append(f"shot {i}: missing camera")
        for r in s.get("refs") or []:
            if r not in refs: errs.append(f"shot {i}: undeclared ref {r}")
        t = float(s.get("end_s", t))
    blob = json.dumps(plan, ensure_ascii=False).lower()
    for b in BANNED:
        if b in blob: errs.append(f"banned term for our reels: {b}")
    return {"ok": not errs, "errors": errs, "warnings": warns,
            "duration_s": t, "shots": len(shots), "refs": sorted(refs)}
def take_check(path):
    from reels_critique import critique
    c = critique(path)
    # least-change: repair only the first defect, keep everything else
    first = c["defects"][0] if c["defects"] else None
    return {"score_proxy": c["score_proxy"], "defects": c["defects"],
            "least_change_repair": first,
            "decision": "keep" if not first else "apply least-change repair, re-measure, do not rewrite whole prompt/plan"}
if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--take-check":
        print(json.dumps(take_check(sys.argv[2]), ensure_ascii=False, indent=1))
    elif len(sys.argv) == 2:
        r = check_plan(json.load(open(sys.argv[1], encoding="utf-8")))
        print(json.dumps(r, ensure_ascii=False, indent=1)); sys.exit(0 if r["ok"] else 1)
    else:
        print(__doc__); sys.exit(2)
