"""D-129: (1) locked face v5 + black suit: head pixels of the locked picture put back on a5-front-1. (2) New heads on the approved black-suit bodies (front, three-quarter): head cut with BiRefNet, set behind the approved shirt collar."""
import cv2,numpy as np,sys,os
sys.path.insert(0,"local-assets/reference-sheets"); from lineup import mask
W="local-assets/AF-001/debut/concepts-1/"; N="local-assets/night-2026-12-26/"; G=lambda x,s:cv2.GaussianBlur(x,(0,0),s); g=lambda p:cv2.imread(W+p)
lab=lambda i:cv2.cvtColor((np.clip(i,0,255)/255).astype(np.float32),cv2.COLOR_BGR2LAB)
# 1
L=g("references/locked-face-v5-age12.png"); A=g("jobs/a5-front-1/01.png"); M=np.float32([[1,0,-.321],[0,1.001,-.406]]); B=cv2.warpAffine(A,M,(832,1024),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
q=lab(L); skin=((q[...,1]>4)&(q[...,2]>4)&(q[...,0]>22)).astype(np.uint8); m=np.zeros(L.shape[:2],np.uint8); m[:600]=1
poly=np.int32([[0,598],[300,598],[300,625],[345,690],[425,722],[500,690],[541,620],[541,598],[832,598],[832,0],[0,0]]); m[:]=0; cv2.fillPoly(m,[poly],1); a=G(m.astype(np.float32),3)[...,None]
F=np.clip(L*a+B*(1-a),0,255).astype(np.uint8); core=cv2.erode(m,np.ones((25,25)))>0; F[core]=L[core]; cv2.imwrite(W+"trial/front-v5-black.png",F); print("head identical pixels",(F[core]==L[core]).all(),core.sum())
# 2: name -> body, head, own collar cut (y in the head picture), scale, chin/centre of the old head, of the new head
J={"front":("references/suit-black-front.png","trial/front-v5-black.png",.344,(508.5,348),(422.5,670)),"tq":("jobs/sv-tq-1/01.png","jobs/a5-tq-l-1/01.png",.39,(497,335),(409,602))}
from scipy import ndimage as nd
def big(m): l,n=nd.label(m); return l==1+np.argmax(nd.sum(m,l,range(1,n+1)))
for k,(bp,hp,s,(bx,by),(hx,hy)) in J.items():
    B=g(bp); H=g(hp); h,w=B.shape[:2]; mb=mask(B).astype(np.float32)/255; mh=mask(H).astype(np.float32)/255; qb,qh=lab(G(B.astype(np.float32),1)),lab(G(H.astype(np.float32),1.5)); Y=np.arange(H.shape[0])[:,None]
    lo=hy-62; sk=(qh[...,2]>8)&(qh[...,1]>4.5)&(mh>.5); sk=nd.binary_opening(sk,np.ones((5,5)))
    line=np.full(H.shape[1],lo); xs=[]
    for x in range(H.shape[1]):   # below the jaw only skin belongs to the head; the first other pixel is its own collar
        if sk[lo-6:lo+2,x].all():
            d=np.where(~sk[lo:,x])[0]; line[x]=lo+(d[0] if len(d) else 0); xs.append(x)
    xs=np.array(xs); line[xs]=np.minimum(line[xs],nd.median_filter(line[xs],9))
    head=(mh>.5)&(Y<line[None]-3); head=big(head); al=np.where(cv2.dilate(head.astype(np.uint8),np.ones((9,9)))>0,mh,0)*(Y<line[None]-3); al=np.clip((al-.25)/.7,0,1)
    F=H.astype(np.float32).copy(); inn=cv2.erode((al>.97).astype(np.uint8),np.ones((3,3)))>0; idx=nd.distance_transform_edt(~inn,return_distances=False,return_indices=True); F=np.where(inn[...,None],F,F[idx[0],idx[1]]*.75+F*.25)   # edge pixels take the colour just inside, so no dark backdrop shows
    lx=[x for x in xs if line[x]>lo+4 and mh[line[x]:line[x]+14,x].min()>.6]; ref=F.copy()   # neck carried on below its own collar, smooth from side to side
    col=np.array([ref[line[x]-14:line[x]-7,x].mean(0) for x in lx]); col=nd.gaussian_filter1d(col,14,axis=0,mode="nearest"); 
    for n,x in enumerate(lx):
        y0=line[x]-7; t=np.clip(np.arange(160)/14,0,1)[:,None]; F[y0:y0+160,x]=(ref[y0-1,x]*(1-t)+col[n]*t)*(1-np.clip(np.arange(160)/160,0,1)[:,None]*.12); al[y0-3:y0+160,x]=1
    M=np.float32([[s,0,bx-s*hx],[0,s,by-s*hy]]); wr=lambda i:cv2.warpAffine(G(i.astype(np.float32),.36/s),M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    P,Al=wr(F*al[...,None]),wr(al)[...,None]; yy=np.arange(h)[:,None]
    skb=(qb[...,2]>7)&(qb[...,1]>2)&(mb>.5)&(yy<by+5); f1=np.median(qb[skb],0); f2=np.median(qh[sk&(Y<hy)],0); P2=P/np.maximum(Al,1e-3); ql=lab(P2); lift=np.clip((f1[0]-f2[0])*.6,-4,9); wsk=np.clip((ql[...,0]-25)/20,0,1); ql[...,0]+=lift*wsk; P2=cv2.cvtColor(ql.astype(np.float32),cv2.COLOR_LAB2BGR)*255; print(k,"face L old",f1.round(1),"new",f2.round(1),"lift",round(float(lift),1))
    suit=(mb>.5)&(yy>by-40)&~((qb[...,2]>6)&(qb[...,1]>1.5)); suit&=~((qb[...,0]<30)&(yy<by-5)); suit=big(nd.binary_opening(suit,np.ones((3,3)))); suit[by+110:]=mb[by+110:]>.5
    old=cv2.dilate(((mb>.1)&(yy<by+110)&~suit).astype(np.uint8),np.ones((15,15)))>0; f=B.astype(np.float32); bgm=(mb<.02)&~old; bg=f.copy(); 
    for c in range(3):
        n=G(np.where(bgm,f[...,c],0),30); dd=G(bgm.astype(np.float32),30); bg[...,c]=n/np.maximum(dd,1e-4)
    nz=np.random.default_rng(5).normal(0,1.0,(h,w,1)); C=np.where(G(old.astype(np.float32),2)[...,None]>.02,f*(1-G(old.astype(np.float32),2)[...,None])+(bg+nz)*G(old.astype(np.float32),2)[...,None],f)
    C=C*(1-Al)+P2*Al; S=G(suit.astype(np.float32),.9)[...,None]; top=(yy<by+130)[...,None]; R=np.where(top,C*(1-S)+f*S,f); cv2.imwrite(W+f"trial/suit-{k}-v5.png",np.clip(R,0,255).astype(np.uint8))
z=lambda i:cv2.resize(i,(1050,1000),interpolation=cv2.INTER_CUBIC); cv2.imwrite(N+"_ad.jpg",np.hstack([z(g("trial/suit-front-v5.png")[80:480,300:720]),z(g("trial/suit-tq-v5.png")[80:480,290:710])]))
