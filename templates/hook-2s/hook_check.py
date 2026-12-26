#!/usr/bin/env python3
"""First-frame hook checker (ours, MIT, stdlib+ffmpeg only).

Capability 2 of a million-view Reel: the first frame must be understood
instantly and the question must be open and short. This measures only
what pixels/text prove -- blank/black opening, low contrast in the
top text band, busy bottom UI zone (platform captions/buttons cover
it), static 0-2s, and a question over 9 words or not a question.
It cannot judge whether the image is beautiful or truly understood;
that stays a human/peer gate.

Usage: python3 hook_check.py reel.mp4 --question "لماذا يطفو الزيت؟"
Exit 1 when any defect is found.

Extension 2026-12-24 (hook/retention research cycle): the hook is
three channels -- visual, on-screen text, AND audio (most Reels views
are sound-on; a silent lead-in wastes the swipe-decision window).
Added gates: audio onset delay, dead tail (static + silent ending
signals "over" early and kills completion/loop), and loop-seam
distance first<->last frame (metric always; defect only with
--expect-loop, since a payoff ending is also legitimate).
"""
import argparse, json, math, re, subprocess, sys

QWORDS = ("لماذا", "كيف", "ماذا", "ما ", "هل", "أين", "متى", "من ",
          "why", "how", "what", "when", "where", "who", "can", "does")

# English hook-text gate (2026-12-25, English-only production): the old
# gate accepted ANY <=9-word question ("Why does it do that?" passed)
# and rejected concrete declarative hooks ("One tiny domino can topple
# a giant."). Research priors: the strange/specific thing must land in
# the first ~6-7 words / first 2s; vague questions do not open a
# curiosity gap. Defect-only checks, no surface score:
_EN_STOP = set("a an the is are was were be been do does did can could "
               "will would should why how what when where who whom which "
               "it its this that these those you your i we they he she "
               "in on of to for with and or but if then than so as at by "
               "from into over under again just really very".split())
_EN_GENERIC = set("thing things stuff something anything everything "
                  "know watch look wait see amazing incredible unbelievable "
                  "secret secrets trick tricks fact facts video today".split())
_EN_THROAT = ("did you know", "watch this", "wait for it", "in this video",
              "today we", "let me show", "check this out", "look at this")

def _syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee", "ye")) and n > 1:
        n -= 1
    return max(1, n)

def hook_text_defects(question):
    """(defects, metrics) for the hook line; Arabic keeps the old gate."""
    defects, words = [], question.split()
    if len(words) > 9:
        defects.append(f"hook {len(words)} words > 9: shorten to one open hook")
    if re.search(r"[؀-ۿ]", question):  # Arabic: question form required
        low = question.strip().lower()
        if not (low.endswith(("?", "؟")) or low.startswith(QWORDS)):
            defects.append("hook is not an open question (no ؟ and no question word)")
        return defects, {"hook_syllables": None, "hook_content_words": None}
    low = question.strip().lower()
    toks = re.findall(r"[a-z']+", low)
    content = [t for t in toks if t not in _EN_STOP and t not in _EN_GENERIC]
    syll = sum(_syllables(t) for t in toks)
    if low.startswith(_EN_THROAT):
        defects.append("hook starts with throat-clearing: put the strange, "
                       "specific thing in the first words, not 'did you know/watch this'")
    if len(content) < 2:
        defects.append(f"vague hook: only {len(content)} concrete content word(s) "
                       f"{content} -- name the subject and what it does; a vague "
                       "question opens no curiosity gap")
    if syll > 14:
        defects.append(f"hook {syll} syllables (~{syll/4.2:.1f}s spoken > 2.5s window): "
                       "the hook must finish inside the swipe-decision window")
    return defects, {"hook_syllables": syll, "hook_content_words": len(content)}

# Opening-housekeeping gate (2026-12-25 hook cycle): retention studies
# (47-Short line-matched curves; 235-Short second-line value 27% hits
# vs 14% average) show seconds 4-10 lose ~31% of 4s survivors, mostly
# to housekeeping (series counts, names, "in this video", background,
# early CTA). hook_text_defects only saw line 1, so a strong hook
# followed by housekeeping passed blind. Defect-only, first 10s only;
# the same lines late (CTA at the end) stay legal.
_HOUSEKEEPING = (
    r"\bin this video\b", r"\btoday we(?:'ll| will| are)?\b",
    r"\bwelcome (?:back|to)\b", r"\bhi (?:guys|everyone|there)\b",
    r"\bmy name is\b", r"\bpart (?:\d+|one|two|three)\b",
    r"\bepisode \d+\b", r"\bday \d+ of\b",
    r"\blet me (?:explain|tell you|show you)\b",
    r"\bfirst,? (?:of all|let'?s|we need)\b",
    r"\bbefore we (?:start|begin)\b",
    r"\b(?:subscribe|follow me|like and|comment below|share this)\b",
    r"\bas (?:we|you) (?:all )?know\b", r"\bsince the beginning of time\b",
)

def opening_script_defects(sentences, wpm=160):
    """(defects, metrics); sentences = [str], [(text, start_s)] or
    [(text, start_s, end_s)] with real voice timings.

    Housekeeping/early-CTA in any sentence starting before 10s (line 1
    included: a greeting hook is housekeeping too) is a defect.
    words_by_3s is a metric only: top-Short studies report 10-11 words
    by 3s, but GOLDEN pace 150-165 WPM yields ~8 -- pace is locked by
    the factory spec, so this never gates, it only makes it visible.

    Opening sentence-length gate (2026-12-26, 0-2s/2-5s pacing split
    lesson from Shine-audience-lab, applied independently): a sentence
    starting before 5s that runs >3.5s gives the viewer no new
    information beat inside the swipe-decision window -- the hook
    lands, then one long line drags. Real GOLDEN honey timings:
    line2 2.84s, line3 3.03s, so 3.5s passes real work with margin
    while a 16-word line (~6s) fails. words_0_2/words_2_5 are
    metrics only (pace is factory-locked, same reason as words_by_3s).
    """
    defects, t, words_by_3s = [], 0.0, 0.0
    words_0_2 = words_2_5 = 0.0
    for i, s in enumerate(sentences):
        if isinstance(s, str):
            text, start, end = s, None, None
        else:
            text, start = s[0], s[1]
            end = s[2] if len(s) > 2 else None
        if start is None:
            start = t
        dur = (end - start) if end is not None else len(text.split()) / wpm * 60
        n_words = len(text.split())
        if dur > 0:
            for lo, hi in ((0.0, 2.0), (2.0, 5.0)):
                overlap = max(0.0, min(start + dur, hi) - max(start, lo))
                if lo == 0.0:
                    words_0_2 += n_words * overlap / dur
                else:
                    words_2_5 += n_words * overlap / dur
        if start < 5.0 and dur > 3.5:
            defects.append(
                f"opening sentence {i+1} runs {dur:.1f}s from {start:.1f}s "
                f"(>3.5s, {n_words} words): {text.strip()!r} -- no new "
                "information beat inside the 0-5s window; split it so "
                "proof/value lands as its own short line")
        if start < 3.0:
            words_by_3s += len(text.split()) * min(1.0, (3.0 - start) / dur) if dur else 0
        if start < 10.0:
            low = text.lower()
            for pat in _HOUSEKEEPING:
                if re.search(pat, low):
                    defects.append(
                        f"opening housekeeping at {start:.1f}s (sentence {i+1}): "
                        f"{text.strip()!r} -- seconds 4-10 lose the viewers the "
                        "hook caught; give value/proof in line 2, move "
                        "series/CTA/background after 10s or cut it")
                    break
        t = start + dur
    return defects, {"words_by_3s_est": round(words_by_3s, 1),
                     "words_0_2_est": round(words_0_2, 1),
                     "words_2_5_est": round(words_2_5, 1),
                     "opening_sentences_checked": len(sentences)}

# Hook-payoff closure (2026-12-26 hook cycle): every gate above saw
# the opening only. A hook can pass all of them while the script
# abandons its subject (bait: promise never closed -- viewers who
# stayed for the answer feel cheated and do not loop/share) or while
# sentence 2 merely restates the hook (the 2-5s value window spent
# saying the same thing twice). Defect-only, deliberately narrow so
# synonyms/pronouns cannot false-fire: closure fails only when ZERO
# hook content stems reappear in the second half of the script;
# restatement fails only at >=80% content overlap in sentence 2.
def _stems(text):
    out = set()
    for t in re.findall(r"[a-z']+", text.lower()):
        if t in _EN_STOP or t in _EN_GENERIC or t == "like" or len(t) < 3:
            continue
        out.add(t[:5] if len(t) > 5 else t.rstrip("s"))
    return out

def hook_payoff_defects(sentences):
    """(defects, metrics); sentences = [str] full script, hook first."""
    texts = [s if isinstance(s, str) else s[0] for s in sentences]
    if len(texts) < 4:
        return [], {"hook_payoff_closure": None}
    hook = _stems(texts[0])
    if len(hook) < 2:  # vague-hook gate already owns this case
        return [], {"hook_payoff_closure": None}
    defects = []
    second = _stems(texts[1])
    overlap2 = len(hook & second) / len(hook)
    if overlap2 >= 0.8:
        defects.append(
            f"sentence 2 restates the hook ({overlap2:.0%} content "
            f"overlap {sorted(hook & second)}): the 2-5s window must "
            "add proof/value, not repeat the promise")
    half = texts[len(texts) // 2:]
    closed = hook & set().union(*(_stems(s) for s in half))
    if not closed:
        defects.append(
            f"hook promise never closed: none of {sorted(hook)} "
            "reappears in the second half -- the payoff must name the "
            "hook's subject/result again, or the hook is bait")
    return defects, {"hook_payoff_closure": round(len(closed) / len(hook), 2),
                     "hook_sentence2_overlap": round(overlap2, 2)}

# Numeric-claim closure (2026-12-26 hook cycle): hook-analyzer-class
# tools reward "concrete numbers" in the hook, but nothing checked
# that the number is ever paid off. A hook number absent from the
# rest of the script is bait; a different number with the same unit
# later is a contradiction viewers catch in comments. Digits and
# number-words both count, normalised ("30" == "thirty").
_NUM_WORDS = {"zero":0,"one":1,"two":2,"three":3,"four":4,"five":5,
 "six":6,"seven":7,"eight":8,"nine":9,"ten":10,"eleven":11,"twelve":12,
 "thirteen":13,"fourteen":14,"fifteen":15,"sixteen":16,"seventeen":17,
 "eighteen":18,"nineteen":19,"twenty":20,"thirty":30,"forty":40,
 "fifty":50,"sixty":60,"seventy":70,"eighty":80,"ninety":90,
 "hundred":100,"thousand":1000,"million":1000000,"billion":1000000000}
_UNITS = {"degree","degrees","percent","%","second","seconds","minute",
 "minutes","hour","hours","day","days","year","years","meter","meters",
 "metre","metres","gram","grams","kilogram","kilograms","kg","cm","mm",
 "km","times","x"}

def _numbers(text):
    """[(value, unit_or_None)] from digits and number-words."""
    toks = re.findall(r"\d[\d,]*(?:\.\d+)?%?|[a-z]+|%", text.lower())
    out = []
    for i, t in enumerate(toks):
        v = None
        if t[0].isdigit():
            v = float(t.rstrip("%").replace(",", ""))
        elif t in _NUM_WORDS:
            v = float(_NUM_WORDS[t])
        if v is None:
            continue
        unit = None
        if t.endswith("%"):
            unit = "percent"
        elif i + 1 < len(toks) and toks[i + 1] in _UNITS:
            unit = toks[i + 1].rstrip("s")
        out.append((v, unit))
    return out

def hook_number_defects(sentences):
    """(defects, metrics); sentences = [str] full script, hook first."""
    texts = [s if isinstance(s, str) else s[0] for s in sentences]
    if len(texts) < 3:
        return [], {"hook_numbers": None}
    hook_nums = _numbers(texts[0])
    if not hook_nums:
        return [], {"hook_numbers": 0}
    body = [n for s in texts[1:] for n in _numbers(s)]
    body_vals = {v for v, _ in body}
    defects = []
    for v, unit in hook_nums:
        if v in body_vals:
            continue
        clash = [bv for bv, bu in body if unit and bu == unit]
        if clash:
            defects.append(
                f"hook number {v:g} {unit} contradicted later by "
                f"{clash[0]:g} {unit}: one number, one truth")
        else:
            defects.append(
                f"hook number {v:g}{' ' + unit if unit else ''} never "
                "reappears in the script: a specific number in the "
                "hook is a promise -- pay it off or drop it")
    return defects, {"hook_numbers": len(hook_nums)}

# Mid-script rehook metric (2026-12-26 hook cycle): rehook research
# (mini-hook every 30-40s long-form; ~10-15s in Shorts) targets the
# attention trough after the opening. A visual rehook is invisible to
# text, so this is a METRIC, never a defect: turn markers (but/yet/
# instead/however...) in the middle third of the script. Zero markers
# + zero visual events (visual_events gate) is the real dead zone;
# either channel alone can carry the trough.
_TURN = re.compile(r"\b(but|yet|instead|however|wait|actually|then|"
                   r"suddenly|watch|now)\b", re.I)

def rehook_metrics(sentences):
    texts = [s if isinstance(s, str) else s[0] for s in sentences]
    if len(texts) < 6:
        return {"mid_turn_markers": None}
    lo, hi = len(texts) // 3, 2 * len(texts) // 3
    hits = [i + 1 for i in range(lo, hi) if _TURN.search(texts[i])]
    return {"mid_turn_markers": len(hits), "mid_turn_sentences": hits}

def frame_gray(path, t=0.1, w=108, h=192):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", path,
                        "-frames:v", "1", "-vf", f"scale={w}:{h},format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    return r.stdout[:w * h], w, h

def stats(px):
    if not px:
        return 0.0, 0.0
    m = sum(px) / len(px)
    return m, math.sqrt(sum((p - m) ** 2 for p in px) / len(px))

def band(px, w, h, y0, y1):
    rows = [px[y * w:(y + 1) * w] for y in range(int(h * y0), int(h * y1))]
    return b"".join(rows)

def edge_density(px, w, h, y0, y1):
    """Fraction of pixels with a strong horizontal neighbour jump."""
    n = hits = 0
    for y in range(int(h * y0), int(h * y1)):
        row = px[y * w:(y + 1) * w]
        for a, b in zip(row, row[1:]):
            n += 1
            if abs(a - b) > 40:
                hits += 1
    return hits / n if n else 0.0

def hook_motion(path):
    """aHash distance 0s -> 1s/2s (same method as scripts/reels_critique)."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf",
                        "fps=2,scale=8:8,format=gray", "-f", "rawvideo", "-"],
                       capture_output=True)
    frames = [r.stdout[i:i + 64] for i in range(0, len(r.stdout) - 63, 64)]
    if len(frames) < 3:
        return 0
    def dist(a, b):
        ma, mb = sum(a) / 64, sum(b) / 64
        ha = sum(1 << i for i, p in enumerate(a) if p > ma)
        hb = sum(1 << i for i, p in enumerate(b) if p > mb)
        return bin(ha ^ hb).count("1") + min(16, int(abs(ma - mb) / 8))
    return max(dist(frames[0], frames[i]) for i in (2, min(len(frames) - 1, 4)))

def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0

def silence_spans(path, noise="-40dB", min_d=0.25):
    """[(start,end)] of silence below noise for >=min_d; None if no audio."""
    r = subprocess.run(["ffmpeg", "-v", "info", "-i", path, "-vn", "-af",
                        f"silencedetect=noise={noise}:d={min_d}", "-f", "null", "-"],
                       capture_output=True, text=True)
    if "does not contain any stream" in r.stderr or "Output file does not" in r.stderr:
        return None
    spans, start = [], None
    for line in r.stderr.splitlines():
        if "silence_start:" in line:
            start = float(line.rsplit(":", 1)[1])
        elif "silence_end:" in line and start is not None:
            spans.append((start, float(line.split("silence_end:")[1].split("|")[0])))
            start = None
    if start is not None:
        spans.append((start, duration(path)))
    return spans

def ahash_frame(path, t):
    px, w, h = frame_gray(path, t=t, w=8, h=8)
    if len(px) < 64:
        return None
    m = sum(px[:64]) / 64
    return sum(1 << i for i, p in enumerate(px[:64]) if p > m), m

def hash_dist(a, b):
    if not a or not b:
        return None
    return bin(a[0] ^ b[0]).count("1") + min(16, int(abs(a[1] - b[1]) / 8))

def beat_cadence(path):
    """Visual-change beats from aHash sampled every 0.5s.

    A beat = frame whose distance from the current stretch-start frame
    reaches >=6 (cumulative, so slow continuous motion still beats).
    Returns (beat_times, longest_static_stretch_s, second_beat_dist):
    second_beat_dist is the max distance from the 2s frame reached in
    the 2-5s window -- the payoff/reveal beat after the hook.
    """
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf",
                        "fps=2,scale=8:8,format=gray", "-f", "rawvideo", "-"],
                       capture_output=True)
    frames = [r.stdout[i:i + 64] for i in range(0, len(r.stdout) - 63, 64)]
    if len(frames) < 4:
        return [], 0.0, None
    def dist(a, b):
        ma, mb = sum(a) / 64, sum(b) / 64
        ha = sum(1 << i for i, p in enumerate(a) if p > ma)
        hb = sum(1 << i for i, p in enumerate(b) if p > mb)
        return bin(ha ^ hb).count("1") + min(16, int(abs(ma - mb) / 8))
    beats, start, longest = [0.0], 0, 0.0
    for i in range(1, len(frames)):
        if dist(frames[start], frames[i]) >= 6:
            beats.append(i * 0.5)
            longest = max(longest, (i - start) * 0.5)
            start = i
    longest = max(longest, (len(frames) - 1 - start) * 0.5)
    second = None
    if len(frames) > 6:  # need a 2s frame (index 4) and window to 5s
        base = frames[4]
        second = max(dist(base, frames[i])
                     for i in range(5, min(len(frames), 11)))
    return beats, longest, second

def hook_motion_detail(path):
    """Changed-pixel motion in 0-2s at 10fps (135x240 gray).

    aHash (8x8) misses a small moving subject and cannot see WHEN
    motion starts (a transformation at 1.5s still passes 0-vs-2s).
    frac = share of pixels changing by >25 gray levels per 0.1s step;
    the >25 floor makes film grain/noise read as 0.0 (measured:
    noise-only MAD 0.72 but frac 0.0) while a 60px subject moving
    80px/s reads frac 0.0030. Returns (onset_s|None, mean_frac,
    cumulative_frac_0_to_2s). Thresholds from the 2026-12-24
    head-to-head in benchmarks/RESULTS-2026-12-24-hook-motion-onset.md.
    """
    w, h = 135, 240
    r = subprocess.run(["ffmpeg", "-v", "error", "-t", "2.5", "-i", path,
                        "-vf", f"fps=10,scale={w}:{h},format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    n = w * h
    frames = [r.stdout[i:i + n] for i in range(0, len(r.stdout) - n + 1, n)]
    if len(frames) < 3:
        return None, 0.0, 0.0
    fracs = []
    for a, b in zip(frames, frames[1:]):
        fracs.append(sum(1 for x, y in zip(a, b) if abs(x - y) > 25) / n)
    onset = next((i * 0.1 for i, f in enumerate(fracs) if f >= 0.0005), None)
    mean_frac = sum(fracs[:20]) / max(1, len(fracs[:20]))
    last = frames[min(20, len(frames) - 1)]
    cum = sum(1 for x, y in zip(frames[0], last) if abs(x - y) > 25) / n
    return onset, mean_frac, cum

def visual_events(path, seconds=6.0):
    """Grid visual-event timeline in the first seconds (2026-12-25
    hook cycle; independent implementation of the documented
    video-analyzer grid measure, MIT -- clone failed execution-risk
    check, deleted unrun, no code copied).

    aHash beats + pixel-motion frac cannot tell WHAT changed: a
    caption chunk change fakes motion/beats while the scene is a
    still (measured honey-golden-v2: beats [0,1.5,2,5] pass, but the
    1.9-5.0s split shot is pixel-static outside caption/HUD bands).
    Gray 90x160 @10fps -> 9x16 cell means; per 0.1s step changed
    cells = |diff|>12. cut >=55% cells; pop = 2-40% cells, >=70% of
    them steady for prior 0.3s and new level persists 0.3s (overlay/
    badge/caption on steady region); else motion. Slow continuous
    subject motion can read as no event (cell means move <12) -- the
    defect below therefore also requires pixel-static outside the
    caption band. Returns (events, longest_event_free_s, window_end).
    """
    w, h, gw, gh = 90, 160, 9, 16
    r = subprocess.run(["ffmpeg", "-v", "error", "-t", str(seconds),
                        "-i", path, "-vf",
                        f"fps=10,scale={w}:{h},format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    n = w * h
    frames = [r.stdout[i:i + n] for i in range(0, len(r.stdout) - n + 1, n)]
    if len(frames) < 8:
        return [], 0.0, 0.0
    cw, ch = w // gw, h // gh
    grids = []
    for f in frames:
        grids.append([sum(sum(f[y * w + gx * cw:y * w + (gx + 1) * cw])
                          for y in range(gy * ch, (gy + 1) * ch))
                      / (cw * ch)
                      for gy in range(gh) for gx in range(gw)])
    nc, events = gw * gh, []
    for i in range(1, len(grids)):
        changed = [c for c in range(nc)
                   if abs(grids[i][c] - grids[i - 1][c]) > 12]
        frac = len(changed) / nc
        if frac < 0.02:
            continue
        t = round(i / 10, 2)
        if frac >= 0.55:
            kind = "cut"
        else:
            lo = max(0, i - 4)
            steady = sum(1 for c in changed
                         if max(grids[j][c] for j in range(lo, i))
                         - min(grids[j][c] for j in range(lo, i)) <= 6)
            j = min(len(grids) - 1, i + 3)
            persist = sum(1 for c in changed
                          if abs(grids[j][c] - grids[i][c]) <= 8)
            kind = ("pop" if frac <= 0.40
                    and steady / len(changed) >= 0.70
                    and persist / len(changed) >= 0.70 else "motion")
        if events and events[-1][1] == kind and t - events[-1][0] <= 0.3:
            continue
        events.append((t, kind, round(frac, 3)))
    end = round(len(frames) / 10, 2)
    marks = [0.0] + [t for t, _, _ in events] + [end]
    longest = max(b - a for a, b in zip(marks, marks[1:]))
    return events, round(longest, 2), end

def pixel_motion_excl_caption(path, t0, t1):
    """Mean changed-pixel frac in [t0,t1] outside caption/HUD bands."""
    w, h = 135, 240
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0),
                        "-t", str(max(0.1, t1 - t0)), "-i", path, "-vf",
                        f"fps=10,scale={w}:{h},format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    n = w * h
    frames = [r.stdout[i:i + n] for i in range(0, len(r.stdout) - n + 1, n)]
    if len(frames) < 2:
        return 0.0
    idx = [y * w + x for y in range(h) if y >= 0.10 * h
           and not 0.48 * h <= y < 0.66 * h for x in range(w)]
    return sum(sum(1 for i in idx if abs(a[i] - b[i]) > 25) / len(idx)
               for a, b in zip(frames, frames[1:])) / (len(frames) - 1)

def check(path, question="", expect_loop=False):
    defects = []
    px, w, h = frame_gray(path)
    if len(px) < w * h:
        return {"ok": False, "defects": ["unreadable video / no first frame"],
                "metrics": {}}
    mean, std = stats(px)
    top_mean, top_std = stats(band(px, w, h, 0.05, 0.28))
    bottom_edges = edge_density(px, w, h, 0.84, 1.0)
    motion = hook_motion(path)
    if std < 8:
        defects.append("blank/flat first frame (std<8): nothing to understand instantly")
    if mean < 18:
        defects.append("near-black first frame: viewer sees darkness, not the subject")
    if top_std < 18:
        defects.append("low contrast in top text band (std<18): hook text/subject "
                       "will not read at a glance -- add contrast panel or bolder subject")
    if bottom_edges > 0.025:  # seeded UI-zone text measured 0.047; clean=0.0
        defects.append("busy bottom 16% (UI zone): platform caption/buttons will "
                       "cover it -- move subject/text up")
    m_onset, m_mean_frac, m_cum_frac = hook_motion_detail(path)
    if motion < 6 and m_mean_frac < 0.0005 and m_cum_frac < 0.004:
        defects.append(f"static hook: visual distance {motion}, changed-pixel "
                       f"frac {m_mean_frac:.4f} in first 2s -- "
                       "open on the transformation, not a still")
    elif motion < 6 and m_mean_frac < 0.0015:
        defects.append(f"weak hook motion: changed-pixel frac {m_mean_frac:.4f} "
                       "(<0.0015) in first 2s -- a slow drift reads as a "
                       "slideshow; make the subject visibly transform")
    if m_onset is None or m_onset > 0.6:
        when = "never" if m_onset is None else f"at {m_onset:.1f}s"
        defects.append(f"motion onset {when} (>0.6s): the first frame must "
                       "already be moving inside the swipe-decision window")
    words = question.split()
    hook_metrics = {"hook_syllables": None, "hook_content_words": None}
    if question:
        text_defects, hook_metrics = hook_text_defects(question)
        defects.extend(text_defects)
    # --- audio channel + ending (2026-12-24 extension) ---
    dur = duration(path)
    spans = silence_spans(path)
    onset = None
    tail_silence = 0.0
    if spans is None:
        defects.append("no audio stream: hook has no audio channel")
    else:
        onset = spans[0][1] if spans and spans[0][0] < 0.05 else 0.0
        if onset > 0.35:
            defects.append(f"audio onset at {onset:.2f}s (>0.35s silent lead): "
                           "voice/SFX must land inside the swipe-decision window")
        if spans and dur and spans[-1][1] >= dur - 0.05:
            tail_silence = dur - spans[-1][0]
    # --- internal dead air (2026-12-25 editing cycle): onset/tail were
    # gated, the middle was not. Real English Reels measured at -30dB
    # (voice gaps under quiet SFX): domino 0.79s at 2.42s right after
    # the hook, spinning-top 1.01s at 27.1s, suction 4x ~0.44s natural
    # sentence pauses. Defect only >0.55s internal; 0.35-0.55s spans
    # are metrics (breathing room), lead/tail keep their own gates.
    internal_silence = []
    if spans is not None and dur:
        for s, e in silence_spans(path, noise="-30dB", min_d=0.2) or []:
            if s > 0.35 and e < dur - 0.35 and e - s > 0.35:
                internal_silence.append((round(s, 2), round(e - s, 2)))
                if e - s > 0.55:
                    defects.append(
                        f"internal dead air {e - s:.2f}s at {s:.2f}s (<-30dB, "
                        ">0.55s): voice stops mid-Reel -- tighten the gap to "
                        "~0.3s or fill it with a clean SFX beat")
    # --- beat cadence (2026-12-24 extension): meaning must change
    # every ~2.5s, not only inside the hook; a static stretch or a
    # missing second beat (2-5s) is where viewers leave. ---
    beats, longest_static, second_beat = beat_cadence(path)
    if dur > 6 and second_beat is not None and second_beat < 6:
        defects.append(f"no second beat: visual distance {second_beat} in "
                       "2-5s window -- hook promises, then nothing changes; "
                       "put the reveal/transformation there")
    if longest_static > 3.0:
        defects.append(f"static stretch {longest_static:.1f}s (>3.0s): a "
                       "slideshow segment inside the Reel -- cut it or "
                       "make the meaning change")
    # --- visual-event timeline (2026-12-25): caption changes must not
    # fake a beat. Defect only when a >2.5s event-free stretch inside
    # the first 6s is ALSO pixel-static outside caption/HUD bands
    # (slow subject motion reads event-free on the grid but moves
    # pixels: synthetic slide 0.0096 vs honey-v2 static shot 0.0000).
    v_events, v_longest_free, v_end = visual_events(path)
    if dur > 4 and v_longest_free > 2.5:
        marks = [0.0] + [t for t, _, _ in v_events] + [v_end]
        a, b = max(zip(marks, marks[1:]), key=lambda p: p[1] - p[0])
        if pixel_motion_excl_caption(path, a, b) < 0.001:
            defects.append(
                f"no visual event {a:.1f}-{b:.1f}s ({b - a:.1f}s, first 6s): "
                "scene is a still and only captions change -- cut or "
                "transform the subject inside the hook/second-beat window")
    seam = tail_motion = None
    if dur > 2:
        first = ahash_frame(path, 0.05)
        last = ahash_frame(path, max(0.0, dur - 0.1))
        seam = hash_dist(first, last)
        tail_motion = hash_dist(ahash_frame(path, dur - 1.5), last)
        if expect_loop and seam is not None and seam > 14:
            defects.append(f"loop seam distance {seam} (>14): last frame does not "
                           "flow back into the first -- match frames or drop the loop design")
        if tail_motion is not None and tail_motion < 3 and tail_silence > 0.8:
            defects.append(f"dead tail: static last 1.5s + {tail_silence:.1f}s silence "
                           "signals the end early -- cut to the payoff")
    return {"ok": not defects, "defects": defects,
            "metrics": {"first_frame_mean": round(mean, 1),
                        "first_frame_std": round(std, 1),
                        "top_band_std": round(top_std, 1),
                        "bottom_ui_edge_density": round(bottom_edges, 4),
                        "hook_motion_0_2s": motion,
                        "motion_onset_s": m_onset,
                        "hook_changed_frac_mean": round(m_mean_frac, 5),
                        "hook_changed_frac_cum_2s": round(m_cum_frac, 5),
                        "question_words": len(words),
                        **hook_metrics,
                        "duration_s": round(dur, 2),
                        "audio_onset_s": None if onset is None else round(onset, 2),
                        "tail_silence_s": round(tail_silence, 2),
                        "internal_silence_spans": internal_silence,
                        "max_internal_silence_s": max(
                            (d for _, d in internal_silence), default=0.0),
                        "loop_seam_distance": seam,
                        "tail_motion_1_5s": tail_motion,
                        "beat_times_s": beats,
                        "longest_static_stretch_s": round(longest_static, 1),
                        "second_beat_distance_2_5s": second_beat,
                        "visual_events_0_6s": v_events,
                        "longest_event_free_0_6s": v_longest_free}}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--question", default="")
    ap.add_argument("--expect-loop", action="store_true")
    ap.add_argument("--script", default="",
                    help="script text file; opening-housekeeping gate on its sentences")
    a = ap.parse_args()
    r = check(a.video, a.question, expect_loop=a.expect_loop)
    if a.script:
        text = open(a.script, encoding="utf-8").read()
        sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
        d, m = opening_script_defects(sents)
        r["defects"] += d
        r["metrics"].update(m)
        d, m = hook_payoff_defects(sents)
        r["defects"] += d
        r["metrics"].update(m)
        # numeric-claim gate existed since 2026-12-26 10:44 but was
        # never wired into the CLI: --script passed numeric bait blind
        d, m = hook_number_defects(sents)
        r["defects"] += d
        r["metrics"].update(m)
        r["metrics"].update(rehook_metrics(sents))
        r["ok"] = not r["defects"]
    print(json.dumps(r, ensure_ascii=False, indent=1))
    sys.exit(0 if r["ok"] else 1)
