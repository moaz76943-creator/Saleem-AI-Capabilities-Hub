import unittest,numpy as np
from PIL import Image,ImageDraw
from motion_residual import compare
class MotionTests(unittest.TestCase):
    def setUp(self):
        rng=np.random.default_rng(4)
        self.a=np.uint8(rng.normal(130,30,(128,72)).clip(0,255))
    def test_identical(self):
        x=compare(self.a,self.a);self.assertTrue(x['low_change_candidate'])
    def test_global_pan_corrects(self):
        b=Image.fromarray(self.a).transform((72,128),Image.Transform.AFFINE,(1,0,3,0,1,1),resample=Image.Resampling.BILINEAR)
        x=compare(self.a,np.asarray(b))
        self.assertTrue(x['camera_or_global_motion_candidate'])
        self.assertLess(x['global_corrected_mad'],0.1)
    def test_foreground_changes_persist(self):
        a=Image.fromarray(self.a.copy());b=a.copy()
        ImageDraw.Draw(a).rectangle((16,45,33,73),fill=15)
        ImageDraw.Draw(b).rectangle((35,75,52,103),fill=15)
        x=compare(np.asarray(a),np.asarray(b));self.assertGreater(x['global_corrected_mad'],3)
        self.assertFalse(x['camera_or_global_motion_candidate'])
