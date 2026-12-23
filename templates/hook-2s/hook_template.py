#!/usr/bin/env python3
"""Ready hook template (ours, MIT): question understood in <2s, meaning
change at 2s and 4s (reveal/transform, not background motion).
Visual only: add licensed male voice + clean SFX later; no music.
Usage: python3 hook_template.py --question "لماذا يطفو الزيت؟" --reveal "لأنه أخف" --out hook.mp4 [--proxy] [--static]
--static renders the control variant (no meaning change) for A/B simulation.
Gate: question <=9 words; verify Arabic shaping/pronunciation by eye/ear."""
import argparse, subprocess, sys, time
FONT="/usr/share/fonts/truetype/noto/NotoKufiArabic-Black.ttf"
def esc(t): return t.replace("\\","\\\\").replace(":","\\:").replace("'","\\'")
def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--question",required=True)
    ap.add_argument("--reveal",default=""); ap.add_argument("--out",default="hook.mp4")
    ap.add_argument("--proxy",action="store_true",help="540x960 instead of 1080x1920")
    ap.add_argument("--static",action="store_true",help="control: no meaning change")
    a=ap.parse_args()
    if len(a.question.split())>9: sys.exit("hook question must be <=9 words")
    w,h=(540,960) if a.proxy else (1080,1920)
    cw,ch=(w,h) if a.static else (int(w*1.1)//2*2,int(h*1.1)//2*2); s=cw/540
    q=f"drawtext=fontfile={FONT}:text='{esc(a.question)}':fontsize={int(54*s)}:fontcolor=white:x=(w-text_w)/2:y={int(120*s)}"
    if a.static:
        vf=f"drawbox=x=0:y={int(480*s)}:w={w}:h={int(470*s)}:color=0x1D6FB8:t=fill,drawbox=x={int(60*s)}:y={int(300*s)}:w={int(420*s)}:h={int(180*s)}:color=0xF2B705@0.95:t=fill,{q},format=yuv420p"
    else:
        # Continuous real motion (bobbing layer, rising water) + meaning
        # changes at 2s (layer expands/changes) and 4s (reveal panel).
        water=f"drawbox=x=0:y='{int(450*s)}+{int(20*s)}*sin(t*0.8)':w={cw}:h={int(470*s)}:color=0x1D6FB8:t=fill"
        layer=(f"drawbox=x='{int(60*s)}+{int(15*s)}*sin(t*2)':y='{int(430*s)}+{int(8*s)}*sin(t*3)':w={int(420*s)}:h={int(50*s)}:color=0xF2B705@0.95:t=fill:enable='lt(t,2)',"
               f"drawbox=x='{int(60*s)}+{int(15*s)}*sin(t*2)':y='{int(300*s)}+{int(8*s)}*sin(t*3)':w={int(420*s)}:h={int(180*s)}:color=0xFF7A1A@0.95:t=fill:enable='gte(t,2)'")
        panel=f",drawbox=x={int(40*s)}:y={int(540*s)}:w={int(460*s)}:h={int(300*s)}:color=white@0.97:t=fill:enable='gte(t,4)'"
        rev=f",drawtext=fontfile={FONT}:text='{esc(a.reveal)}':fontsize={int(48*s)}:fontcolor=0x0B2A4A:x=(w-text_w)/2:y={int(650*s)}:enable='gte(t,4)'" if a.reveal else ""
        crop=f"crop={w}:{h}:x='{(cw-w)//2}+{int(18*s)}*sin(t*2)':y='{(ch-h)//2}+{int(18*s)}*cos(t*1.7)'"
        vf=f"{water},{layer},{q}{panel}{rev},{crop},format=yuv420p"
    cmd=["ffmpeg","-v","error","-y","-f","lavfi","-i",f"color=c=0x0B2A4A:s={cw}x{ch}:r=30:d=6",
         "-f","lavfi","-i","anullsrc=r=44100:cl=mono","-vf",vf,"-t","6",
         "-c:v","libx264","-preset","veryfast","-c:a","aac",a.out]
    t0=time.time(); r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode: sys.exit(r.stderr[-500:])
    print(f"rendered {a.out} {w}x{h} 6s in {round(time.time()-t0,2)}s static={a.static}")
if __name__=="__main__": main()
