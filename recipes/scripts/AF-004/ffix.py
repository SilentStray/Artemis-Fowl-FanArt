"""Pixel fixes for the face sheet: far eyebrow and lashes off the side view; hair over a skin patch in the front view."""
import cv2,numpy as np
I=cv2.imread("jobs/v3-side-l-1/01.png"); f=I.astype(np.float32); h,w=f.shape[:2]
z=[(120,268),(224,262),(217,283),(214,303),(215,330),(220,362),(226,400),(220,430),(204,455),(182,478),(120,478)]; p=np.array([(170+x/1.9333,220+y/1.9355) for x,y in z],np.float32); m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.round(p*16).astype(np.int32)],255,cv2.LINE_AA,4)
bg=cv2.blur(f[:,190:225].mean(1).reshape(-1,1,3),(1,31)); a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),.7)[...,None]; rng=np.random.default_rng(7); O=np.clip(f*(1-a)+(bg+rng.normal(0,.8,f.shape))*a,0,255).round().astype(np.uint8)
cv2.imwrite("references/side-left-v1.png",O); cv2.imwrite("references/side-right-v1.png",O[:,::-1])
F=cv2.imread("jobs/v3-front-2/01.png"); g=F.astype(np.float32); m=np.zeros((h,w),np.float32); cv2.ellipse(m,(307,563),(17,46),0,0,360,1.,-1,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),4)[...,None]; s=np.roll(g,(-60,30),(0,1)); G=np.clip(g*(1-m)+s*m,0,255).astype(np.uint8); cv2.imwrite("references/front-v1.png",G)
L=cv2.imread("references/locked-face-v3.png"); cv2.imwrite("references/three-quarter-mirrored-v1.png",L[:,::-1])
c=lambda x,x0,y0,s:cv2.resize(x[y0:y0+s,x0:x0+s],(640,640),interpolation=cv2.INTER_CUBIC)
cv2.imwrite("trial/ff.jpg",np.hstack([c(O,170,300,220),c(F,220,470,200),c(G,220,470,200)]))
