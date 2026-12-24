#!/usr/bin/env python3
"""A/B winner guard for Reels (stdlib only, MIT, ours).

retention_exit.py picks a winner by mean retention with no sample size:
at ~1 view that crowns noise. This guard decides from counts instead.

Usage: ab_decision.py --a-views 1200 --a-done 300 --b-views 1150 --b-done 360
  done = completions (or hook holds at 2s, any binary outcome).
Verdict: WINNER only if two-proportion z-test p<0.05 AND relative lift
>=5%; otherwise INCONCLUSIVE with the per-variant views needed to detect
the observed gap (80% power). Never repeat a "winner" on tiny samples.
"""
import argparse, json, math

def wilson(k, n, z=1.96):
    if n == 0: return (0.0, 1.0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))

def decide(av, ad, bv, bd):
    for v, d in ((av, ad), (bv, bd)):
        if v <= 0 or d < 0 or d > v: raise SystemExit("need 0<=done<=views, views>0")
    pa, pb = ad / av, bd / bv
    pool = (ad + bd) / (av + bv)
    se = math.sqrt(pool * (1 - pool) * (1 / av + 1 / bv)) or 1e-12
    z = (pb - pa) / se
    p = math.erfc(abs(z) / math.sqrt(2))
    lift = (pb - pa) / pa if pa else float("inf")
    # per-variant n for 80% power at alpha .05 to detect observed gap
    gap = abs(pb - pa)
    need = None
    if gap > 0:
        need = math.ceil((1.96 + 0.84) ** 2 *
              (pa * (1 - pa) + pb * (1 - pb)) / gap ** 2)
    winner = None
    if p < 0.05 and abs(lift) >= 0.05:
        winner = "B" if pb > pa else "A"
    return {"a": {"views": av, "rate": round(pa, 4),
                  "ci95": [round(x, 4) for x in wilson(ad, av)]},
            "b": {"views": bv, "rate": round(pb, 4),
                  "ci95": [round(x, 4) for x in wilson(bd, bv)]},
            "relative_lift_b_vs_a": round(lift, 4) if pa else None,
            "z": round(z, 3), "p_value": round(p, 5),
            "verdict": f"WINNER {winner}" if winner else "INCONCLUSIVE",
            "views_per_variant_needed_for_observed_gap": need,
            "rule": "repeat only a WINNER; INCONCLUSIVE = keep testing, "
                    "do not crown noise"}

def main():
    ap = argparse.ArgumentParser()
    for s in ("a", "b"):
        ap.add_argument(f"--{s}-views", type=int, required=True)
        ap.add_argument(f"--{s}-done", type=int, required=True)
    a = ap.parse_args()
    print(json.dumps(decide(a.a_views, a.a_done, a.b_views, a.b_done),
                     ensure_ascii=False, indent=1))

if __name__ == "__main__":
    main()
