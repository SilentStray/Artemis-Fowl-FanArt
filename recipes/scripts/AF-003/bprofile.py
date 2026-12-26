import cv2,numpy as np
I=cv2.imread("jobs/v1-side-l-1/01.png"); f=I.astype(np.float32)
# outline of forehead to nose bridge, measured on a zoom; everything left of it becomes background
z=[(20,90),(66,170),(72,205),(76,232),(83,258),(92,282),(99,303),(98,322),(20,325)]
p=np.array([(190+x/1.7,180+y/1.7) for x,y in z],np.float32); m=np.zeros(I.shape[:2],np.uint8); cv2.fillPoly(m,[np.round(p*16).astype(np.int32)],255,cv2.LINE_AA,4)
bg=np.stack([np.interp(np.arange(I.shape[0]),np.arange(I.shape[0]),cv2.GaussianBlur(f[:,170:200].mean(1)[:,None],(1,41),0)[:,0,c] if 0 else cv2.blur(f[:,170:200].mean(1).reshape(-1,1,3),(1,31))[:,0,c]) for c in range(3)],-1)[:,None]
a=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),.7)[...,None]; rng=np.random.default_rng(7); O=f*(1-a)+(bg+rng.normal(0,.8,f.shape))*a; O=np.clip(O,0,255).round().astype(np.uint8)
cv2.imwrite("references/side-left-v1.png",O); cv2.imwrite("references/side-right-v1.png",O[:,::-1])
cv2.imwrite("trial/prof2.jpg",np.hstack([cv2.resize(x[230:420,170:360],None,fx=5,fy=5,interpolation=cv2.INTER_CUBIC) for x in(I,O)]))
