"""Webcam MVP. Requires opencv-python. Frames stay on this computer."""
import argparse,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parents[1]/"src"))
from halal_gaze_xr import Box, cover_faces

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--mode",choices=["pixelate","solid"],default="pixelate"); ap.add_argument("--camera",type=int,default=0); args=ap.parse_args()
    try: import cv2
    except ImportError: raise SystemExit("Install: pip install opencv-python")
    cascade=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
    cap=cv2.VideoCapture(args.camera)
    if not cap.isOpened(): raise SystemExit("camera not available")
    while True:
        ok,frame=cap.read()
        if not ok: break
        gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        faces=cascade.detectMultiScale(gray,1.1,5,minSize=(40,40))
        boxes=[Box(int(x),int(y),int(w),int(h)) for x,y,w,h in faces]
        # Fail closed only in strict mode would cover whole screen; default keeps usability.
        shown=cover_faces(frame,boxes,mode=args.mode)
        cv2.putText(shown,f"Halal Gaze XR faces:{len(boxes)} q quit",(10,30),cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,255,0),2)
        cv2.imshow("Halal Gaze XR",shown)
        if cv2.waitKey(1)&0xFF==ord("q"): break
    cap.release(); cv2.destroyAllWindows()
if __name__=="__main__": main()
