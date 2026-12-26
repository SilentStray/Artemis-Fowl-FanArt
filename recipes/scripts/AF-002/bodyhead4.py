"""New locked head (D-074, views from the approved face sheet) seated on the approved body pictures; hands darkened to the same skin shade. No model."""
import sys; sys.path.insert(0,"trial")
import cv2,numpy as np
BGC=np.array([151,155,160.],np.float32)
def flat(I,ok=None):
    """Backdrop evened to one plain grey, figure untouched."""
    h,w=I.shape[:2]; fg=((I.max(2)-I.min(2)>20)|(I.mean(2)<112)).astype(np.uint8); fg=cv2.morphologyEx(fg,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); f=cv2.dilate(fg,np.ones((13,13),np.uint8)); k=(1-f).astype(np.float32)
    if ok is not None: k*=ok>.99
    s=lambda a:cv2.resize(a,(w//4,h//4),interpolation=cv2.INTER_AREA); K=s(k); den=cv2.GaussianBlur(K,(0,0),10); d2=cv2.GaussianBlur(K,(0,0),60); X=s(I*k[...,None]); lo=cv2.GaussianBlur(X,(0,0),10)/np.maximum(den,1e-4)[...,None]; l2=cv2.GaussianBlur(X,(0,0),60)/np.maximum(d2,1e-4)[...,None]; u=np.clip(den/.08,0,1)[...,None]; lo=cv2.resize(lo*u+l2*(1-u),(w,h)); a=1-cv2.GaussianBlur(cv2.dilate(fg,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.5)[...,None]
    O=I*(1+(BGC/np.maximum(lo,1)-1)*a); c=cv2.GaussianBlur((1-cv2.dilate(fg,np.ones((21,21),np.uint8))).astype(np.float32),(0,0),6)[...,None]*.7; O=O*(1-c)+BGC*c
    v=np.clip((1300-np.arange(h,dtype=np.float32))/200,0,1)[:,None,None]; return O*v+I*(1-v)      # floor and foot shadows stay as they are
def seat(p,src,a,q,s,cut,want=1.,top=125):
    """a: point in the head picture that lands on q in the body picture; everything above the cut line comes from the head picture."""
    B=cv2.imread(p).astype(np.float32); V=cv2.imread(src).astype(np.float32); h,w=B.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32)
    t=np.clip((y-(q[1]-top))/top,0,1); t=t*t*(3-2*t); mx=((x-q[0])/(1+(want-1)*t)/s+a[0]).astype(np.float32); my=((y-q[1])/s+a[1]).astype(np.float32)
    N=cv2.remap(cv2.GaussianBlur(V,(0,0),.6),mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); ok=((mx>4)&(my>4)&(mx<V.shape[1]-5)&(my<V.shape[0]-5)).astype(np.float32); N2=flat(N,ok); B=flat(B); B0=B
    m=np.zeros((h,w),np.float32); X0,X1=cut[0][0],cut[-1][0]; cv2.fillPoly(m,[np.int32([(X0,0),(X1,0)]+cut[::-1])],1); m=cv2.GaussianBlur(m,(0,0),1.4); e=np.clip(cv2.GaussianBlur(cv2.erode(ok,np.ones((25,25))),(0,0),7),0,1); r=np.minimum(x-X0,X1-x)/40; m=(m*e*r.clip(0,1))[...,None]
    O=np.clip(B*(1-m)+N2*m,0,255)
    if "front-v3" in p:      # inside of the collar behind her neck, drawn out of the strip already visible on the right
        x0,x1,y0,y1=1050,1125,515,590; a=O[y0:y1,x0:x1].copy(); u=8; P=np.zeros(((y1-y0)*u,(x1-x0)*u),np.uint8); q=lambda L:np.int32([[(x-x0)*u,(y-y0)*u] for x,y in L]); cv2.fillPoly(P,[q([(1052,523),(1099,524),(1108,529),(1115,538),(1112,552),(1102,564),(1088,573),(1070,582),(1052,586)])],255); P=cv2.resize(P,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)/255.
        sk=((a[...,2]>a[...,1]*1.17)&(a[...,2]>40)).astype(np.uint8); sk=cv2.morphologyEx(cv2.morphologyEx(sk,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); X,Y=np.meshgrid(np.arange(x1-x0)+x0,np.arange(y1-y0)+y0); top=523.5+np.clip(X-1099,0,None)*.75; k=np.clip((Y-top)/5.,0,1)[...,None]; rng=np.random.default_rng(2)
        f=np.array([44,72,74.])*(1-k)+np.array([17,24,26.])*k+rng.normal(0,1.5,k.shape); w=(P*cv2.GaussianBlur((1-sk).astype(np.float32),(0,0),1.0))[...,None]; O[y0:y1,x0:x1]=a*(1-w)+f*w
    return O
lin=lambda b:(b/255.)**2.2
T=lin(cv2.imread("trial/fs6/left.png")[640:780,330:520].astype(np.float32)).reshape(-1,3).mean(0)
def hands(I):
    y0,y1=1420,2150; r=I[y0:y1]; R,G,B=r[...,2],r[...,1],r[...,0]; E=lambda n:cv2.getStructuringElement(2,(n,n)); c=((R>G*1.14)&(R>B*1.3)&(R>38)).astype(np.uint8); sk=cv2.morphologyEx(((R>G*1.18)&(G>B*1.08)&(R>60)).astype(np.uint8),cv2.MORPH_OPEN,E(11)); big=cv2.morphologyEx(sk,cv2.MORPH_OPEN,E(27)); n,l,st,_=cv2.connectedComponentsWithStats(big); big=np.isin(l,[i for i in range(1,n) if st[i,4]>3000]).astype(np.uint8)
    near=cv2.dilate(big,E(161)); n,l,st,_=cv2.connectedComponentsWithStats(sk*near); k=np.isin(l,[i for i in range(1,n) if st[i,4]>250]).astype(np.uint8); g=np.clip(T*.92/lin(r)[big>0].mean(0),.2,1); m=cv2.dilate(k,E(13))*c; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,E(7)); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.3)[...,None]; I=I.copy(); I[y0:y1]=(np.clip(lin(r)*(1+m*(g-1)),0,1)**(1/2.2))*255; print("hands",g.round(2),int(k.sum())); return I
D="trial/fs6/"; S=.58
rc=[(674,530),(915,533),(960,546),(1000,561),(1031,574),(1060,585),(1092,597),(1108,603),(1130,606),(1334,606)]; lc=[(731,600),(940,600),(972,580),(1040,551),(1100,530),(1127,521),(1150,512),(1391,512)]
fc=[(675,527),(924,527),(925,548),(936,566),(960,583),(985,596),(1005,605),(1035,603),(1062,592),(1088,572),(1099,560),(1098,524),(1341,524)]
tc=[(690,526),(906,526),(912,548),(930,566),(952,582),(978,597),(1005,609),(1035,615),(1062,611),(1076,600),(1079,546),(1350,546)]
bc=[(687,530),(918,530),(927,525),(950,517),(985,508),(1020,505),(1055,508),(1085,517),(1105,530),(1347,530)]
J={"front":("trial/body-front-v3.png","front",(548,928),(1021,582),fc,.85),"tq":("trial/holly-look-v7.png","front",(548,928),(1020,583),tc,.97),"left":("trial/body-left-v3.png","left",(555,891),(1061,559),lc,1.05),"right":("trial/body-right-v3.png","right",(469,891),(1004,582),rc,1.05),"back":("trial/body-back-v3.png","back",(517,875),(1017,527),bc,1.)}
z=[];zh=[]
for k,(p,h,a,q,c,w) in J.items():
    O=hands(seat(p,D+h+".png",a,q,S,c,w)).round().astype(np.uint8); cv2.imwrite(f"trial/body-{k}-v4.png",O); cx=q[0]; z.append(O[60:680,cx-270:cx+270]); zh.append(cv2.resize(O[1500:2100,480:1560],(540,300),interpolation=3))
cv2.imwrite("trial/bh4.jpg",np.vstack([np.hstack(z),np.hstack(zh)]))
W={"front":(1010,560),"tq":(1005,560),"left":(1070,550),"right":(1010,560),"back":(1015,540)}; cv2.imwrite("trial/bh4z.jpg",np.hstack([cv2.resize(cv2.imread(f"trial/body-{k}-v4.png")[y-90:y+90,x-130:x+130],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC) for k,(x,y) in W.items()]))
