"""Shrink the nose of K smoothly toward its bridge. python trial/nose.py cx cy rx ry"""
import cv2,numpy as np,sys
a=cv2.imread("jobs/m1-2-1/01.png"); h,w=a.shape[:2]; cx,cy,rx,ry=map(float,sys.argv[1:5]); y,x=np.mgrid[0:h,0:w].astype(np.float32); r=np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2); k=np.where(r<1,(1-r**2)**2,0).astype(np.float32); out=[a]
for n,s in(("t1",.22),("t2",.36),("t3",.5)):
    z=1+s*k; m=cv2.remap(a,cx+(x-cx)*z,cy+(y-cy)*z,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE); g=1+.35*s*k[...,None]; b=cv2.GaussianBlur(m,(0,0),1.2); m=np.clip(b+(m.astype(np.float32)-b)*g,0,255).astype(np.uint8); m[k==0]=a[k==0]; cv2.imwrite(f"trial/nose-{n}.png",m); out.append(m)
cv2.imwrite("trial/nose.jpg",np.hstack([o[330:960,300:900] for o in out]))
