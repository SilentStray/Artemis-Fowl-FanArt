"""D-151: Mulch's proportions next to Holly. Row-by-row resize of the approved body picture (no redraw): head smaller (s), body narrower (b), then everyone back to true height."""
import cv2,numpy as np,sys; sys.path.insert(0,".")
from lineup import mask
W="../AF-005/debut/concepts-1/"; M=cv2.imread(W+"references/body-3-final.png"); mm=mask(M); H0,W0=M.shape[:2]; CX=425; Y0,Y1=300,520
def ver(s,b):
    y=np.arange(H0); t=np.clip((y-Y0)/(Y1-Y0),0,1); t=t*t*(3-2*t); sv=s+(1-s)*t; sh=s+(b-s)*t   # vertical and sideways size of each source row
    oy=np.concatenate([[0],np.cumsum(sv)[:-1]]); oy+=H0-oy[-1]-1; Y=np.arange(H0); sy=np.interp(Y,oy,y,left=0); w=np.interp(sy,y,sh)
    mx=(CX+(np.arange(W0)[None]-CX)/w[:,None]).astype(np.float32); my=np.repeat(sy[:,None],W0,1).astype(np.float32); top=int(oy[0]); r=lambda i:cv2.remap(i,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    a,m=r(M),r(mm); m[:max(0,top)]=0; return a,m
V=[("Now",1,1),("1",.82,.86),("2",.72,.76),("3",.64,.67)]; R=[]
for n,s,b in V:
    a,m=(M,mm) if n=="Now" else ver(s,b); R.append((n,a,m,91))
    if n!="Now": cv2.imwrite(W+f"trial/size-{n}.png",a); cv2.imwrite(W+f"trial/size-{n}-mask.png",m)
h=cv2.imread("build/holly-body.png")[0:2920,380:1290]; R.insert(0,("Holly",h,mask(h),91.44))
K=11.0; HH,WW=1240,3000; C=np.full((HH,WW,3),(158,163,168),np.float32); base=1090; cx=[300,850,1420,1990,2560]
for v in(0,20,40,60,80): C[int(base-v*K)-1:int(base-v*K)+1]*=.93
for (n,a,m,cm),x in zip(R,cx):
    g=m>128; rows=np.where(g.sum(1)>max(3,g.shape[1]*(.05 if n!="Holly" else .01)))[0]; cols=np.where(g.any(0))[0]; k=K*cm/(rows[-1]-rows[0]+1); q=lambda i:cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    A=q(a).astype(np.float32); al=np.clip((q(m).astype(np.float32)/255-.35)/.5,0,1)[...,None]; ox=int(x-(cols[0]+cols[-1])/2*k); oy=int(base-(rows[-1]+1)*k)
    sh=np.zeros((HH,WW),np.float32); hw=int((cols[-1]-cols[0])*k/2); cv2.ellipse(sh,(x,base-8),(hw,16),0,0,360,.35,-1); C*=1-cv2.GaussianBlur(sh,(0,0),14)[...,None]
    y0,x0=max(0,oy),max(0,ox); y1,x1=min(HH,oy+A.shape[0]),min(WW,ox+A.shape[1]); s=(slice(y0-oy,y1-oy),slice(x0-ox,x1-ox)); C[y0:y1,x0:x1]=C[y0:y1,x0:x1]*(1-al[s])+A[s]*al[s]
    print(n,"width cm",round((cols[-1]-cols[0])*k/K))
C=np.clip(C,0,255).astype(np.uint8).copy()
for (n,*_),x in zip(R,cx): t={"Now":"Mulch now"}.get(n,n); tw=cv2.getTextSize(t,0,1.7,4)[0][0]; cv2.putText(C,t,(x-tw//2,HH-50),0,1.7,(30,30,30),4,cv2.LINE_AA)
cv2.imwrite("../night-2026-12-26/mulch-size-choices.png",np.clip(C,0,255).astype(np.uint8))
