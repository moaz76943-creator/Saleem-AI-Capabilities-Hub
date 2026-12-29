import subprocess,unittest
from unittest.mock import patch
from renderer_readiness import probe_version
class ReadinessTests(unittest.TestCase):
    @patch("renderer_readiness.shutil.which",return_value=None)
    def test_missing(self,p):
        self.assertEqual(probe_version("browser")["status"],"NOT_FOUND")
    @patch("renderer_readiness.shutil.which",return_value="/synthetic/wrapper")
    @patch("renderer_readiness.subprocess.run",return_value=subprocess.CompletedProcess(["wrapper"],127,"","executable missing"))
    def test_broken_wrapper(self,p,q):
        self.assertEqual(probe_version("wrapper")["status"],"BROKEN")
    @patch("renderer_readiness.shutil.which",return_value="/synthetic/tool")
    @patch("renderer_readiness.subprocess.run",return_value=subprocess.CompletedProcess(["tool"],0,"Tool 1.2.3",""))
    def test_version_ok_not_render_assertion(self,p,q):
        self.assertEqual(probe_version("tool")["status"],"VERSION_COMMAND_OK")
