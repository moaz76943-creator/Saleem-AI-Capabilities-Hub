"""Regression tests for scripts/search_capabilities.py (FTS5 + legacy).

Run: python3 -m unittest tests.test_search_capabilities -v
  or: python3 tests/test_search_capabilities.py
Core regression: whole-token word boundary — "voice" must never return
invoiceplane/lago (substring bug), in either engine, on the real registry
and on synthetic entries.
"""
import os, sys, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import search_capabilities as sc

CAPS = sc.load_caps()
IDS = {c["id"] for c in CAPS}


def ids(query, **kw):
    return [c["id"] for c in sc.search(CAPS, query, **kw)]


def fake(id_, name, desc, **kw):
    c = {"id": id_, "name": name, "description": desc, "category": "",
         "domains": [], "domain_notes": {}, "type": "Tool",
         "current_status": "TESTED", "quality_score": 50,
         "license": "MIT", "cost_classification": "FREE",
         "evidence_level": "TESTED", "official_url": "x",
         "known_limitations": []}
    c.update(kw)
    return c


class WordBoundaryRealRegistry(unittest.TestCase):
    def test_01_voice_excludes_invoice_family(self):
        for engine in ("fts5", "legacy"):
            got = ids("voice", engine=engine)
            self.assertTrue(got, engine)
            for bad in ("invoiceplane", "lago", "btcpay-server"):
                if bad in IDS:
                    self.assertNotIn(bad, got, f"{engine}: voice -> {bad}")

    def test_02_invoice_is_whole_token_only(self):
        # Registry has invoicing/invoiceplane, no whole token "invoice".
        self.assertEqual(ids("invoice"), [])
        self.assertNotIn("invoiceplane", ids("invoice"))

    def test_03_prefix_is_opt_in(self):
        got = ids("invoic", prefix=True)
        for want in ("invoiceplane", "lago", "btcpay-server"):
            if want in IDS:
                self.assertIn(want, got)
        self.assertEqual(ids("invoic"), [])  # default stays strict

    def test_04_tts(self):
        got = ids("tts")
        self.assertGreaterEqual(len(got), 10)
        self.assertIn("edge-tts", got)

    def test_05_video(self):
        got = ids("video")
        self.assertGreaterEqual(len(got), 50)
        self.assertIn("ffmpeg", got)

    def test_06_arabic_english_word(self):
        got = ids("arabic")
        self.assertGreaterEqual(len(got), 20)
        self.assertIn("camel-tools", got)

    def test_07_arabic_script_sawt(self):
        got = ids("صوت")
        self.assertTrue(got)
        self.assertIn("ffmpeg", got)

    def test_08_arabic_diacritics_ignored(self):
        self.assertEqual(set(ids("صَوْت")), set(ids("صوت")))

    def test_09_arabic_script_arabi(self):
        self.assertGreaterEqual(len(ids("عربي")), 15)

    def test_10_multi_token_and(self):
        got = ids("voice cloning")
        self.assertTrue(got)
        self.assertLess(len(got), len(ids("voice")))
        for c in sc.search(CAPS, "voice cloning"):
            self.assertTrue({"voice", "cloning"} <= sc.cap_tokens(c))

    def test_11_text_to_speech(self):
        got = ids("text to speech")
        self.assertIn("edge-tts", got)
        self.assertIn("espeak-ng", got)

    def test_12_exact_id_ranked_first(self):
        self.assertEqual(ids("ffmpeg")[0], "ffmpeg")

    def test_13_case_insensitive(self):
        self.assertEqual(set(ids("VOICE")), set(ids("voice")))

    def test_14_empty_and_punctuation_query_match_all(self):
        self.assertEqual(len(ids("")), len(CAPS))
        self.assertEqual(len(ids("!!!")), len(CAPS))


class EngineParity(unittest.TestCase):
    QUERIES = ["voice", "tts", "video", "arabic", "reels", "ffmpeg",
               "music", "invoice", "voice cloning", "text to speech",
               "صوت", "عربي", "hook", "german", "billing", "mcp",
               "python", "ai", "c++", "3d", "العربي", "الصوت"]

    def test_15_fts5_legacy_same_result_sets(self):
        for q in self.QUERIES:
            self.assertEqual(set(ids(q)), set(ids(q, engine="legacy")), q)


class HardFilters(unittest.TestCase):
    def test_16_domain_filter(self):
        got = sc.search(CAPS, "voice", domain="reels")
        self.assertTrue(all("reels" in c["domains"] for c in got))
        self.assertLessEqual(len(got), len(ids("voice")))

    def test_17_type_and_status_filters(self):
        got = sc.search(CAPS, "video", type_="tool", status="TESTED")
        self.assertTrue(got)
        self.assertTrue(all(c["type"] == "Tool" and
                            c["current_status"] == "TESTED" for c in got))

    def test_18_min_score_excludes_unscored(self):
        got = sc.search(CAPS, "video", min_score=80)
        self.assertTrue(got)
        self.assertTrue(all(c["quality_score"] is not None and
                            c["quality_score"] >= 80 for c in got))

    def test_19_limit(self):
        self.assertEqual(len(sc.search(CAPS, "video", limit=5)), 5)


class Synthetic(unittest.TestCase):
    SYN = [fake("invoiceplane", "InvoicePlane", "self-hosted invoicing app"),
           fake("lago", "Lago", "usage billing and invoicing"),
           fake("my-voice", "My Voice", "voice cloning café صَوْت"),
           fake("text_to_speech", "TTS", "synthesis engine")]

    def sids(self, q, **kw):
        return [c["id"] for c in sc.search(self.SYN, q, **kw)]

    def test_20_synthetic_voice_boundary(self):
        self.assertEqual(self.sids("voice"), ["my-voice"])
        self.assertEqual(self.sids("voice", engine="legacy"), ["my-voice"])
        self.assertEqual(self.sids("invoicing"), ["invoiceplane", "lago"]
                         if self.sids("invoicing")[0] == "invoiceplane"
                         else ["lago", "invoiceplane"])

    def test_21_synthetic_accent_and_arabic_fold(self):
        self.assertEqual(self.sids("cafe"), ["my-voice"])
        self.assertEqual(self.sids("صوت"), ["my-voice"])

    def test_22_synthetic_underscore_token(self):
        self.assertEqual(self.sids("text_to_speech"), ["text_to_speech"])
        self.assertEqual(self.sids("text"), [])  # whole-token only


if __name__ == "__main__":
    unittest.main(verbosity=2)
