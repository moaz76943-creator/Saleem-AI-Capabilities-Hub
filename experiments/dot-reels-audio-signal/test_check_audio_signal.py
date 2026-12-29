"""Synthetic regression cases only; no private assets or recordings."""
import math
import shutil
import struct
import subprocess
import tempfile
import unittest
import wave
from pathlib import Path
from check_audio_signal import inspect

@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg required")
class Tests(unittest.TestCase):
    def _wave(self, tone):
        p = Path(self.temp.name) / ("signal.wav" if tone else "silent.wav")
        with wave.open(str(p), "wb") as w:
            w.setparams((1, 2, 16000, 0, "NONE", "not compressed"))
            w.writeframes(b"".join(struct.pack("<h", int(10000*math.sin(2*math.pi*440*i/16000)) if tone and 4000<=i<12000 else 0) for i in range(16000)))
        return p
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
    def test_silence(self):
        x = inspect(self._wave(False))
        self.assertEqual(x["status"], "SILENT_AUDIO")
        self.assertFalse(x["speech_verified"])
    def test_tone_not_narration(self):
        x = inspect(self._wave(True))
        self.assertEqual(x["status"], "SIGNAL_PRESENT_REVIEW")
        self.assertFalse(x["speech_verified"])
        self.assertEqual(x["pronunciation"], "UNKNOWN")
    def test_missing_stream(self):
        p = Path(self.temp.name) / "silent-video.mp4"
        subprocess.run(["ffmpeg","-v","error","-f","lavfi","-i","color=s=64x64:d=1","-an","-c:v","libx264",str(p)], check=True)
        self.assertEqual(inspect(p)["status"], "MISSING_AUDIO")
