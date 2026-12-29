#!/usr/bin/env python3
"""Experimental global-camera-motion residual; not a claim of subject understanding.
Pillow+NumPy+FFmpeg, local, read-only. Candidate flags require visual review."""
import argparse, json, subprocess
from pathlib import Path
import numpy as np
from PIL import Image

def compare(a,b, scales=(.94,.97,1,1.03,1.06), shifts=(-3,-1,0,1,3)):
    """Fit a limited translation/zoom on previous frame to current frame.
    Return raw and corrected mean absolute difference in central region."""
    a=np.asarray(a,dtype=np.uint8);b=np.asarray(b,dtype=np.uint8)
    h,w=a.shape;pad=8
    if min(h,w)<=2*pad:raise ValueError("frames too small")
    crop=(slice(pad,-pad),slice(pad,-pad));target=b[crop].astype(np.float32)
    raw=float(np.abs(a[crop].astype(np.float32)-target).mean())
    src=Image.fromarray(a)
    best=raw
    for scale in scales:
        for dx in shifts:
            for dy in shifts:
                warped=src.transform((w,h),Image.Transform.AFFINE,(scale,0,(1-scale)*w/2+dx,0,scale,(1-scale)*h/2+dy),resample=Image.Resampling.BILINEAR)
                residual=float(np.abs(np.asarray(warped)[crop].astype(np.float32)-target).mean())
                if residual<best:best=residual
    ratio=best/raw if raw>0 else 0
    return {"raw_mad":round(raw,3),"global_corrected_mad":round(best,3),
            "residual_fraction":round(ratio,3),
            "camera_or_global_motion_candidate": bool(raw>1 and ratio<.42),
            "low_change_candidate":bool(best<1.0)}

def analyze(path,fps=2,w=72,h=128):
    raw=subprocess.check_output(["ffmpeg","-v","error","-i",str(path),"-vf",f"fps={fps},scale={w}:{h},format=gray","-f","rawvideo","-"])
    frames=np.frombuffer(raw,np.uint8).reshape(-1,h,w)
    rows=[{"from_s":round(i/fps,2),**compare(a,b)} for i,(a,b) in enumerate(zip(frames,frames[1:]))]
    return {"file":Path(path).name,"fps_sample":fps,"pair_count":len(rows),
            "camera_candidates":sum(x["camera_or_global_motion_candidate"] for x in rows),
            "low_change_candidates":sum(x["low_change_candidate"] for x in rows),
            "pairs":rows,"status":"REVIEW_ONLY","limitations":["limited translation/scale search; not rotation or parallax","large subject motion may fit global motion","lighting changes or motion blur may raise residual","full creative review mandatory"]}
if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("media");a=ap.parse_args();print(json.dumps(analyze(a.media),indent=2))
