"""Pictures for Holly's face sheet (D-127 face). Hair, eyes and suit from the sharpened picture; skin from the original, because sharpening rubs out her freckles. Same head size and room above the hair in every cell."""
import cv2,numpy as np,os
W=""; J=W+"jobs/"; O=W+"facesheet7/"; os.makedirs(O,exist_ok=True)
# name: hair top, chin (y, in the 1024x1264 picture), centre x
V={"hv5-front-2":(48,667,520),"hv5-tql-1":(60,760,520),"hv5-tqr-1":(38,714,540),"hv5-left-1":(45,705,470),"hv5-right-1":(52,718,510),"hv7-tqb-b1":(60,760,540),"hv5-back-2":(60,700,520),
"hx5-determined":(30,762,535),"hx6-wry-2":(48,780,525),"hx5-annoyed":(38,742,545),"hx6-surprised-2":(40,802,545),"hx6-worried-1":(30,770,535),"hx5-angry":(45,815,540),"hx5-thinking":(28,735,560)}
G=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
# faint freckles made as strong as in the front view: strength, cheek and nose area (centre x, y, radius x, y in the 1024x1264 picture)
FR={"hv5-tql-1":(.65,440,520,190,120),"hv5-tqr-1":(.45,620,490,200,120),"hv5-left-1":(.65,370,490,150,120),"hv5-right-1":(.65,650,490,150,120),"hx5-thinking":(.35,630,500,200,120)}
def freckles(o,n):
    k,cx,cy,rx,ry=FR[n]; h,w=o.shape[:2]; L=G(o,1.5).mean(2); b=G(o,9).mean(2)-L; spot=np.clip((b-1.2)/2.5,0,1)*np.clip((22-b)/6,0,1)
    big=np.clip((G(np.abs(G(o,4).mean(2)-G(o,16).mean(2)),6)-5)/3,0,1)  # eyes, lips, nostrils and outlines are left alone
    yy,xx=np.mgrid[0:h,0:w]; area=np.clip(1.6-1.2*np.sqrt(((xx-2*cx)/(2*rx))**2+((yy-2*cy)/(2*ry))**2),0,1)
    a=(spot*(1-big)*area*b*k)[...,None]; return (o-a*np.float32([.95,1.05,.9])).astype(np.float32)
def merged(n):
    a=cv2.imread(J+n+"/01.png"); u=cv2.imread(J+"up-"+n+"/01.png").astype(np.float32); h,w=u.shape[:2]; o=cv2.resize(a,(w,h),interpolation=cv2.INTER_LANCZOS4).astype(np.float32); o=o+.5*(o-G(o,1.6)); o=freckles(o,n) if n in FR else o
    l=cv2.cvtColor(np.clip(G(o,14)/255,0,1),cv2.COLOR_BGR2LAB); m=np.clip((l[...,0]-30)/8,0,1)*np.clip((l[...,1]-6)/4,0,1)
    f=cv2.cvtColor(np.clip(G(o,2)/255,0,1),cv2.COLOR_BGR2LAB); green=np.clip((3-f[...,1])/3,0,1); m=G(m*(1-green),3)[...,None]; return np.clip(o*m+u*(1-m),0,255)
def suit(i):
    """surprised: collar front and shoulders of the determined picture (approved suit); scale and shift found by matching the two collars"""
    h,w=i.shape[:2]; e=cv2.warpAffine(merged("hx5-determined"),np.float32([[1.04,0,-52],[0,1.04,24]]),(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    x=np.arange(w); y0=1764-170*np.clip(np.maximum(620-x,x-1430)/30,0,1)[None,:,None]; k=np.clip((np.arange(h)[:,None,None]-y0)/44,0,1); return np.clip(i*(1-k)+e*k,0,255)
def backdrop(q,P,top):
    """room above the hair: each side's own backdrop brightness carried straight up, so no band shows; hair is left alone"""
    W0=q.shape[1]; e=lambda c:G(np.repeat(np.median(q[P+8:P+1300,c:c+24],1)[:,None],9,1).astype(np.float32),40)[:,4]
    L,R=e(P+6),e(W0-P-30); tx=np.clip((np.arange(W0)-P)/(W0-2*P),0,1)[None,:,None]; n=600; ref=L[n:n+1,None]*(1-tx)+R[n:n+1,None]*tx
    H=P+n; cur=np.empty((H,W0,3),np.float32); row=np.clip(np.arange(H)-P-8,0,n); cur=L[row][:,None]*(1-tx)+R[row][:,None]*tx
    f=q[:H]; dist=np.abs(f-cur).max(2); bg=G(np.clip((26-dist)/14,0,1),1.5)[...,None]; bg[:P]=1; fade=np.clip((H-np.arange(H))/260,0,1)[:,None,None]
    f2=np.where(np.arange(H)[:,None,None]<P,ref+np.random.default_rng(1).normal(0,1.2,(H,W0,1)),f+(ref-cur)); m=bg*fade; q[:H]=f*(1-m)+f2*m; return q
T=[]
for n,(t,c,x) in V.items():
    i=merged(n); i=suit(i) if n=="hx6-surprised-2" else i; H=(c-t)/.64; w,y=.795*H,t-.10*H; P=400; q=cv2.copyMakeBorder(i,P,0,P,P,cv2.BORDER_REPLICATE); q=backdrop(q,P,int(2*t)); a,b=int(2*y)+P,int(2*(x-w/2))+P; r=np.clip(q[a:a+int(2*H),b:b+int(2*w)],0,255).astype(np.uint8); cv2.imwrite(O+n+".png",r); cv2.imwrite(O+n+"-full.png",i.astype(np.uint8)); T.append(cv2.resize(r,(318,400),interpolation=cv2.INTER_AREA))
cv2.imwrite(O+"overview.jpg",np.vstack([np.hstack(T[:7]),np.hstack(T[7:])]))
