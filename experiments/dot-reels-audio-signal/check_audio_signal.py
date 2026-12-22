#!/usr/bin/env python3
"""Read-only audio signal diagnostics; signal is NOT evidence of narration or approval.
Dependencies: Python standard library, FFmpeg and ffprobe. No network or writes."""
import argparse
import json
import re
import subprocess

def _run(args):
    return subprocess.run(args, capture_output=True, text=True, check=True)

def inspect(path):
    stream = _run(["ffprobe", "-v", "error", "-select_streams", "a:0",
                   "-show_entries", "stream=index", "-of", "json", str(path)])
    base = {"speech_verified": False, "pronunciation": "UNKNOWN",
            "music": "UNKNOWN", "commercial_rights": "UNKNOWN"}
    if not json.loads(stream.stdout).get("streams"):
        return {**base, "status": "MISSING_AUDIO", "mean_dbfs": None, "peak_dbfs": None,
                "silence_segments": []}
    result = _run(["ffmpeg", "-hide_banner", "-nostats", "-xerror", "-i", str(path),
                   "-map", "0:a:0", "-vn", "-af",
                   "volumedetect,silencedetect=noise=-45dB:duration=0.22", "-f", "null", "-"])
    def number(key):
        hits = re.findall(rf"{key}:\s*(-?\d+(?:\.\d+)?|-inf)\s*dB", result.stderr)
        return float(hits[-1]) if hits and hits[-1] != "-inf" else None
    mean, peak = number("mean_volume"), number("max_volume")
    starts = re.findall(r"silence_start:\s*(\d+(?:\.\d+)?)", result.stderr)
    ends = re.findall(r"silence_end:\s*(\d+(?:\.\d+)?)\s*\|\s*silence_duration:\s*(\d+(?:\.\d+)?)", result.stderr)
    segments = [{"start_s": float(a), "end_s": float(b), "duration_s": float(c)}
                for a, (b, c) in zip(starts, ends)]
    if mean is None or peak is None:
        status = "UNKNOWN_SIGNAL"
    elif peak <= -50:
        status = "SILENT_AUDIO"
    elif mean <= -50:
        status = "WEAK_SIGNAL_REVIEW"
    else:
        status = "SIGNAL_PRESENT_REVIEW"
    return {**base, "status": status, "mean_dbfs": mean, "peak_dbfs": peak,
            "silence_segments": segments}

if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("media")
    print(json.dumps(inspect(p.parse_args().media), ensure_ascii=False, indent=2))
