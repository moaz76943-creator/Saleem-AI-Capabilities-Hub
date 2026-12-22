#!/usr/bin/env python3
"""Read-only local renderer readiness checks. Does not install or start browsers."""
import argparse, importlib.metadata, json, os, shutil, subprocess
from pathlib import Path

def probe_version(name, args=("--version",), timeout=6):
    command=shutil.which(name)
    if not command:
        return {"status":"NOT_FOUND","version":None}
    try:
        x=subprocess.run([command,*args],capture_output=True,text=True,timeout=timeout)
    except (OSError,subprocess.TimeoutExpired) as e:
        return {"status":"BROKEN_OR_TIMEOUT","version":None,"reason":type(e).__name__}
    if x.returncode!=0:
        return {"status":"BROKEN","version":None,"exit_code":x.returncode,
                "reason":(x.stderr or x.stdout).strip().splitlines()[-1][:160] if (x.stderr or x.stdout).strip() else "nonzero exit"}
    return {"status":"VERSION_COMMAND_OK","version":(x.stdout or x.stderr).strip().splitlines()[0][:160] if (x.stdout or x.stderr).strip() else None}

def package_version(name):
    try:return importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:return None

def inspect(workspace="."):
    usage=shutil.disk_usage(workspace)
    binaries={name:probe_version(name,args) for name,args in [("ffmpeg",("-version",)),("ffprobe",("-version",)),("blender",("--version",)),("chromium",("--version",)),("node",("--version",))]}
    p=package_version("playwright")
    browser_bins=[]
    # Inspect only explicitly chosen browser directory if provided; no account files.
    root=os.environ.get("PLAYWRIGHT_BROWSERS_PATH")
    if root and root!="0":
        for pat in ("chromium*/chrome-linux64/chrome","chromium_headless_shell*/chrome-headless-shell-linux64/chrome-headless-shell"):
            browser_bins.extend(str(x.relative_to(Path(root))) for x in Path(root).glob(pat) if x.is_file() and os.access(x,os.X_OK))
    return {"disk_free_mib":round(usage.free/1048576),
            "disk_below_512_mib":usage.free<512*1048576,
            "binaries":binaries,"packages":{"playwright":p,"Pillow":package_version("Pillow"),"numpy":package_version("numpy")},
            "explicit_playwright_browser_count":len(browser_bins),
            "notes":["package installed is not proof browser binary works","version OK does not prove render or quality","no auto-install; missing browser requires authorized official installation or alternative"]}
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--workspace",default=".");a=p.parse_args()
    print(json.dumps(inspect(a.workspace),indent=2))
