import json, os, subprocess, sys, tempfile, unittest
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0,os.path.join(ROOT,"skills/language-learning/language-data-audit/scripts"))
sys.path.insert(0,os.path.join(ROOT,"skills/shared/agent-handoff-resume/scripts"))
sys.path.insert(0,os.path.join(ROOT,"skills/reels/reels-visual-critic/scripts"))
import audit_language_data as ald, handoff_check as hc

class LanguageAudit(unittest.TestCase):
    def test_seeded_errors_and_readonly(self):
        recs=[{"id":"1","word":"Haus","translation":"house","image":"haus.webp","related_ids":["2"]},
              {"id":"1","word":"Haus","translation":"Haus","image":"missing.webp","related_ids":["99"]},
              {"id":"2","word":"","translation":"","image":"","related_ids":[]}]
        with tempfile.TemporaryDirectory() as d:
            p=os.path.join(d,"data.json"); json.dump(recs,open(p,"w"))
            open(os.path.join(d,"haus.webp"),"w").close()
            r=ald.audit(p,images_dir=d,banned=["forbidden"])
            kinds=set(r["issue_counts"])
            self.assertTrue(r["source_unchanged"])
            for k in ["duplicate_id","duplicate_word","missing_field","translation_equals_source",
                      "broken_image_ref","broken_relation_ref"]:
                self.assertIn(k,kinds)
    def test_clean_data(self):
        recs=[{"id":"1","word":"Haus","translation":"house"}]
        with tempfile.TemporaryDirectory() as d:
            p=os.path.join(d,"d.json"); json.dump(recs,open(p,"w"))
            self.assertEqual(ald.audit(p)["issues"],[])

class Handoff(unittest.TestCase):
    def test_good_and_bad(self):
        good=("# RESUME x 2026-12-22\n## Goal\ng\n## Current state\ns\n## Done (with evidence)\nd\n"
              "## Decisions and constraints\nc\n## Blockers (owner)\nnone\n## Next step (one)\nrun the tests\n"
              "## How to verify\npytest\n## Key files\nREADME.md\n"+"detail "*40)
        bad="# notes\nsome progress happened, continue later\n"
        with tempfile.TemporaryDirectory() as d:
            g=os.path.join(d,"g.md"); open(g,"w").write(good)
            b=os.path.join(d,"b.md"); open(b,"w").write(bad)
            self.assertTrue(hc.check(g)["ok"],hc.check(g))
            self.assertFalse(hc.check(b)["ok"])
    def test_secret_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=os.path.join(d,"r.md"); open(p,"w").write("2026-12-22 api_key = abcdefgh12345678\n")
            self.assertIn("possible_secret_pattern",hc.check(p)["issues"])

class ReelsAnalyzer(unittest.TestCase):
    def make(self,d,name,src):
        p=os.path.join(d,name)
        subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i",src,"-f","lavfi","-i",
                        "sine=frequency=440:duration=6","-shortest","-c:v","libx264","-pix_fmt","yuv420p",p],
                       check=True)
        return p
    def test_static_vs_moving(self):
        import analyze_reel as ar
        with tempfile.TemporaryDirectory() as d:
            static=self.make(d,"s.mp4","color=c=blue:s=270x480:r=30:d=6")
            moving=self.make(d,"m.mp4","testsrc2=s=270x480:r=30:d=6")
            rs,rm=ar.analyze(static),ar.analyze(moving)
            self.assertIn("static_segment_over_2.5s",rs["red_lines"])
            self.assertNotIn("static_segment_over_2.5s",rm["red_lines"])
            self.assertGreater(max(rm["motion_per_0.5s"]),max(rs["motion_per_0.5s"]))

class SearchBoundary(unittest.TestCase):
    def test_voice_not_invoiceplane(self):
        sys.path.insert(0,os.path.join(ROOT,"scripts"))
        import search_capabilities as sc
        caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json")))["capabilities"]
        hits={c["id"] for c in caps if sc.matches(c,"voice")}
        self.assertNotIn("invoiceplane",hits); self.assertNotIn("lago",hits)
        self.assertTrue(hits)
        ar={c["id"] for c in caps if sc.matches(c,"صوت")}
        self.assertTrue(ar)
class Library(unittest.TestCase):
    def test_validate(self):
        r=subprocess.run([sys.executable,os.path.join(ROOT,"scripts/validate_library.py")],
                         capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
if __name__=="__main__": unittest.main()

class RecommendProblems(unittest.TestCase):
    def top(self,q):
        sys.path.insert(0,os.path.join(ROOT,"scripts"))
        import recommend as rc
        scored,domains,warnings=rc.recommend(q,top=3)
        return [c["id"] for _,c,_ in scored],warnings
    def test_real_problems(self):
        cases={"قص سكتات من ريلز":{"auto-editor","ffmpeg"},
               "صوت عربي تجاري":{"silma-tts"},
               "كابشن كاراوكي عربي":{"libass"},
               "تحليل ريلز ناجح":{"pyscenedetect","ffmpeg","reels-visual-critic"},
               "توليد صورة":{"comfyui","flux1-schnell"},
               "هوك أول ثانيتين":{"reels-visual-critic"},
               "نموذج لغوي محلي":{"llama-cpp","qwen3-4b"}}
        for q,expect in cases.items():
            ids,w=self.top(q); self.assertTrue(ids and ids[0] in expect,f"{q} -> {ids}"); self.assertTrue(w)
class Staleness(unittest.TestCase):
    def test_stale_and_unknown(self):
        sys.path.insert(0,os.path.join(ROOT,"scripts"))
        import staleness,datetime
        today=datetime.date(2026,12,23)
        self.assertTrue(staleness.is_stale({"last_activity":"2024-01-01"},today))
        self.assertFalse(staleness.is_stale({"last_activity":"2026-12-01"},today))
        self.assertFalse(staleness.is_stale({"last_activity":"UNKNOWN"},today))
class DomainPages(unittest.TestCase):
    def test_arabic_readmes_and_merges(self):
        caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json")))["capabilities"]
        domains={d for c in caps for d in c["domains"]}
        for d in domains:
            p=os.path.join(ROOT,"domains",d,"README.md")
            self.assertTrue(os.path.exists(p),d)
            t=open(p,encoding="utf-8").read()
            self.assertIn("أفضل 3",t); self.assertIn("RANKING.md",t)
        for gone in ("reels-video","skills","datasets","subtitles","advertising","security","analytics"):
            self.assertNotIn(gone,domains)
            self.assertFalse(os.path.isdir(os.path.join(ROOT,"domains",gone)),gone)
class GithubStarsTopics(unittest.TestCase):
    def test_every_domain_has_explicit_topics(self):
        # 2026-12-23: bare "hooks" searched React/git hooks (0/15 relevant)
        sys.path.insert(0,os.path.join(ROOT,"scripts"))
        import github_stars as gs
        caps=json.load(open(os.path.join(ROOT,"registry/capabilities.json")))["capabilities"]
        for d in {d for c in caps for d in c["domains"]}:
            self.assertIn(d,gs.TOPICS,d)
        self.assertNotIn("hooks",gs.TOPICS["hooks"])
        # 2026-12-23 simulation cycle: bare "simulation"/"benchmarking"
        # returned physics games and HTTP load tools (0/15 relevant), and
        # only topics[0] was ever queried.
        self.assertNotIn("simulation",gs.TOPICS["simulation"])
        self.assertNotIn("benchmarking",gs.TOPICS["simulation"])
        dup={"items":[{"full_name":"a/b","stargazers_count":5,"license":{"spdx_id":"MIT"},"pushed_at":"2026-01-01","html_url":"u","description":"d"},
                      {"full_name":"a/b","stargazers_count":9,"license":{"spdx_id":"MIT"},"pushed_at":"2026-01-01","html_url":"u","description":"d"}]}
        parsed=gs.parse(dup); self.assertEqual(len(parsed),1); self.assertEqual(parsed[0]["stars"],9)
class AHashSemantic(unittest.TestCase):
    def test_cut_detected_single_scene_quiet(self):
        # 2026-12-23: scene>0.35 missed a real cut (0.175) and gradual xfade
        if subprocess.run(["ffmpeg","-version"],capture_output=True).returncode: self.skipTest("no ffmpeg")
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        with tempfile.TemporaryDirectory() as d:
            cut=os.path.join(d,"cut.mp4"); one=os.path.join(d,"one.mp4")
            subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","color=0x1a5276:s=160x284:d=2:r=10",
              "-f","lavfi","-i","color=0xf39c12:s=160x284:d=2:r=10","-filter_complex",
              "[0][1]xfade=transition=fade:duration=0.5:offset=1.5","-y",cut],check=True)
            subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","color=0x1a5276:s=160x284:d=4:r=10","-y",one],check=True)
            ev,_=rc.ahash_semantic_changes(cut); self.assertTrue(ev,ev)
            ev1,_=rc.ahash_semantic_changes(one); self.assertEqual(ev1,[])
class CritiqueMissingInput(unittest.TestCase):
    def test_missing_file_scores_zero_not_100(self):
        # 2026-12-23: missing file returned score_proxy=100, zero defects
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        r=rc.critique("/nonexistent/definitely-missing.mp4")
        self.assertEqual(r["score_proxy"],0); self.assertTrue(r["defects"])
        # 2026-12-26: no score_caps on this early return, so simulate
        # ranked the failed render 85 > clean-with-3-minor 55
        self.assertEqual(r["score_caps"],
                         [{"reason":"unreadable or missing input","cap":0}])
        import simulate as sim
        self.assertEqual(sim.rank_score(r),0)
class CritiqueSilentClipBlackHook(unittest.TestCase):
    def test_planted_defects_caught_no_false_fire(self):
        # 2026-12-25: no-audio Reel, +2.3dBTP clipping and black first
        # frame all passed critique (black->scene inflates hook_motion)
        if subprocess.run(["ffmpeg","-version"],capture_output=True).returncode: self.skipTest("no ffmpeg")
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        with tempfile.TemporaryDirectory() as d:
            def mk(name,args):
                p=os.path.join(d,name)
                subprocess.run(["ffmpeg","-v","error","-y"]+args+["-c:v","libx264","-pix_fmt","yuv420p",p],check=True)
                return rc.critique(p)
            silent=mk("s.mp4",["-f","lavfi","-i","color=c=red:s=160x284:r=10:d=3"])
            self.assertFalse(silent["has_audio"])
            self.assertTrue(any("no audio" in x["defect"] for x in silent["defects"]))
            black=mk("b.mp4",["-f","lavfi","-i","color=c=black:s=160x284:r=10:d=1",
              "-f","lavfi","-i","color=c=green:s=160x284:r=10:d=2",
              "-f","lavfi","-i","sine=frequency=220:d=3",
              "-filter_complex","[0][1]concat=n=2:v=1:a=0[v]","-map","[v]","-map","2:a","-c:a","aac"])
            self.assertTrue(any("black" in x["defect"] for x in black["defects"]),black["defects"])
            blue=mk("bl.mp4",["-f","lavfi","-i","color=c=blue:s=160x284:r=10:d=3",
              "-f","lavfi","-i","sine=frequency=440:d=3","-af","volume=20dB",
              "-map","0:v","-map","1:a","-c:a","aac","-shortest"])
            self.assertGreater(blue["true_peak_dbtp"],-1.0)
            self.assertTrue(any("true peak" in x["defect"] for x in blue["defects"]))
            self.assertFalse(any("black" in x["defect"] for x in blue["defects"]),
                             "saturated blue luma ~16 must not false-fire")
            # 2026-12-25 real-reel A/B: black first 0.5s scored 55 vs
            # original 40 (black->scene inflates hook_motion and fakes a
            # semantic change). Hard defects cap the score instead.
            self.assertLessEqual(black["score_proxy"],20)
            self.assertLessEqual(silent["score_proxy"],20)
            self.assertTrue(black["score_caps"])
class CritiqueSegmentLoudnessJump(unittest.TestCase):
    def test_quiet_segment_caught_clean_passes(self):
        # 2026-12-25: a -9dB/6s segment passed integrated -14.64 LUFS
        # and TP -1.09; per-segment jump gate catches it, clean passes.
        if subprocess.run(["ffmpeg","-version"],capture_output=True).returncode: self.skipTest("no ffmpeg")
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        with tempfile.TemporaryDirectory() as d:
            def mk(name,af):
                p=os.path.join(d,name)
                subprocess.run(["ffmpeg","-v","error","-y","-f","lavfi",
                  "-i","color=c=green:s=160x284:r=10:d=12","-f","lavfi",
                  "-i","sine=frequency=220:d=12","-af",af,"-map","0:v",
                  "-map","1:a","-c:v","libx264","-pix_fmt","yuv420p",
                  "-c:a","aac","-shortest",p],check=True)
                return p
            clean=mk("c.mp4","volume=-12dB")
            self.assertEqual(rc.segment_loudness_jumps(clean),[])
            quiet=mk("q.mp4","volume=-12dB,volume=-9dB:enable='between(t,4,10)'")
            jumps=rc.segment_loudness_jumps(quiet)
            self.assertTrue(jumps,jumps)
            self.assertTrue(all(v<=-5 for j in jumps for v in j["dev_db"]))
class SfxCleanTemplate(unittest.TestCase):
    def test_fixed_durations_and_peak(self):
        sys.path.insert(0,os.path.join(ROOT,"templates/sfx-clean")); import make_sfx as ms
        with tempfile.TemporaryDirectory() as d:
            for name,fn in ms.SOUNDS.items():
                m=ms.write_wav(os.path.join(d,name+".wav"),fn())
                self.assertLessEqual(m["duration_s"],0.40,name)
                self.assertAlmostEqual(m["peak_dbfs"],-12.0,places=1)
                self.assertLess(m["rms_dbfs"],-18,name)  # under voice, never over it
class TopicDedupeTemplate(unittest.TestCase):
    def test_flag_only_never_autoreject_and_fallback_declared(self):
        # 2026-12-23: e5 AUC 0.833 vs char baseline 0.292; hard negative 0.906
        sys.path.insert(0,os.path.join(ROOT,"templates/ai-models")); import topic_dedupe as td
        self.assertEqual(td.verdict(0.95),"REVIEW_DUPLICATE")  # flag, not reject
        self.assertEqual(td.verdict(0.50),"DISTINCT")
        self.assertGreater(td.char_sim("لماذا يطفو الزيت فوق الماء؟","لماذا يطفو الزيت فوق الماء؟"),0.99)
class CritiqueDeadZoneHook(unittest.TestCase):
    def test_dead_zone_and_static_hook_localized(self):
        # 2026-12-23: critique counted changes but never said WHERE the
        # viewer exits; semantic events lag 2s so hook needs own check
        if subprocess.run(["ffmpeg","-version"],capture_output=True).returncode: self.skipTest("no ffmpeg")
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        self.assertEqual(rc.dead_zones([2.0,3.5,10.0],12.0),
                         [{"from_s":3.5,"to_s":10.0,"gap_s":6.5}])
        self.assertEqual(rc.dead_zones([2.0,4.0,6.0,8.0,10.0],12.0),[])
        with tempfile.TemporaryDirectory() as d:
            still=os.path.join(d,"still.mp4"); move=os.path.join(d,"move.mp4")
            subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i",
              "color=0x1a5276:s=160x284:d=3:r=10","-y",still],check=True)
            subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i",
              "color=0x1a5276:s=160x284:d=1:r=10","-f","lavfi","-i",
              "color=0xf39c12:s=160x284:d=2:r=10","-filter_complex",
              "[0][1]concat=n=2:v=1:a=0","-y",move],check=True)
            self.assertLess(rc.hook_motion(still),6)
            self.assertGreaterEqual(rc.hook_motion(move),6)
class CritiqueUniformFirstFrame(unittest.TestCase):
    def test_white_and_blue_cards_capped_textured_passes(self):
        # 2026-12-25: white-first and blue-first hooks scored 55 vs
        # clean 40 (uniform->scene inflates hook_motion, mean misses
        # blue/gray); spatial std separates cards from real frames
        if subprocess.run(["ffmpeg","-version"],capture_output=True).returncode: self.skipTest("no ffmpeg")
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        with tempfile.TemporaryDirectory() as d:
            def clip(name,first):
                out=os.path.join(d,name)
                subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i",
                  f"{first}:s=160x284:d=0.5:r=10","-f","lavfi","-i",
                  "testsrc2=s=160x284:d=2.5:r=10","-filter_complex",
                  "[0][1]concat=n=2:v=1:a=0","-y",out],check=True)
                return out
            for name,first in (("w.mp4","color=white"),("b.mp4","color=blue")):
                m=rc.critique(clip(name,first))
                self.assertLessEqual(m["first_frame_std"],2.0,name)
                self.assertTrue(any("uniform/blank first frame" in x["defect"]
                                    for x in m["defects"]),name)
                self.assertLessEqual(m["score_proxy"],20,name)
            clean=os.path.join(d,"c.mp4")
            subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i",
              "testsrc2=s=160x284:d=3:r=10","-y",clean],check=True)
            m=rc.critique(clean)
            self.assertGreater(m["first_frame_std"],2.0)
            self.assertFalse(any("uniform/blank" in x["defect"] for x in m["defects"]))
class MakerGate(unittest.TestCase):
    def test_gate_rejects_slideshow_passes_semantic(self):
        # 2026-12-23: makers claim virality; gate verdict from measured critique
        sys.path.insert(0,os.path.join(ROOT,"templates","viral-reels-makers"))
        import maker_gate as mg
        base={"duration_s":12,"width":540,"height":960,"hook_motion_0_2s":22,
              "dead_zones_s":[],"semantic_changes_s":[2,4,6,8,10],
              "freeze_starts_s":[],"silences_over_0_22s":0,"loudness_lufs":-14.0,"defects":[]}
        self.assertEqual(mg.verdict(base,proxy=True)["verdict"],"PASS")
        bad=dict(base,hook_motion_0_2s=0,dead_zones_s=[{"from_s":0,"to_s":12,"gap_s":12}],
                 semantic_changes_s=[])
        v=mg.verdict(bad,proxy=True); self.assertEqual(v["verdict"],"REJECT")
        self.assertGreaterEqual(len(v["fails"]),3)
        # 2026-12-25: gate PASSed planted black-hook/clipping/silent
        # outputs because it never read critique's new fields
        good=dict(base,has_audio=True,first_frame_mean=120,true_peak_dbtp=-1.5)
        self.assertEqual(mg.verdict(good,proxy=True)["verdict"],"PASS")
        for mod in ({"first_frame_mean":0},{"true_peak_dbtp":2.3},{"has_audio":False}):
            v=mg.verdict(dict(good,**mod),proxy=True)
            self.assertEqual(v["verdict"],"REJECT",mod)
        # 2026-12-25: merged burned caption + hard score cap PASSed
        # because defects were only echoed as repairs
        cap_bad=dict(good,defects=[{"defect":"burned caption reads ['honeynever'] != script","repair":"fix"}])
        self.assertEqual(mg.verdict(cap_bad,proxy=True)["verdict"],"REJECT")
        capped=dict(good,score_caps=[{"reason":"freeze from 0s","cap":20}])
        self.assertEqual(mg.verdict(capped,proxy=True)["verdict"],"REJECT")
        # proxy waives only the duration defect critique always adds <25s
        dur=dict(good,defects=[{"defect":"duration<25s (sample/proxy only)","repair":"extend"}])
        self.assertEqual(mg.verdict(dur,proxy=True)["verdict"],"PASS")
        self.assertEqual(mg.verdict(dur)["verdict"],"REJECT")
        # 2026-12-25: "vertical" alone PASSed 720x900 (4:5), 360x640
        # low-res and 12fps maker outputs (all measured PASS before)
        prod=dict(good,duration_s=28,width=1080,height=1920,fps=30,
                  semantic_changes_s=[2,4,6,8,10,12,14])
        self.assertEqual(mg.verdict(prod)["verdict"],"PASS")
        self.assertEqual(mg.verdict(dict(prod,width=720,height=1280,fps=24))["verdict"],"PASS")
        for mod in ({"width":720,"height":900},{"width":360,"height":640},{"fps":12}):
            self.assertEqual(mg.verdict(dict(prod,**mod))["verdict"],"REJECT",mod)
        # proxy waives resolution/fps, never the 9:16 shape
        self.assertEqual(mg.verdict(dict(good,width=540,height=960),proxy=True)["verdict"],"PASS")
        self.assertEqual(mg.verdict(dict(good,width=540,height=675),proxy=True)["verdict"],"REJECT")
class CritiqueCaptionOcr(unittest.TestCase):
    def test_merged_and_wrong_words_caught_clean_passes(self):
        # 2026-12-25: burned-caption merged/wrong words passed every
        # pixel/audio check; Tesseract gray+threshold crop read 7/7
        # planted frames exactly, 2x-upscaled crop only 3/7
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        self.assertTrue(rc.caption_words_match("Honey never spoils","Honey never spoils")[0])
        self.assertTrue(rc.caption_words_match("Honey never spoils!","honey  never\nspoils")[0])
        self.assertFalse(rc.caption_words_match("Honey never spoils","Honeynever spoils")[0])
        self.assertFalse(rc.caption_words_match("Honey never spoils","Honey never boils")[0])
        self.assertFalse(rc.caption_words_match("Honey never spoils","")[0])
class DailyTopGate(unittest.TestCase):
    def test_duplicate_unclear_license_and_cloning_filtered(self):
        # 2026-12-23: DAILY_TOP listed openmotion twice, NOASSERTION
        # licenses and a voice-cloning tool as "exceptional" (4/8 noise)
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import daily_top_tools as dt
        def repo(full,lic,desc):
            return {"full_name":full,"name":full.split("/")[1],
              "html_url":f"https://github.com/{full}","stargazers_count":9000,
              "pushed_at":"2026-12-23T00:00:00Z",
              "license":{"spdx_id":lic} if lic else None,"description":desc}
        items=[("video-editing",repo("a/openmotion","Apache-2.0","motion graphics")),
               ("motion-graphics",repo("a/openmotion","Apache-2.0","motion graphics")),
               ("motion-graphics",repo("b/lemo","NOASSERTION","film styles")),
               ("text-to-speech",repo("c/sovits","MIT","few shot voice cloning")),
               ("video-editing",repo("d/known","MIT","editor"))]
        kept,dropped=dt.filter_candidates(items,{"https://github.com/d/known"},set())
        self.assertEqual([k["name"] for k in kept],["a/openmotion"])
        self.assertEqual(dropped,{"duplicate":1,"known":1,"bad_keyword":1,"unclear_license":1,"documented_no_add":0,"fork":0,"archived":0,"stale":0})
    def test_documented_no_add_not_relisted(self):
        # 2026-12-25: unsloth/Graphite/FunASR/openmotion documented no-add
        # 2026-12-23 were re-listed as exceptional new (4/4 noise)
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import daily_top_tools as dt
        def repo(full):
            return {"full_name":full,"name":full.split("/")[1],
              "html_url":f"https://github.com/{full}","stargazers_count":9000,
              "pushed_at":"2026-12-25T00:00:00Z",
              "license":{"spdx_id":"Apache-2.0"},"description":"tool"}
        items=[("text-to-speech",repo("unslothai/unsloth")),
               ("motion-graphics",repo("GraphiteEditor/Graphite")),
               ("video-editing",repo("nexu-io/openmotion")),
               ("video-editing",repo("new/real-candidate"))]
        kept,dropped=dt.filter_candidates(items,set(),set(),dt.load_documented_no_add())
        self.assertEqual([k["name"] for k in kept],["new/real-candidate"])
        self.assertEqual(dropped["documented_no_add"],3)
    def test_fork_and_topic_only_cloning_filtered(self):
        # 2026-12-25 planted: fork of a known tool + cloning only in
        # topics (clean description) passed as exceptional new (2/2 noise)
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import daily_top_tools as dt
        def repo(full,fork=False,topics=None):
            return {"full_name":full,"name":full.split("/")[1],
              "html_url":f"https://github.com/{full}","stargazers_count":9000,
              "pushed_at":"2026-12-25T00:00:00Z","license":{"spdx_id":"MIT"},
              "description":"fast editor","fork":fork,"topics":topics or []}
        items=[("video-editing",repo("x/ffmpeg-fork",fork=True)),
               ("text-to-speech",repo("y/synth",topics=["voice-cloning"])),
               ("video-editing",repo("z/real-new"))]
        kept,dropped=dt.filter_candidates(items,set(),set())
        self.assertEqual([k["name"] for k in kept],["z/real-new"])
        self.assertEqual((dropped["fork"],dropped["bad_keyword"]),(1,1))
    def test_archived_stale_music_byok_filtered(self):
        # 2026-12-25 planted: archived, 2021-stale, background-music
        # generator and BYOK paid-key tools all passed as exceptional new
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import daily_top_tools as dt
        import datetime
        def repo(full,**kw):
            r={"full_name":full,"name":full.split("/")[1],
              "html_url":f"https://github.com/{full}","stargazers_count":9000,
              "pushed_at":"2026-12-25T00:00:00Z","license":{"spdx_id":"MIT"},
              "description":"fast local tool","fork":False,"topics":[]}
            r.update(kw); return r
        items=[("video-editing",repo("a/archived-tool",archived=True)),
               ("video-editing",repo("b/stale-tool",pushed_at="2021-01-01T00:00:00Z")),
               ("video-editing",repo("c/music-tool",description="auto background music generator")),
               ("video-editing",repo("d/byok-tool",description="bring your own OpenAI API key")),
               ("video-editing",repo("e/music-analysis",description="detect music in audio to reject it")),
               ("video-editing",repo("f/real-new"))]
        kept,dropped=dt.filter_candidates(items,set(),set(),today=datetime.date(2026,12,25))
        self.assertEqual([k["name"] for k in kept],["e/music-analysis","f/real-new"])
        self.assertEqual((dropped["archived"],dropped["stale"],dropped["bad_keyword"]),(1,1,2))
    def test_noncommercial_hyphen_underscore_and_nc_license_filtered(self):
        # 2026-12-26 planted: desc hyphens were spaced but BAD phrases
        # kept theirs, so non-commercial/cc-by-nc never matched, and a
        # CC-BY-NC-4.0 SPDX license passed as exceptional (3/4 noise)
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import daily_top_tools as dt
        import datetime
        def repo(full,lic="MIT",desc="fast local tool"):
            return {"full_name":full,"name":full.split("/")[1],
              "html_url":f"https://github.com/{full}","stargazers_count":9000,
              "pushed_at":"2026-12-26T00:00:00Z","license":{"spdx_id":lic},
              "description":desc,"topics":[]}
        items=[("t",repo("a/nc-desc",desc="free for non-commercial use")),
               ("t",repo("b/nc-lic",lic="CC-BY-NC-4.0")),
               ("t",repo("c/underscore",desc="non_commercial weights")),
               ("t",repo("d/licenseref",lic="LicenseRef-Proprietary")),
               ("t",repo("e/clean"))]
        kept,dropped=dt.filter_candidates(items,set(),set(),today=datetime.date(2026,12,26))
        self.assertEqual([k["name"] for k in kept],["e/clean"])
        self.assertEqual((dropped["bad_keyword"],dropped["unclear_license"]),(3,1))
    def test_source_available_and_trial_funnel_filtered(self):
        # 2026-12-26 planted: BUSL/SSPL/Elastic licenses and research-only/
        # free-trial descriptions all passed as exceptional (5/5 noise)
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import daily_top_tools as dt
        import datetime
        def repo(full,lic="MIT",desc="fast local tool"):
            return {"full_name":full,"name":full.split("/")[1],
              "html_url":f"https://github.com/{full}","stargazers_count":9000,
              "pushed_at":"2026-12-26T00:00:00Z","license":{"spdx_id":lic},
              "description":desc,"topics":[]}
        items=[("t",repo("a/busl",lic="BUSL-1.1")),
               ("t",repo("b/sspl",lic="SSPL-1.0")),
               ("t",repo("c/elastic",lic="Elastic-2.0")),
               ("t",repo("d/research",desc="for research only, personal use only")),
               ("t",repo("e/trial",desc="free trial, subscription required")),
               ("t",repo("f/clean"))]
        kept,dropped=dt.filter_candidates(items,set(),set(),today=datetime.date(2026,12,26))
        self.assertEqual([k["name"] for k in kept],["f/clean"])
        self.assertEqual(dropped["bad_keyword"],5)
    def test_watermark_card_waitlist_proprietary_filtered(self):
        # 2026-12-26 planted: watermarked export, credit-card-required,
        # waitlist/closed-beta and proprietary descriptions all passed
        # as exceptional (4/4 noise); "no watermark" control must pass
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import daily_top_tools as dt
        def repo(full,desc):
            return {"full_name":full,"name":full.split("/")[1],
              "html_url":f"https://github.com/{full}","stargazers_count":9000,
              "pushed_at":"2026-12-26T00:00:00Z","license":{"spdx_id":"MIT"},
              "description":desc,"topics":[]}
        items=[("t",repo("a/wm","free editor, exports include a watermark")),
               ("t",repo("b/card","free editor, credit card required to start")),
               ("t",repo("c/wait","join the waitlist for closed beta access")),
               ("t",repo("d/prop","proprietary editor, all rights reserved")),
               ("t",repo("e/clean","fast local editor, no watermark"))]
        kept,dropped=dt.filter_candidates(items,set(),set())
        self.assertEqual([k["name"] for k in kept],["e/clean"])
        self.assertEqual(dropped["bad_keyword"],4)
    def test_deepfake_clone_female_voice_filtered(self):
        # 2026-12-26 planted: deepfake, voice-clone (singular),
        # faceswap (no space) and female-voice tools passed as
        # exceptional (4/4 noise); owner bans cloned voices/faces and
        # women in image or voice. Clean control must pass.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import daily_top_tools as dt
        def repo(full,desc):
            return {"full_name":full,"name":full.split("/")[1],
              "html_url":f"https://github.com/{full}","stargazers_count":9000,
              "pushed_at":"2026-12-26T00:00:00Z","license":{"spdx_id":"MIT"},
              "description":desc,"topics":[]}
        items=[("t",repo("a/deepfake-studio","create realistic deepfake videos")),
               ("t",repo("b/voice-clone-pro","clone voices from 3 seconds")),
               ("t",repo("c/female-voice-ai","natural female voice generator")),
               ("t",repo("d/faceswapper","fast faceswap for reels")),
               ("t",repo("e/clean","offline Arabic caption timing, no watermark"))]
        kept,dropped=dt.filter_candidates(items,set(),set())
        self.assertEqual([k["name"] for k in kept],["e/clean"])
        self.assertEqual(dropped["bad_keyword"],4)
    def test_personal_academic_eval_upgrade_filtered(self):
        # 2026-12-26 planted: personal/academic/research/evaluation-only
        # and upgrade-to-Pro descriptions passed as exceptional despite
        # MIT SPDX (5/5 noise); clean commercial control must pass
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import daily_top_tools as dt
        def repo(full,desc):
            return {"full_name":full,"name":full.split("/")[1],
              "html_url":f"https://github.com/{full}","stargazers_count":9000,
              "pushed_at":"2026-12-26T00:00:00Z","license":{"spdx_id":"MIT"},
              "description":desc,"topics":[]}
        items=[("t",repo("a/personal","free for personal use, commercial license available")),
               ("t",repo("b/academic","for academic use only")),
               ("t",repo("c/eval","evaluation only build, free download")),
               ("t",repo("d/pro","free editor, upgrade to Pro for export")),
               ("t",repo("e/research","for research purposes only")),
               ("t",repo("f/clean","local editor, no watermark, commercial use allowed"))]
        kept,dropped=dt.filter_candidates(items,set(),set())
        self.assertEqual([k["name"] for k in kept],["f/clean"])
        self.assertEqual(dropped["bad_keyword"],5)
class TashkeelGate(unittest.TestCase):
    def test_pass_and_defects(self):
        # 2026-12-23: undiacritized script = mispronunciation before synthesis
        sys.path.insert(0,os.path.join(ROOT,"templates","arabic-voice"))
        import tashkeel_gate as tg
        self.assertEqual(tg.analyze("هَلْ تَعْلَمُ أَنَّ الْمَاءَ يَغْلِي؟")["verdict"],"PASS")
        bad=tg.analyze("هل تعلم أن الماء يغلي؟")
        self.assertEqual(bad["verdict"],"REJECT"); self.assertEqual(bad["coverage"],0.0)
        self.assertIn("tanween_on_al:1",tg.analyze("هَذَا الْكِتَابٌ جَدِيدٌ")["defects"])
class RetentionExit(unittest.TestCase):
    def test_planted_exit_and_ab(self):
        sys.path.insert(0,os.path.join(ROOT,"templates","audience-analytics"))
        import retention_exit as rx
        def curve(drop):
            pts=[];r=1.0
            for s in range(33):
                if s: r-=0.008+(drop if s==12 else 0)
                pts.append((float(s),r))
            return rx.analyze(pts)
        a,b=curve(0.18),curve(0.06)
        self.assertEqual(a["biggest_step_drop"]["to_s"],12.0)
        self.assertGreater(b["mean_retention"],a["mean_retention"])
        self.assertIsNone(a["warning"])
class SimulateRankCaps(unittest.TestCase):
    def test_rank_never_above_hard_caps(self):
        # 2026-12-25: simulate's inline rank ignored critique score_caps,
        # ranking no-audio 85 / black-hook 70 above clean-with-3-minor 55,
        # so the learner mutated toward hard-defect variants
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import simulate as sim
        def c(defects,caps=None):
            return {"defects":[{"defect":d} for d in defects],
                    "score_caps":[{"cap":x} for x in (caps or [])]}
        clean=sim.rank_score(c(["duration<25s","silence","loudness","dead zone"]))
        self.assertEqual(clean,55)
        self.assertEqual(sim.rank_score(c(["duration<25s","no audio"],[20])),20)
        self.assertEqual(sim.rank_score(c(["duration<25s","black","static"],[20])),20)
        self.assertEqual(sim.rank_score(c(["duration<25s","true peak"],[40])),40)
        self.assertLess(sim.rank_score(c(["duration<25s","no audio"],[20])),clean)
        self.assertEqual(sim.rank_score(c(["duration<25s"])),100)
        self.assertEqual(sim.rank_score(c(["duration<25s"]),1.5),92.5)
class SimulateStabilityCache(unittest.TestCase):
    def test_stable_needs_same_full_variant_and_key_ignores_id(self):
        # 2026-12-25: motion-only stability stopped the learner after 2
        # rounds where scene_change/hook changed every round; the all-good
        # winner was also re-rendered identically each round
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import simulate as sim
        best={"motion":True,"scene_change":False,"hook_delay_s":1.5,"silence_s":1.0}
        moved={"variant":dict(best,scene_change=True,id="r2-0"),"score":65}
        self.assertFalse(sim.is_stable_round(moved,best,70))
        same={"variant":dict(best,id="r2-0"),"score":70}
        self.assertTrue(sim.is_stable_round(same,best,70))
        better={"variant":dict(best,id="r2-0"),"score":75}
        self.assertFalse(sim.is_stable_round(better,best,70))
        self.assertFalse(sim.is_stable_round(same,None,None))
        self.assertEqual(sim.variant_key(dict(best,id="r1-3")),
                         sim.variant_key(dict(best,id="r9-0")))
        self.assertNotEqual(sim.variant_key(best),
                            sim.variant_key(dict(best,motion=False)))
class CritiqueSteppedAnimation(unittest.TestCase):
    def test_stepped_detected_smooth_and_twos_pass(self):
        # 2026-12-25: step_guard existed standalone, critique never called
        # it; planted 6fps-in-30fps scored 55 = smooth twin 55
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        stepped=rc.stepped_from_diffs(([0.0]*4+[10.0])*25,30.0)
        self.assertTrue(stepped["defects"]); self.assertEqual(stepped["effective_fps"],6.0)
        self.assertFalse(rc.stepped_from_diffs([5.0]*180,30.0)["defects"])
        self.assertFalse(rc.stepped_from_diffs(([0.0]+[10.0])*60,30.0)["defects"])
        self.assertFalse(rc.stepped_from_diffs([0.0]*180,30.0)["defects"])
class CritiqueSilentTrackLateVoice(unittest.TestCase):
    def test_silent_track_and_late_voice_capped_clean_passes(self):
        # 2026-12-26: honey-golden-v2 (85) with silent track scored 85 and
        # voice delayed 2s scored 85; loudness None was no defect and
        # leading silence was not distinguished from pauses
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        silent=rc.silence_verdict([(0,25.79)],25.81,True,None)
        self.assertEqual(silent["caps"],[("silent/near-silent audio track",20)])
        late=rc.silence_verdict([(0,2.09),(3.93,4.16)],25.81,True,-14.55)
        self.assertEqual(late["caps"],[("voice starts after 1s",40)])
        clean=rc.silence_verdict([(1.93,2.16),(4.91,5.24)],25.81,True,-14.48)
        self.assertFalse(clean["defects"]); self.assertFalse(clean["caps"])
        self.assertEqual(clean["leading_silence_s"],0.0)
        # no-audio-stream case stays owned by its own cap, not doubled
        self.assertFalse(rc.silence_verdict([],25.81,False,None)["caps"])
        # 2026-12-26: last 3.0s muted (voice ends early, scenes move in
        # silence) scored 85 = clean original; gated loudness ignores
        # the tail. Safe loop tail ~0.4s passes, >1.0s caps at 40.
        tail=rc.silence_verdict([(1.93,2.16),(22.81,25.81)],25.81,True,-14.54)
        self.assertEqual(tail["caps"],[("trailing silence over 1s",40)])
        self.assertEqual(tail["trailing_silence_s"],3.0)
        safe=rc.silence_verdict([(25.41,25.81)],25.81,True,-14.48)
        self.assertFalse(safe["defects"]); self.assertFalse(safe["caps"])
        # late voice + dead tail: both defects, neither masks the other
        both=rc.silence_verdict([(0,2.09),(22.81,25.81)],25.81,True,-14.54)
        self.assertEqual(len(both["caps"]),2)
class SimulateRetryBookkeeping(unittest.TestCase):
    def test_corrected_retry_maps_back_without_crash_or_false_credit(self):
        # 2026-12-26: planted silence_s=-1 failed render, misuse-retry
        # rendered corrected silence_s=0 scoring 100, but main keyed seen
        # by the corrected variant and KeyError'd on the requested key
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import simulate as sim
        bad={"motion":True,"scene_change":True,"hook_delay_s":0,
             "silence_s":-1,"id":"r1-0"}
        fixed=dict(bad,silence_s=0)
        fresh=[{"variant":fixed,"requested_variant":bad,"score":100,
                "retry_after_failure":"planted"}]
        seen={}
        results=sim.collect_results([bad],fresh,seen)
        self.assertEqual(results[0]["variant"]["silence_s"],0)
        self.assertEqual(results[0]["requested_variant"]["silence_s"],-1)
        self.assertFalse(results[0]["cached"])
        self.assertIn(sim.variant_key(fixed),seen)
        # cached path: same requested variant next round, no re-render
        again=sim.collect_results([dict(fixed,id="r2-0")],[],seen)
        self.assertTrue(again[0]["cached"]); self.assertEqual(again[0]["score"],100)
class CritiqueRepeatedShot(unittest.TestCase):
    def test_repeated_shot_capped_clean_and_static_pass(self):
        # 2026-12-26: honey-golden-v2 (85) with 12-17s replaced by a
        # copy of its own 2-7s scored 85 = clean; every cut counted
        # as a semantic change. Planted run: 10 samples distance 0;
        # clean longest matching run <3 samples.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        seg=[(1<<i)-1 for i in range(4,14)]  # varying hashes
        hashes=seg+[((1<<i)-1) for i in range(20,30)]+seg
        means=[100.0]*len(hashes)
        v=rc.repeated_shot_verdict(hashes,means)
        self.assertEqual(v["caps"],[("repeated shot",40)])
        self.assertEqual(v["repeats"][0]["length_s"],5.0)
        self.assertFalse(rc.repeated_shot_verdict(seg,means[:len(seg)])["defects"])
        # static scene matching itself: freeze/dead-zone own it
        static=[12345]*40
        self.assertFalse(rc.repeated_shot_verdict(static,[100.0]*40)["defects"])
class CritiqueFormatVerdict(unittest.TestCase):
    def test_lowres_and_lowfps_capped_spec_passes(self):
        # 2026-12-26: honey-golden-v2 at 360x640 and at 12fps both
        # scored 85 = the 1080x1920/30 original; probe read the
        # format but only verticality was judged.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        self.assertEqual(rc.format_verdict(360,640,30)["caps"],[("low resolution",40)])
        self.assertEqual(rc.format_verdict(1080,1920,12)["caps"],[("low frame rate",40)])
        self.assertFalse(rc.format_verdict(1080,1920,30)["defects"])
        self.assertFalse(rc.format_verdict(720,1280,24)["defects"])
        # 2026-12-26: 3:4 vertical 1080x1440 cleared the res floor
        # and verticality, passing uncapped; feed letterboxes it.
        self.assertEqual(rc.format_verdict(1080,1440,30)["caps"],[("aspect ratio",40)])
        self.assertEqual(rc.format_verdict(1080,1350,30)["caps"],[("aspect ratio",40)])
        self.assertFalse(rc.format_verdict(1080,1900,30)["defects"])  # within 3%
        # landscape: no aspect cap (not-vertical owns it); low-res
        # floor still fires on height<1280 as before
        self.assertEqual(rc.format_verdict(1920,1080,30)["caps"],[("low resolution",40)])
class CritiqueBlackSegment(unittest.TestCase):
    def test_black_segment_capped_clean_and_opening_pass(self):
        # 2026-12-26: 3.0s black spliced at 10s into honey-golden-v2
        # (85) scored 65 uncapped (generic freeze only); mid-Reel
        # black run >=2s caps at 40, opening black stays first-frame's.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        v=rc.black_segment_verdict([100.0]*20+[0.0]*6+[100.0]*20)
        self.assertEqual(v["caps"],[("black segment",40)])
        self.assertEqual(v["segments"][0]["from_s"],10.0)
        self.assertEqual(v["segments"][0]["length_s"],3.0)
        self.assertFalse(rc.black_segment_verdict([100.0]*40)["defects"])
        self.assertFalse(rc.black_segment_verdict([0.0]*6+[100.0]*20)["defects"])
        # brief 1s fade-through-black passes
        self.assertFalse(rc.black_segment_verdict([100.0]*10+[0.0]*2+[100.0]*10)["defects"])
class CritiqueWhiteSegment(unittest.TestCase):
    def test_white_segment_capped_clean_and_opening_pass(self):
        # 2026-12-26: 3.0s white spliced at 10s into honey-golden-v2
        # (85) scored 65 uncapped (generic freeze only); mid-Reel
        # white run >=2s caps at 40, opening white stays uniform's.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        v=rc.white_segment_verdict([100.0]*20+[255.0]*6+[100.0]*20)
        self.assertEqual(v["caps"],[("white segment",40)])
        self.assertEqual(v["segments"][0]["from_s"],10.0)
        self.assertEqual(v["segments"][0]["length_s"],3.0)
        self.assertFalse(rc.white_segment_verdict([100.0]*40)["defects"])
        self.assertFalse(rc.white_segment_verdict([255.0]*6+[100.0]*20)["defects"])
        # brief 1s fade-through-white passes; bright scene 240 passes
        self.assertFalse(rc.white_segment_verdict([100.0]*10+[255.0]*2+[100.0]*10)["defects"])
        self.assertFalse(rc.white_segment_verdict([240.0]*20)["defects"])
class CritiqueFreezeSegment(unittest.TestCase):
    def test_frozen_segment_capped_clean_opening_and_brief_pass(self):
        # 2026-12-26: 3.0s held textured frame at 10s in
        # honey-golden-v2 (85) scored 65 uncapped (generic freeze
        # only); mid-Reel freeze >=2s caps at 40, opening freeze
        # stays freeze-from-0's, brief hold passes.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        v=rc.freeze_segment_verdict([(10.0,3.0)])
        self.assertEqual(v["caps"],[("frozen segment",40)])
        self.assertEqual(v["segments"][0]["from_s"],10.0)
        self.assertFalse(rc.freeze_segment_verdict([])["defects"])
        self.assertFalse(rc.freeze_segment_verdict([(0.0,3.0)])["defects"])
        self.assertFalse(rc.freeze_segment_verdict([(10.0,1.8)])["defects"])
class CritiqueLoudnessFarOff(unittest.TestCase):
    def test_far_off_loudness_capped_near_and_none_pass(self):
        # 2026-12-26: honey-golden-v2 at -16dB (-30.54 LUFS) scored 70
        # uncapped; deviation >6 LU from -14 caps at 40, small
        # deviation stays a plain defect, None stays no-audio's cap.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        v=rc.loudness_verdict(-30.54)
        self.assertEqual(v["caps"],[("loudness far from -14 LUFS",40)])
        self.assertEqual(rc.loudness_verdict(-6)["caps"],[("loudness far from -14 LUFS",40)])
        self.assertFalse(rc.loudness_verdict(-14.5)["defects"])
        self.assertTrue(rc.loudness_verdict(-17)["defects"])
        self.assertFalse(rc.loudness_verdict(-17)["caps"])
        self.assertFalse(rc.loudness_verdict(None)["defects"])
class CritiqueStreamDuration(unittest.TestCase):
    def test_truncated_audio_capped_aligned_and_unknown_pass(self):
        # 2026-12-26: honey-golden-v2 (85) with audio truncated at
        # 20.0s of 25.8s scored 85 = clean (no trailing-silence
        # segment exists when the stream simply ends); a stream
        # ending >1s before the other caps at 40.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        v=rc.stream_duration_verdict(25.8,20.0,True)
        self.assertEqual(v["caps"],[("audio stream shorter than video",40)])
        self.assertEqual(rc.stream_duration_verdict(25.8,27.5,True)["caps"],
                         [("audio stream longer than video",40)])
        self.assertFalse(rc.stream_duration_verdict(25.8,25.81,True)["defects"])
        self.assertFalse(rc.stream_duration_verdict(25.8,None,True)["defects"])
        self.assertFalse(rc.stream_duration_verdict(25.8,20.0,False)["defects"])
class CritiqueDeadChannel(unittest.TestCase):
    def test_dead_and_out_of_phase_capped_mono_balanced_pass(self):
        # 2026-12-26: honey-golden-v2 (85) re-muxed left-only stereo
        # scored 85 = clean at -14.5 LUFS (every audio check hears the
        # live channel); dead channel and inverted phase cap at 40,
        # mono and balanced stereo pass.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        v=rc.channel_verdict([-14.69,None],None,2)
        self.assertEqual(v["caps"],[("dead audio channel",40)])
        self.assertEqual(rc.channel_verdict([-14.72,-14.72],-1.0,2)["caps"],
                         [("audio out of phase",40)])
        self.assertFalse(rc.channel_verdict([-15.0,-16.5],0.9,2)["defects"])
        self.assertFalse(rc.channel_verdict([],None,1)["defects"])
        self.assertFalse(rc.channel_verdict([None,None],None,2)["defects"])

class CritiqueAvSync(unittest.TestCase):
    def test_offset_capped_priming_and_equal_shift_pass(self):
        # 2026-12-26: honey-golden-v2 (85) re-muxed audio start +0.589s
        # scored 85 = clean; |offset|>0.25s caps at 40, AAC priming
        # (~0.023s), equal shift of both streams and unknown pass.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        v=rc.av_sync_verdict(0.0,0.589,True)
        self.assertEqual(v["caps"],[("audio/video out of sync",40)])
        self.assertEqual(rc.av_sync_verdict(0.0,-0.4,True)["caps"],
                         [("audio/video out of sync",40)])
        self.assertFalse(rc.av_sync_verdict(0.0,0.023,True)["defects"])
        self.assertFalse(rc.av_sync_verdict(0.5,0.5,True)["defects"])
        self.assertFalse(rc.av_sync_verdict(None,0.6,True)["defects"])
        self.assertFalse(rc.av_sync_verdict(0.0,0.6,False)["defects"])


class CritiqueSampleRate(unittest.TestCase):
    def test_telephone_capped_kokoro_native_passes(self):
        # 2026-12-26: honey-golden-v2 (85) at 8kHz scored 85 = clean;
        # <22050 caps at 40, Kokoro-native 24kHz and unknown pass.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        self.assertEqual(rc.sample_rate_verdict(8000,True)["caps"],
                         [("low audio sample rate",40)])
        self.assertEqual(rc.sample_rate_verdict(16000,True)["caps"],
                         [("low audio sample rate",40)])
        self.assertFalse(rc.sample_rate_verdict(24000,True)["defects"])
        self.assertFalse(rc.sample_rate_verdict(48000,True)["defects"])
        self.assertFalse(rc.sample_rate_verdict(None,True)["defects"])
        self.assertFalse(rc.sample_rate_verdict(8000,False)["defects"])

class CritiqueBlurVerdict(unittest.TestCase):
    def test_crf45_capped_sharp_honey_passes(self):
        # 2026-12-27: honey v2 CRF45 (0.26Mbps) scored 85 = clean 3.28Mbps;
        # blurdetect median 7.97/88%>7 vs clean 5.65/10%, v6 5.52/0%.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        self.assertEqual(rc.blur_verdict([7.97]*88+[6.0]*12)["caps"],
                         [("soft/over-compressed frames",40)])
        self.assertFalse(rc.blur_verdict([5.65]*90+[8.0]*10)["defects"])
        self.assertFalse(rc.blur_verdict([5.52]*55)["defects"])
        self.assertFalse(rc.blur_verdict([])["defects"])
        self.assertFalse(rc.blur_verdict([float("nan")]*5)["defects"])

class CritiqueSaturationVerdict(unittest.TestCase):
    def test_monochrome_capped_colour_honey_passes(self):
        # 2026-12-27: honey-golden-v2 hue=s=0 keeps luma identical;
        # SATAVG median 0.0 planted vs 33.4 clean v2, 24.1 v6, 19.4 v7.
        sys.path.insert(0,os.path.join(ROOT,"scripts")); import reels_critique as rc
        self.assertEqual(rc.saturation_verdict([0.0]*52)["caps"],
                         [("monochrome/desaturated frames",40)])
        self.assertEqual(rc.saturation_verdict([2.9]*10)["caps"],
                         [("monochrome/desaturated frames",40)])
        self.assertFalse(rc.saturation_verdict([33.42]*52)["defects"])
        self.assertFalse(rc.saturation_verdict([19.44]*55)["defects"])
        self.assertFalse(rc.saturation_verdict([3.0]*10)["defects"])
        self.assertFalse(rc.saturation_verdict([])["defects"])
        self.assertFalse(rc.saturation_verdict([float("nan")]*5)["defects"])
