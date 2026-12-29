import unittest
from unittest.mock import patch
from analyze_reel_profile import analyze
class ProfileTests(unittest.TestCase):
    @patch("analyze_reel_profile.motion_series", return_value=[2.0]*20)
    @patch("analyze_reel_profile.probe", return_value={"duration_s":10.5,"width":1080,"height":1920,"has_audio":True})
    def test_language_duration_is_not_cultural_duration(self, p, m):
        self.assertIn("duration_below_25s", analyze("unused")["red_lines"])
        self.assertNotIn("duration_below_25s", analyze("unused", profile="language")["red_lines"])
        self.assertEqual(analyze("unused", profile="language")["min_duration_s"],10)
    @patch("analyze_reel_profile.motion_series", return_value=[2.0]*16)
    @patch("analyze_reel_profile.probe", return_value={"duration_s":8.0,"width":1080,"height":1920,"has_audio":True})
    def test_language_short(self, p, m):
        self.assertIn("duration_below_10s", analyze("unused", profile="language")["red_lines"])
    @patch("analyze_reel_profile.motion_series", return_value=[35.0, 2.0, 2.0])
    @patch("analyze_reel_profile.probe", return_value={"duration_s":30,"width":1080,"height":1920,"has_audio":True})
    def test_large_delta_is_candidate_not_known_cut(self, p, m):
        z=analyze("unused")
        self.assertEqual(z["large_frame_changes_at_s"],[0.0])
        self.assertIn("actual_cut_count", z["unknowns"])
