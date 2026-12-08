import sys,unittest
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).parents[1]/"src"))
from halal_gaze_xr import Box,cover_faces,expand_box
class T(unittest.TestCase):
 def test_pixelate_changes_only_expanded_region(self):
  f=np.random.default_rng(1).integers(0,255,(100,100,3),dtype=np.uint8); o=cover_faces(f,[Box(40,40,20,20)],margin=0)
  self.assertTrue((o[40:60,40:60]!=f[40:60,40:60]).any()); self.assertTrue((o[:10,:10]==f[:10,:10]).all())
 def test_solid_and_clamp(self):
  f=np.ones((50,50,3),dtype=np.uint8)*200; o=cover_faces(f,[Box(-5,-5,20,20)],mode="solid")
  self.assertEqual(int(o[0,0,0]),0); b=expand_box(Box(45,45,20,20),50,50); self.assertLessEqual(b.x+b.w,50)
 def test_fail_closed(self):
  f=np.ones((20,20,3),dtype=np.uint8)*200; o=cover_faces(f,[],mode="solid",fail_closed=True); self.assertTrue((o==0).all())
 def test_bad_mode(self):
  with self.assertRaises(ValueError): cover_faces(np.zeros((10,10,3),dtype=np.uint8),[Box(1,1,2,2)],mode="x")
if __name__=="__main__": unittest.main()
