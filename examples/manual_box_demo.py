import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path(__file__).parents[1]/"src"))
from halal_gaze_xr import Box, cover_faces
frame=np.tile(np.arange(160,dtype=np.uint8),(120,1))
frame=np.dstack([frame,frame.T[:120,:160] if False else frame,255-frame])
out=cover_faces(frame,[Box(55,35,50,50)])
print("covered",out.shape,"changed",bool((out!=frame).any()))
