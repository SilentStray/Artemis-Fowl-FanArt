"""Locked K2 face and body + horns, ears, hat and hair from try h1-a-1. No model."""
import cv2,numpy as np,json,hashlib,sys
s1,s2,out="references/locked-face-v1-K2.png","jobs/h1-a-1/01.png",sys.argv[1]
K=cv2.imread(s1).astype(np.float32); N=cv2.imread(s2).astype(np.float32); h,w=K.shape[:2]
g=lambda a:cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),6).astype(np.float32); print("shift",cv2.phaseCorrelate(g(K)[400:900,430:740],g(N)[400:900,430:740]))
b=np.zeros((h,w),bool); b[20:700,8:110]=1; b[20:700,965:1015]=1; b[10:60,100:950]=1; y,x=np.mgrid[0:h,0:w].astype(np.float32); A=np.stack([np.ones_like(x),x/w,y/h,(x/w)*(y/h)],-1); fit=np.stack([A@np.linalg.lstsq(A[b],(K-N)[...,c][b],rcond=None)[0] for c in range(3)],-1)
sat=N.max(2,keepdims=True)-N.min(2,keepdims=True); N=N+fit*np.clip((N.mean(2,keepdims=True)-70)/40,0,1)*np.clip((30-sat)/15,0,1)
m=np.zeros((h,w),np.float32); cv2.fillPoly(m,[np.array([(0,0),(w,0),(w,640),(812,640),(792,560),(785,470),(778,385),(757,330),(725,295),(690,272),(560,255),(505,270),(470,300),(405,318),(372,390),(352,470),(345,560),(335,640),(0,640)])],1.); m=cv2.GaussianBlur(m,(0,0),7)[...,None]
O=np.clip(K*(1-m)+N*m,0,255).astype(np.uint8); cv2.imwrite(out,O); H=lambda p:hashlib.sha256(open(p,"rb").read()).hexdigest(); json.dump({"kind":"pixel mix, no model","sources":{p:H(p) for p in(s1,s2)},"sha256":H(out)},open("trial/h2join.json","w"),indent=2)
d=np.abs(O.astype(int)-cv2.imread(s1)).max(2)>3; print("face changed:",d[340:900,410:735].sum(),"below 680:",d[680:].sum(),H(out)[:16])
f=lambda x0,y0:cv2.resize(O[y0:y0+330,x0:x0+330],(660,660),interpolation=cv2.INTER_CUBIC); cv2.imwrite("trial/h2z.jpg",np.vstack([np.hstack([f(180,280),f(660,330)]),np.hstack([f(340,60),f(180,480)])]))
