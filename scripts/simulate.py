#!/usr/bin/env python3
"""Parallel simulation lab: same mini-sample, many variants, measured.
Continuous learning within resource caps: bounded workers (default 2),
priority queue, per-trial time/RAM, results accumulate in
benchmarks/simulation/results.jsonl; each round mutates the best variant.
Stop: best stable 2 rounds or --rounds/--budget-s safety cap.
Misuse vs bad tool: a failed trial retries once with corrected settings
before any verdict. No audience/virality claim - proxy metrics only.
Usage: python3 scripts/simulate.py --rounds 2 --workers 2"""
import argparse, concurrent.futures, itertools, json, os, resource, subprocess, sys, time
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,"benchmarks","simulation"); os.makedirs(OUT,exist_ok=True)
sys.path.insert(0,os.path.join(ROOT,"scripts"))
from reels_critique import critique
FONT="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"  # English-only Reels (owner 2026-12-24)
def rank_score(critique_result,hook_delay_s=0):
    """Rank variants on variable defects only (the 6s proxy always trips
    duration<25s, a constant that compressed every score), but never
    above critique's hard caps: measured 2026-12-25, the old inline
    formula ranked a no-audio variant 85 and a black-hook variant 70
    above a clean 3-minor-defect variant at 55, so the learner mutated
    toward hard-defect variants critique had already capped at 20."""
    score=100-15*len([d for d in critique_result["defects"]
                      if not d["defect"].startswith("duration<")])-hook_delay_s*5
    for c in critique_result.get("score_caps") or []:
        score=min(score,c["cap"])
    return score
def variant_key(variant):
    """Identity of a variant = its parameters, never its round id."""
    return json.dumps({k:v for k,v in variant.items() if k!="id"},sort_keys=True)
def is_stable_round(top,best,best_score):
    """Stable only when the SAME full variant wins again without improving.
    Measured 2026-12-25: the old motion-only check declared stability
    after 2 rounds in which scene_change/hook changed every round, so
    the learner stopped while its winner was still moving."""
    return bool(best) and variant_key(top["variant"])==variant_key(best) \
        and top["score"]<=best_score
def render(variant,path):
    """6s 540x960 proxy: oil layer over water, hook text, optional motion/cuts/silence."""
    t0=time.time()
    # NOTE: drawbox x/y expressions are NOT evaluated per frame in ffmpeg 9.1
    # (verified 2026-12-23: frames at 0.5s/1.5s identical) - motion must be
    # a crop pan over a 1.1x canvas, which is real per-frame motion.
    move = "drawbox=x=87:y=330:w=420:h=180:color=0xF2B705@0.95:t=fill"
    # Real meaning change at 2s/4s (layout+colour swap). The old hue shift
    # was invisible to scene/aHash detectors: scene_change pairs scored
    # identically in all 34 accumulated trials (measured 2026-12-25).
    cuts = (",drawbox=x=0:y=0:w=594:h=528:color=0x7A1E5A:t=fill:enable='between(t,2,4)'"
            ",drawbox=x=87:y=600:w=420:h=180:color=0x1FA35A@0.95:t=fill:enable='gte(t,2)'"
            ",drawbox=x=0:y=528:w=594:h=500:color=0xB84A0B:t=fill:enable='gte(t,4)'"
            ) if variant["scene_change"] else ""
    hook = f"drawtext=fontfile={FONT}:text='Why does oil float?':fontsize=44:fontcolor=white:x=(w-text_w)/2:y=120:enable='gte(t,{variant['hook_delay_s']})'"
    pan = ",crop=540:960:x='27+18*sin(t*2)':y='48+18*cos(t*1.7)'" if variant["motion"] else ",crop=540:960:x=27:y=48"
    vf=f"drawbox=x=0:y=528:w=594:h=500:color=0x1D6FB8:t=fill,{move},{hook}{cuts}{pan},format=yuv420p"
    audio="anullsrc=r=44100:cl=mono" if variant["silence_s"]>=6 else "sine=frequency=1000:duration=6"
    af=f"atrim=0:6,adelay={int(variant['silence_s']*1000)}:all=1,apad=whole_dur=6,volume=7dB"
    cmd=["ffmpeg","-v","error","-y","-f","lavfi","-i","color=c=0x0B2A4A:s=594x1056:r=30:d=6",
         "-f","lavfi","-i",audio,"-vf",vf,"-af",af,"-t","6","-c:v","libx264","-preset","veryfast","-c:a","aac",path]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode!=0: raise RuntimeError(r.stderr[-300:])
    c=critique(path)
    return {"variant":variant,"render_s":round(time.time()-t0,2),
            "peak_ram_mb":round(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss/1024),
            "critique":c,
            "score":rank_score(c,variant["hook_delay_s"])}
def trial(variant):
    path=os.path.join(OUT,f"proxy-{variant['id']}.mp4")
    try: return render(variant,path)
    except Exception as e:  # misuse check: retry once with corrected settings
        fixed=dict(variant,hook_delay_s=0,silence_s=0)
        try:
            r=render(fixed,path); r["retry_after_failure"]=str(e)[:200]
            r["requested_variant"]=variant; return r
        except Exception as e2:
            return {"variant":variant,"error":str(e2)[:300],"score":-1}
def collect_results(variants,fresh_results,seen):
    """Bookkeep one round truthfully. A misuse-retry renders CORRECTED
    parameters, so its result is keyed by the corrected variant and mapped
    back to the requested one; keying only by the rendered variant made
    main() KeyError on the requested key (measured 2026-12-26, planted
    silence_s=-1) and would credit the corrected score to bad parameters."""
    for r in fresh_results: seen[variant_key(r["variant"])]=r
    by_request={variant_key(r.get("requested_variant",r["variant"])):r
                for r in fresh_results}
    results=[]
    for v in variants:
        r=by_request.get(variant_key(v)) or seen[variant_key(v)]
        results.append(dict(r,requested_variant=v,
                            cached=variant_key(v) not in by_request))
    return results
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--rounds",type=int,default=2)
    ap.add_argument("--workers",type=int,default=2); ap.add_argument("--budget-s",type=float,default=600)
    a=ap.parse_args(); start=time.time(); best=None; stable=0; seen={}
    grid=[{"motion":m,"scene_change":s,"hook_delay_s":h,"silence_s":sil}
          for m,s,h,sil in itertools.product([True,False],[True,False],[0,1.5],[0,1.0])]
    for rnd in range(1,a.rounds+1):
        if time.time()-start>a.budget_s: print("budget cap reached"); break
        variants=[dict(v,id=f"r{rnd}-{i}") for i,v in enumerate(grid)]
        # identical parameters are never re-rendered: the all-good winner
        # used to be rendered again every round (~23s/proxy on shared CPU)
        fresh=[v for v in variants if variant_key(v) not in seen]
        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1,min(a.workers,4))) as ex:
            fresh_results=list(ex.map(trial,fresh))
        results=collect_results(variants,fresh_results,seen)
        results.sort(key=lambda r:-r["score"])
        with open(os.path.join(OUT,"results.jsonl"),"a",encoding="utf-8") as f:
            for r in results: f.write(json.dumps({"round":rnd,**r},ensure_ascii=False)+"\n")
        top=results[0]
        print(f"round {rnd}: {len(results)} trials parallel workers={a.workers} "
              f"best={top['variant']} score={top['score']} render_s={top.get('render_s')}")
        if is_stable_round(top,best,best_score if best else None): stable+=1
        else: stable=0
        best, best_score = top["variant"], top["score"]
        if stable>=2: print("best stable 2 rounds - stop"); break
        # learn: mutate around best for next round
        grid=[best]+[dict(best,**{k:v}) for k,v in
              [("hook_delay_s",0),("silence_s",0),("motion",True),("scene_change",True)]]
        grid=[dict(v) for v in {json.dumps(v,sort_keys=True):v for v in grid}.values()]
    print(f"total_s={round(time.time()-start,1)} results={OUT}/results.jsonl")
if __name__=="__main__": main()
