import sys; sys.path.insert(0,".")
import cv2,numpy as np,strip
from lineup import mask
W="../AF-001/debut/concepts-1/"; I=[cv2.imread(W+f) for f in("trial/suit-front-v5.png","trial/suit-tq-v5.png","jobs/sw-left-1/01.png","jobs/sw-right-1/01.png","jobs/sv-back-1/01.png")]
# the light backdrops differ: bring every one to the same warm light grey, figure kept as it is (cut with BiRefNet)
ref=np.array([196,202,205],np.float32); J=[]; B=[]
for i in I:
    f=i.astype(np.float32); h,w=f.shape[:2]; m=mask(i).astype(np.float32)/255; y,x=np.where(m>.5); B.append([int(x.min()),int(y.min()),int(x.max()-x.min()),int(y.max()-y.min())])
    L=np.median(f[:,8:90],1)[:,None]; R=np.median(f[:,-90:-8],1)[:,None]; t=np.linspace(0,1,w)[None,:,None]; bg=cv2.GaussianBlur(L,(1,201),50).reshape(h,1,3)*(1-t)+cv2.GaussianBlur(R,(1,201),50).reshape(h,1,3)*t
    a=np.clip((m-.25)/.65,0,1)[...,None]; inn=(m>.95).astype(np.float32); n=cv2.GaussianBlur(f*inn[...,None],(0,0),2)/np.maximum(cv2.GaussianBlur(inn,(0,0),2),1e-3)[...,None]; e=((m>.05)&(m<.95))[...,None]; fg=np.where(e,n,f)   # rim takes the colour just inside
    J.append(np.clip(fg*a+(f/bg*ref).clip(0,235)*(1-a),0,255).astype(np.uint8))
Q=iter(B); strip.fig=lambda i:next(Q)
S=strip.strip(J,146,"artemis-strip.png",gap=250); cv2.imwrite("build/artemis-chk.jpg",cv2.resize(S,(2000,round(S.shape[0]*2000/S.shape[1])),interpolation=cv2.INTER_AREA))
