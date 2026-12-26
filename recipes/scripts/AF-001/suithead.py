"""Puts the approved head (pixels above the collar) back on each new suit picture, after aligning it, and builds a comparison."""
import cv2,numpy as np
O=cv2.imread("jobs/v4-body-front/01.png"); P=[("1","as-1-1"),("2","as-2-2"),("3","as-3-1"),("4","as-4-2")]; R=[]
hx=slice(400,620); hy=slice(120,335)
for k,j in P:
    a=cv2.imread(f"jobs/{j}/01.png"); r=cv2.matchTemplate(a[100:380,370:650],O[125:330,405:610],cv2.TM_CCOEFF_NORMED); _,s,_,l=cv2.minMaxLoc(r); dx,dy=370+l[0]-405,100+l[1]-125
    o=cv2.warpAffine(O,np.float32([[1,0,dx],[0,1,dy]]),(a.shape[1],a.shape[0]),borderMode=cv2.BORDER_REPLICATE)
    d0=cv2.absdiff(o[140:320,430:590],a[140:320,430:590]).mean()
    bg=lambda i:np.median(i[140:330,300:380].reshape(-1,3),0)
    ra=bg(o)/bg(a); a=np.clip(a.astype(np.float32)*ra,0,255)
    m=np.zeros(a.shape[:2],np.float32); cv2.ellipse(m,(512+dx,232+dy),(100,110),0,0,360,1,-1); m[338+dy:]=0; m=cv2.GaussianBlur(m,(0,0),4)[...,None]
    c=o.astype(np.float32); out=np.clip(a*(1-m)+c*m,0,255).astype(np.uint8); cv2.imwrite(f"trial/suit-{k}.png",out); R.append(out); print(k,"match",round(s,4),"shift",dx,dy,"head diff",round(float(d0),2),"backdrop",bg(a).round(),bg(o).round())
W=[]
for (k,_),i in zip(P,R):
    t=cv2.resize(i[110:900,290:740],(675,1185),interpolation=cv2.INTER_CUBIC); f=cv2.resize(i[1500:1660,330:690],(675,300),interpolation=cv2.INTER_CUBIC); c=np.vstack([t,np.full((8,675,3),255,np.uint8),f]); cv2.putText(c,k,(22,66),0,2.1,(30,30,30),5,cv2.LINE_AA); W+=[c,np.full((c.shape[0],10,3),255,np.uint8)]
cv2.imwrite("../../../night-2026-12-26/suitclose.jpg",np.hstack(W[:-1]),[1,93])
cv2.imwrite("../../../night-2026-12-26/suitheads.png",np.hstack([cv2.resize(x[110:400,380:650],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC) for x in [O]+R]))
