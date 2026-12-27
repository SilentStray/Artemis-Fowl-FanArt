"""D-131: Foaly final head = foaly1-slim-2 + horns, hat and horse ears copied from the approved picture (locked-face-v3) + side hair of fn-a-1 over the human ear. Pixel join only."""
import cv2,numpy as np
W="local-assets/AF-004/debut/concepts-1/";s,v,A=[cv2.imread(W+p).astype(np.float32) for p in("trial/foaly1-slim-2.png","references/locked-face-v3.png","jobs/fn-a-1/01.png")]
H,Wd=s.shape[:2];yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32)
t=np.clip((xx-300)/530,0,1);dx=4.5*(1-t)-2*t;dy=-2*(1-t)+.5*t
V=cv2.remap(v,xx-dx,yy-dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def soft(P,f): m=np.zeros((H,Wd),np.float32);cv2.fillPoly(m,[np.int32(P)],1);return cv2.GaussianBlur(m,(0,0),f)[...,None]
top=soft([(-50,-50),(1080,-50),(1080,480),(900,530),(830,552),(790,545),(800,480),(812,440),(800,380),(785,318),(735,300),(704,280),(590,268),(477,264),(420,285),(395,310),(350,318),(292,330),(288,400),(294,480),(285,508),(240,505),(170,480),(-50,480)],3)
# backdrop tone of the approved picture matched to this one, left and right
b=lambda i,x:np.median(i[60:460,x:x+50].reshape(-1,3),0);l,r=b(s,15)-b(V,15),b(s,955)-b(V,955);print("backdrop shift",l,r);u=np.clip((xx-40)/940,0,1)[...,None]
bg=np.median(v[60:460,15:65].reshape(-1,3),0);near=np.clip(1-abs(V-bg).max(-1,keepdims=True)/45,0,1);near=cv2.GaussianBlur(near,(0,0),1)[...,None] if near.ndim==2 or near.shape[-1]==1 and cv2.GaussianBlur(near,(0,0),1).ndim==2 else near
V=V+(l*(1-u)+r*u)*near
out=s*(1-top)+V*top
ear=soft([(338,488),(398,498),(401,560),(396,622),(372,640),(338,630)],5);out=out*(1-ear)+A*ear
out=np.clip(out,0,255).astype(np.uint8);cv2.imwrite(W+"references/face-v4-candidate.png",out)
z=lambda i:cv2.resize(np.clip(i,0,255).astype(np.uint8),(820,1050),interpolation=cv2.INTER_AREA)
cv2.imwrite("local-assets/night-2026-12-26/_fc.jpg",np.hstack([z(out),cv2.resize(out[60:690,60:640],(966,1050),interpolation=cv2.INTER_CUBIC),cv2.resize(out[60:690,560:1020],(766,1050),interpolation=cv2.INTER_CUBIC)]))
