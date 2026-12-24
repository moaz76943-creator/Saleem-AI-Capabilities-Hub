#!/usr/bin/env python3
"""Splice click guard: hard-cut audio discontinuities in final Reel fail closed.
Stdlib + ffmpeg decode. A click = isolated sample jump (or slope bend) far
above the local sample-to-sample movement around it; legit transients
(pop SFX, plosives) spread over ms so local movement rises with them.
Usage: splice_guard.py file.mp4 [more...]  -> JSON, exit 1 on defect.
"""
import json, math, struct, subprocess, sys

SR = 48000
JUMP_MIN = 0.08      # absolute sample jump (~-22 dBFS step)
BEND_MIN = 0.02      # slope reversal; judged by ratio to local bend RMS
BEND_RATIO_MIN = 10.0      # second-difference (slope reversal at zero crossing)
RATIO_MIN = 6.0      # jump vs local RMS of diffs (+-20ms, excl +-1ms)
DC_MIN = 0.06        # mean shift across splice
LEVEL_WARN_DB = 10.0 # RMS step across 100ms windows = warning only

def decode(path):
    p = subprocess.run(["ffmpeg","-v","error","-i",path,"-vn","-ac","1",
                        "-ar",str(SR),"-f","f32le","-"],
                       capture_output=True)
    if p.returncode != 0 or len(p.stdout) < 4:
        return None
    n = len(p.stdout)//4
    return list(struct.unpack("<%df" % n, p.stdout[:n*4]))

def rms(v):
    return math.sqrt(sum(x*x for x in v)/len(v)) if v else 0.0

def analyze(x):
    defects, warnings = [], []
    if not x or len(x) < SR//10:
        return {"pass": False, "defects": ["no/short audio"], "warnings": []}
    d = [0.0] + [x[i]-x[i-1] for i in range(1, len(x))]
    s = [0.0, 0.0] + [x[i]-2*x[i-1]+x[i-2] for i in range(2, len(x))]
    win, excl = int(0.020*SR), int(0.001*SR)
    # prefix sums of d^2 for local RMS
    def prefix(v):
        ps=[0.0]
        for t in v: ps.append(ps[-1]+t*t)
        return ps
    ps, pss = prefix(d), prefix(s)
    def local_rms(i, ps):
        a, b = max(0, i-win), min(len(d), i+win)
        ea, eb = max(0, i-excl), min(len(d), i+excl)
        tot = (ps[b]-ps[a]) - (ps[eb]-ps[ea]); cnt = (b-a)-(eb-ea)
        return math.sqrt(max(tot,0.0)/cnt) if cnt else 0.0
    last = -SR
    for i in range(2, len(x)-2):
        jump, bend = abs(d[i]), abs(s[i])
        if jump < JUMP_MIN and bend < BEND_MIN:
            continue
        # only local peak of jump/bend within +-1ms
        if jump >= JUMP_MIN and any(abs(d[j]) > jump for j in range(max(0,i-excl), min(len(d),i+excl)) if j != i):
            continue
        ratio = jump / (local_rms(i, ps) + 1e-6)
        bend_ratio = bend / (local_rms(i, pss) + 1e-6)
        is_jump = jump >= JUMP_MIN and ratio >= RATIO_MIN
        is_bend = bend >= BEND_MIN and bend_ratio >= BEND_RATIO_MIN
        if not (is_jump or is_bend) or i - last < SR//10:
            continue
        pass
        # DC / level context
        before, after = x[max(0,i-win):i], x[i:i+win]
        dc = abs(sum(after)/len(after) - sum(before)/len(before)) if before and after else 0.0
        kind = "jump" if is_jump else "bend"
        defects.append({"t": round(i/SR,3), "kind": kind,
                        "jump": round(jump,3), "bend": round(bend,3),
                        "ratio": round(ratio,1), "bend_ratio": round(bend_ratio,1), "dc_shift": round(dc,3)})
        last = i
    # level-step warnings at 100ms grid (not a defect: may be emphasis)
    w = SR//10
    prev = None
    for k in range(0, len(x)-w, w):
        r = rms(x[k:k+w])
        if prev and prev > 0.01 and r > 0.01:
            db = abs(20*math.log10(r/prev))
            if db >= LEVEL_WARN_DB:
                warnings.append({"t": round(k/SR,2), "level_step_db": round(db,1)})
        prev = r
    return {"pass": not defects, "defects": defects, "warnings": warnings,
            "duration_s": round(len(x)/SR,2)}

def main():
    out = {}
    ok = True
    for path in sys.argv[1:]:
        x = decode(path)
        r = analyze(x) if x is not None else {"pass": False, "defects": ["decode failed"], "warnings": []}
        out[path] = r; ok = ok and r["pass"]
    print(json.dumps(out, ensure_ascii=False, indent=1))
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
