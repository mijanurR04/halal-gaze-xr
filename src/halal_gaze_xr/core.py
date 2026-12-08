"""On-device covering core. No recognition, no identity, no network."""
from dataclasses import dataclass
import numpy as np

@dataclass(frozen=True)
class Box:
    x:int; y:int; w:int; h:int; score:float=1.0

def expand_box(box, width, height, margin=0.35):
    mx=int(box.w*margin); my=int(box.h*margin)
    x=max(0,box.x-mx); y=max(0,box.y-my)
    x2=min(width,box.x+box.w+mx); y2=min(height,box.y+box.h+my)
    return Box(x,y,max(0,x2-x),max(0,y2-y),box.score)

def _pixelate(region, blocks=12):
    h,w=region.shape[:2]
    if h==0 or w==0: return region
    small_h=max(1,min(blocks,h)); small_w=max(1,min(blocks,w))
    ys=(np.linspace(0,h,small_h+1)).astype(int); xs=(np.linspace(0,w,small_w+1)).astype(int)
    out=np.empty_like(region)
    for i in range(small_h):
        for j in range(small_w):
            patch=region[ys[i]:ys[i+1],xs[j]:xs[j+1]]
            if patch.size: out[ys[i]:ys[i+1],xs[j]:xs[j+1]]=patch.mean(axis=(0,1),keepdims=True)
    return out

def cover_faces(frame, boxes, mode="pixelate", margin=0.35, fail_closed=False):
    """Return a covered copy. If detector failed and fail_closed, cover whole frame."""
    if frame is None or frame.size==0: raise ValueError("empty frame")
    out=np.array(frame,copy=True)
    height,width=out.shape[:2]
    if fail_closed and not boxes:
        boxes=[Box(0,0,width,height)]
    for raw in boxes:
        b=expand_box(raw,width,height,margin)
        if b.w==0 or b.h==0: continue
        region=out[b.y:b.y+b.h,b.x:b.x+b.w]
        if mode=="solid": out[b.y:b.y+b.h,b.x:b.x+b.w]=0
        elif mode=="pixelate": out[b.y:b.y+b.h,b.x:b.x+b.w]=_pixelate(region)
        else: raise ValueError("mode must be pixelate or solid")
    return out
