import tempfile, wave, unittest
from pathlib import Path
import numpy as np
from audio_cut_clearance import inspect
class Tests(unittest.TestCase):
 def test_quiet_gap_and_continuous_sound(self):
  r=16000;t=np.arange(2*r)/r
  a=(np.sin(2*np.pi*220*t)*10000).astype('<i2')
  a[int(.7*r):int(1.15*r)]=0
  with tempfile.TemporaryDirectory() as tmp:
   p=Path(tmp)/"synthetic.wav"
   with wave.open(str(p),"wb") as f:
    f.setparams((1,2,r,0,"NONE","not compressed"))
    f.writeframes(a.tobytes())
   result=inspect(p,[.5,1,2.5])['cuts']
   self.assertFalse(result[0]['energy_gate'])
   self.assertTrue(result[1]['energy_gate'])
   self.assertEqual(result[1]['quiet_before_ms'],300)
   self.assertEqual(result[1]['quiet_after_ms'],150)
   self.assertEqual(result[1]['word_clearance'],"UNKNOWN")
   self.assertEqual(result[2]['status'],"outside_audio")
if __name__=='__main__':unittest.main()
