"""D-123: the chosen head (mk-ear-2-2) placed on body 3 (mk-body-2-1). Same pose, so only scaled, moved and blended inside the hair. No redraw."""
import cv2,numpy as np
W="local-assets/AF-005/debut/concepts-1/";b=cv2.imread(W+"jobs/mk-body-2-1/01.png");h=cv2.imread(W+"jobs/mk-ear-2-2/01.png");H,Wd=b.shape[:2]
g=lambda i:cv2.cvtColor(i,cv2.COLOR_BGR2GRAY)
# coarse: multi-scale template match of the face (eyes to teeth)
fh,fw=h.shape[:2];x0,x1,y0,y1=int(.29*fw),int(.64*fw),int(.29*fh),int(.55*fh);best=(-1,)
for s in np.arange(.25,.60,.004):
    t=cv2.resize(g(h)[y0:y1,x0:x1],None,fx=s,fy=s,interpolation=cv2.INTER_AREA);r=cv2.matchTemplate(g(b)[40:440,210:620],t,cv2.TM_CCOEFF_NORMED);_,v,_,l=cv2.minMaxLoc(r)
    if v>best[0]:best=(v,s,210+l[0]-x0*s,40+l[1]-y0*s)
print("coarse",best);v,s,tx,ty=best
M=np.float32([[1/s,0,-tx/s],[0,1/s,-ty/s]])
mk=np.zeros((H,Wd),np.uint8);p=lambda x,y:(int(x*s+tx),int(y*s+ty));cv2.rectangle(mk,p(x0,y0),p(x1,y1),255,-1)
hm=np.zeros((fh,fw),np.uint8);hm[y0:y1,x0:x1]=255
cc,M=cv2.findTransformECC(g(b),g(h),M,cv2.MOTION_AFFINE,(3,300,1e-7),hm,3);print("fine",round(cc,4),M.round(3).tolist())
sm=cv2.GaussianBlur(h,(0,0),.45/s) # avoid jagged edges when made smaller
w=cv2.warpAffine(sm,M,(Wd,H),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
inv=cv2.invertAffineTransform(M);P=lambda x,y:(inv@np.array([x*fw,y*fh,1])).round().astype(int)
poly=np.array([P(*q) for q in((.20,.36),(.23,.27),(.34,.20),(.50,.17),(.66,.21),(.80,.28),(.855,.33),(.86,.40),(.82,.47),(.76,.54),(.66,.62),(.50,.68),(.36,.64),(.26,.54),(.19,.46),(.165,.41))])
m=np.zeros((H,Wd),np.float32);cv2.fillPoly(m,[poly],1);m=cv2.GaussianBlur(m,(0,0),5)[...,None]
f=mk>0;B=b.astype(np.float32);print("face tone body/head",B[f].mean(0).round(1),w[f].mean(0).round(1))
out=np.clip(B*(1-m)+w*m,0,255).astype(np.uint8);cv2.imwrite(W+"references/body-3-final.png",out)
z=lambda i:cv2.resize(i[30:460,190:640],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);k=lambda i:cv2.resize(i,(round(Wd*860/H),860),interpolation=cv2.INTER_AREA)
cv2.imwrite("local-assets/night-2026-12-26/_mcheck.jpg",np.hstack([z(b),z(out),k(out)]))
