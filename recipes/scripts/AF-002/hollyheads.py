"""Holly's new head (locked-face-v5 views hv5-*) on the approved full-body pictures (body-*-v4). Pixel join: old head removed, new head scaled by its widest points, set BEHIND the approved collar; hands shifted to the new skin colour. Suit untouched."""
import cv2,numpy as np,sys
W="local-assets/AF-002/debut/concepts-1/"
V={"front":("front-2",690),"tq":("front-1",690),"left":("left-1",690),"right":("right-1",690),"back":("back-1",560)}
NOSE={"left":((234,499),(822,407),.705),"right":((820,502),(1242,430),.705)}  # nose tip in the new head, in the body picture, scale
G=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
lab=lambda i:cv2.cvtColor((i/255).astype(np.float32),cv2.COLOR_BGR2LAB)
def backdrop(i):
    h,w=i.shape[:2]; L=G(np.repeat(np.median(i[:,8:70],1)[:,None],9,1).astype(np.float32),25)[:,4:5]; R=G(np.repeat(np.median(i[:,-70:-8],1)[:,None],9,1).astype(np.float32),25)[:,4:5]; t=np.linspace(0,1,w)[None,:,None]; return L*(1-t)+R*t
def headmatte(i):
    """opacity of head+neck only (reddish skin or dark hair), never the green collar"""
    top=i[:1264]; bg=backdrop(top); d=(bg-top).max(-1); a=np.clip((d-10)/55,0,1); q=lab(top); red=G(q[...,1],1.5); green=(red<3.2)&(q[...,0]>12)
    return bg,a,green,q
def big(m):
    n,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); return l==1+np.argmax(s[1:,4])
def ext(m):  # widest points of the head
    ys,xs=np.where(m); l,r=xs.min(),xs.max(); return (l,ys[xs<=l+3].mean()),(r,ys[xs>=r-3].mean()),ys.min()
out={}
for k,(n,cut) in (V.items() if len(sys.argv)<2 else [(q,V[q]) for q in sys.argv[1:]]):
    B=cv2.imread(W+f"trial/body-{k}-v4.png").astype(np.float32); H=cv2.imread(W+f"jobs/hv5-{n}/01.png").astype(np.float32); h,w=B.shape[:2]
    bb=backdrop(B); C=B[:900]; qb=lab(C); fgb=(abs(C-bb[:900]).max(-1)>16); ra=G(qb[...,1],1.5); skinb=fgb&(ra>4.5)&(np.arange(900)[:,None]<cut); skinb=big(cv2.morphologyEx(skinb.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))))
    # collar line of the body: first green row in the middle of the neck
    bg,a,green,q=headmatte(H); g2=cv2.morphologyEx(green.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)))*(a>.5); nc,lc,sc,_=cv2.connectedComponentsWithStats((g2>0).astype(np.uint8)); g2=np.isin(lc,[z for z in range(1,nc) if sc[z,4]>4000 and sc[z,1]>450]); neckcols=np.where(g2.any(0))[0]; first=np.full(H.shape[1],H.shape[0]); 
    for x in neckcols: first[x]=np.where(g2[:,x])[0][0]
    c0,c1=neckcols.min(),neckcols.max(); first=np.interp(np.arange(H.shape[1]),neckcols,first[neckcols]).astype(int); first=np.minimum(first,cv2.medianBlur(first.astype(np.float32)[None],5)[0]).astype(int)
    yy=np.arange(H.shape[0])[:,None]; keep=(yy<first[None]+3); hm=big((a>.5)&keep)
    el,er,et=ext(hm&(yy<(first.min() if k!="x" else 0)+60)); bl,br,bt=ext(skinb); s=(br[0]-bl[0])/(er[0]-el[0]); s2=1.0
    tx=(bl[0]+br[0])/2-s*(el[0]+er[0])/2; ty=(bl[1]+br[1])/2-s*(el[1]+er[1])/2; 
    if k in NOSE: (nx,ny),(bx,by),s=NOSE[k]; tx,ty=bx-s*nx,by-s*ny
    print(k,"body",bl,br,bt,"head",el,er,et,"scale %.3f"%s,"move",round(tx),round(ty),"head collar y",round(first.min()*s+ty))
    M=np.float32([[s,0,tx],[0,s,ty]]); sm=G(H,.42/s) if s<1 else H; wr=lambda x,f=cv2.INTER_AREA:cv2.warpAffine(x.astype(np.float32),M,(w,900),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    aa=np.clip((G(a.astype(np.float32),.6)),0,1); solid=cv2.erode(hm.astype(np.uint8),np.ones((9,9))); aa=np.where(solid>0,1,aa)*(cv2.dilate(hm.astype(np.uint8),np.ones((61,61)))>0)*(keep)
    # close to its own collar only skin counts; then the neck is carried 70 px further down, to disappear inside the approved collar
    rs=G(q[...,1],1.2); nearc=(yy>first[None]-34); aa=np.where(nearc&(rs<7.5),0,aa); H=H.copy(); sm=sm.copy(); yk=np.clip(first-9,0,H.shape[0]-1); cx=np.arange(H.shape[1]); okc=(rs[yk,cx]>8.5)&(a[yk,cx]>.9); okc=cv2.morphologyEx(okc.astype(np.uint8)[None],cv2.MORPH_OPEN,np.ones((1,15)))[0]; okc=cv2.erode(okc[None],np.ones((1,13)),borderType=cv2.BORDER_CONSTANT,borderValue=0)[0]>0
    for x in np.where(okc)[0]: y0=yk[x]; sm[y0:y0+80,x]=sm[y0-1,x]; aa[y0-2:y0+80,x]=1
    n2,l2,s3,_=cv2.connectedComponentsWithStats((aa>.4).astype(np.uint8)); aa=aa*cv2.dilate((l2==1+np.argmax(s3[1:,4])).astype(np.uint8),np.ones((5,5))); low=(yy>first[None]-60); aa=np.where(low,np.minimum(aa,G(cv2.morphologyEx((aa>.5).astype(np.uint8),cv2.MORPH_OPEN,np.ones((21,21))).astype(np.float32),1.2)),aa)
    keep=(yy<(first[None]+72))
    gain=.93; F=wr(sm); FB=wr(bg.astype(np.float32)); A=cv2.warpAffine(aa.astype(np.float32),M,(w,900),flags=cv2.INTER_LINEAR)[...,None]; Wm=cv2.warpAffine(G(((cv2.dilate(hm.astype(np.uint8),np.ones((61,61)))>0)&keep).astype(np.float32),1),M,(w,900),flags=cv2.INTER_LINEAR)[...,None]
    # 1 old head out, 2 new head in, 3 approved suit back on top
    old=G(cv2.dilate(skinb.astype(np.uint8),np.ones((41,41))).astype(np.float32),6)[...,None]; noise=np.random.default_rng(3).normal(0,1.3,(900,w,1)); base=C*(1-old)+(bb[:900]+noise)*old
    # neck inside the collar: carry the lowest neck pixels down so no gap can show
    P=(F-(1-A)*FB)*np.clip(A/.12,0,1); comp=base*(1-Wm)+(base*(1-A)+P*gain)*Wm
    suit=fgb&(ra<3.6)&(np.arange(900)[:,None]>bl[1]); suit=big(cv2.morphologyEx(suit.astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5)))); suit=cv2.morphologyEx(suit.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7))).astype(np.float32); suit[860:]=1; S=G(suit,1.1)[...,None]
    near=G(cv2.dilate(((Wm[...,0]>.01)|(old[...,0]>.01)).astype(np.uint8),np.ones((3,3))).astype(np.float32),1)[...,None]; S=np.maximum(S,1-near); res=comp*(1-S)+C*S; r=B.copy(); r[:900]=res
    # hands: shift skin colour to the new head
    sk=lab(np.clip(H,0,255))[hm&(q[...,0]>32)&(q[...,1]>8)]; tgt=np.median(sk,0)*np.array([gain,1,1]); qa=lab(B); hd=((qa[...,1]>7)&(qa[...,2]>8)&(qa[...,0]>9)); hd[:1500]=0; hd[2050:]=0; hd=cv2.morphologyEx(hd.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7))); nn,l,st,_=cv2.connectedComponentsWithStats(hd); hd=np.isin(l,[z for z in range(1,nn) if st[z,4]>6000]); 
    if hd.any():
        cur=np.median(qa[hd],0); m=G(cv2.morphologyEx(hd.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((15,15))).astype(np.float32),2)[...,None]; ql=lab(r); f=(tgt[0]/cur[0]); ql[...,0]*=min(f,1.45); ql[...,1]+=(tgt[1]-cur[1])*.8; ql[...,2]+=(tgt[2]-cur[2])*.8; nw=cv2.cvtColor(ql.astype(np.float32),cv2.COLOR_LAB2BGR)*255; r=r*(1-m)+nw*m; print("  hands Lab",cur.round(1),"->",tgt.round(1))
    r=np.clip(r,0,255).astype(np.uint8); cv2.imwrite(W+f"trial/body-{k}-v5.png",r); out[k]=r
cv2.imwrite("local-assets/night-2026-12-26/_hh.jpg",np.vstack([np.hstack([cv2.resize(i[60:900,560:1500],(560,500),interpolation=cv2.INTER_AREA) for i in out.values()]),np.hstack([cv2.resize(i,(560,980),interpolation=cv2.INTER_AREA) for i in out.values()])]))
# last touch: thin dark rims of a few pixels at the neck edge, closed only inside these small boxes (x,y,w,h)
FIX={"front":[(890,510,26,84)],"left":[(960,535,34,40),(1130,455,26,56)],"right":[(882,465,24,82),(1050,548,42,60)],"back":[(900,470,30,62),(1094,470,30,62)]}
for k,L in FIX.items():
    i=cv2.imread(W+f"trial/body-{k}-v5.png"); f=i.astype(np.float32); c=G(cv2.morphologyEx(i,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))).astype(np.float32),.8); m=np.zeros(i.shape[:2],np.float32)
    for x,y,w,h in L: m[y:y+h,x:x+w]=1
    m=G(m,2.5)[...,None]; cv2.imwrite(W+f"trial/body-{k}-v5.png",np.clip(f*(1-m)+c*m,0,255).astype(np.uint8))
