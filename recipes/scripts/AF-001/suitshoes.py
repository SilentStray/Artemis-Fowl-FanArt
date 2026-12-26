"""D-119: suit as-3-1 (approved head put back) with the shoes of as-2-2. Pixel join only; the seam lies in the dark cloth just above the hems."""
import cv2,numpy as np
a=cv2.imread("trial/suit-3.png").astype(np.float32); b=cv2.imread("trial/suit-2.png").astype(np.float32); h,w=a.shape[:2]
Y=1512; row=lambda i,y,x0,x1:np.where(i[y,x0:x1].mean(1)<90)[0][[0,-1]]+x0
dy=5; mid=505; X=[]
for x0,x1 in((330,mid),(mid,690)): p=row(a,Y,x0,x1); q=row(b,Y-dy,x0,x1); X.append((p,q)); print("hem a",p,"b",q)
def warp(p,q): s=(p[1]-p[0])/(q[1]-q[0]); s=1+(s-1)*.6; dx=p.mean()-s*q.mean(); return cv2.warpAffine(b,np.float32([[s,0,dx],[0,1,dy]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
t=np.clip((np.arange(w)-(mid-14))/28,0,1)[None,:,None]; B=warp(*X[0])*(1-t)+warp(*X[1])*t
cl=lambda i:np.median(np.vstack([i[Y-14:Y,380:440].reshape(-1,3),i[Y-14:Y,560:620].reshape(-1,3)]),0); g=cl(a)-cl(B); print("cloth colour shift",g.round(1))
v=np.clip((1560-np.arange(h))/30,0,1)[:,None,None]; dark=np.clip((110-B.mean(2,keepdims=True))/50,0,1); B=B+g*v*dark
bgA=np.median(a[1560:1640,250:310].reshape(-1,3),0); bgB=np.median(B[1560:1640,250:310].reshape(-1,3),0); print("floor",bgA,bgB)
m=np.clip((np.arange(h)-(Y-4))/8,0,1)[:,None]*np.ones((1,w)); x=np.arange(w); m=m*np.clip((x-230)/60,0,1)*np.clip((800-x)/60,0,1); m=(m*np.clip((1740-np.arange(h))/50,0,1)[:,None])[...,None]
out=np.clip(a*(1-m)+B*m,0,255).astype(np.uint8); cv2.imwrite("trial/suit-final-front.png",out)
cv2.imwrite("../../../night-2026-12-26/_shoes.jpg",cv2.resize(out[1360:1680,250:750],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC))
cv2.imwrite("../../../night-2026-12-26/suitfinal.jpg",out,[1,94])
