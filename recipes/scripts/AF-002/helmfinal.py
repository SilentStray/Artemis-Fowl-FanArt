"""D-088: hm6-circuit-1, green matched to the lu2-technoir suit, cut out, and seated on the uniform. Code only."""
import cv2,numpy as np
i=cv2.imread("jobs/hm6-circuit-1/01.png"); s=cv2.imread("jobs/lu2-technoir/01.png")
lab=lambda x:cv2.cvtColor((x/255.).astype(np.float32),cv2.COLOR_BGR2LAB)
L=lab(i); h,w=i.shape[:2]
y,x=np.mgrid[0:h,0:w].astype(np.float32); x=x/w-.5; y=y/h-.5; A=np.stack([np.ones_like(x),x,y,x*x,y*y,x*y],-1); e=np.zeros((h,w),bool); e[:40]=e[-40:]=True; e[:,:40]=e[:,-40:]=True
bg=np.stack([A@np.linalg.lstsq(A[e],i[...,c][e].astype(np.float32),rcond=None)[0] for c in range(3)],-1)
d=(abs(i-bg).max(-1)>14).astype(np.uint8); d=cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); cs,_=cv2.findContours(d,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); a=np.zeros((h,w),np.uint8); cv2.drawContours(a,[max(cs,key=cv2.contourArea)],-1,255,-1)
zz=abs(i-bg).max(-1)<11; zz[:,330:1000]=False; zz[:300]=False; zz[560:]=False; a[zz]=0
a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)),(0,0),1.1)
ol=lambda M,m:(M[...,2]>7)&(M[...,1]<4)&(M[...,0]>20)&m
S=lab(s); sm=np.zeros(S.shape[:2],bool); sm[330:1180,360:540]=True
k=np.median(L[ol(L,a>200)],0); t=np.median(S[ol(S,sm)],0); print("helmet Lab",k.round(1),"suit Lab",t.round(1))
W=(np.clip((L[...,2]-5)/5,0,1)*np.clip((6-L[...,1])/3,0,1))[...,None]
N=L.copy(); N[...,1:]+=np.float32([-2.6,12.2])-k[1:]; g=np.clip((t[0]+3)/k[0],.75,1.05); N[...,0]=L[...,0]*g; hi=N[...,0]>46; N[...,0][hi]=46+(N[...,0][hi]-46)*.55   # duller highlight
o=np.clip(cv2.cvtColor(L*(1-W)+N*W,cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8); cv2.imwrite("trial/helmet-final.png",o); cv2.imwrite("trial/helmet-final-alpha.png",np.dstack([o,a]))
v=np.full((h,w,3),150.); al=a[...,None]/255.; cv2.imwrite("trial/helmet-final-grey.png",(v*(1-al)+o*al).astype(np.uint8))
ys,xs=np.where(a>128); print("box",xs.min(),ys.min(),xs.max(),ys.max())
# seat at 2x so the helmet keeps its detail
B=cv2.resize(s,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC).astype(np.float32); f=188*2/(xs.max()-xs.min()); cx=446*2; top=62*2
M=np.float32([[f,0,cx-f*(xs.min()+xs.max())/2],[0,f,top-f*ys.min()]]); sz=(B.shape[1],B.shape[0])
P=cv2.warpAffine(cv2.GaussianBlur(o,(0,0),.8),M,sz,flags=cv2.INTER_AREA).astype(np.float32); m=cv2.warpAffine(a,M,sz,flags=cv2.INTER_AREA)[...,None]/255.
sh=cv2.GaussianBlur(np.roll(m[...,0],14,0),(0,0),9); r=np.arange(B.shape[0])[:,None].astype(np.float32); e0=top+f*(ys.max()-ys.min())*.86; sh*=np.clip((r-e0)/40,0,1); body=(abs(B-np.median(B[20:60,20:200].reshape(-1,3),0)).max(-1)>30).astype(np.float32); sh*=cv2.GaussianBlur(body,(0,0),2); B*=1-.45*sh[...,None]*(1-m)
cv2.imwrite("trial/look2.png",np.clip(B*(1-m)+P*m,0,255).astype(np.uint8))
c=cv2.imread("trial/look2.png")[90:1000,480:1300]; b=cv2.imread("trial/body-front-v4.png"); print("approved body",b.shape); b=cv2.resize(b,(int(b.shape[1]*1050/b.shape[0]),1050)); cv2.imwrite("trial/l2chk.jpg",np.hstack([cv2.copyMakeBorder(c,0,140,0,0,0),cv2.resize(cv2.imread("trial/helmet-final-grey.png"),(1050,1050)),b]))
