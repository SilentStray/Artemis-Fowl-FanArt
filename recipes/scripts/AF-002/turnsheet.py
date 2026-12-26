"""Labelled turnaround sheets: orthographic views at one common scale, then angled views, on one even neutral grey."""
import cv2,numpy as np,json,glob,os
from PIL import Image,ImageDraw,ImageFont
G=150; M={}
for f in glob.glob("turn/guide/meta*.json"):
    for k,v in json.load(open(f)).items(): M.setdefault(k,{}).update(v)
N={"back":"Back","front":"Front","left":"Left side","right":"Right side","top":"Top","bottom":"Underneath","iso-back":"Isometric, back","iso-front":"Isometric, front","tq-back":"Three-quarter back","tq-front":"Three-quarter front"}
def even(i):
    i=i.astype(np.float32); h,w=i.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); x=x/w-.5; y=y/h-.5; A=np.stack([np.ones_like(x),x,y,x*x,y*y,x*y],-1)
    e=np.zeros((h,w),bool); b=max(6,h//50); e[:b]=e[-b:]=True; e[:,:b]=e[:,-b:]=True
    med=np.median(i[e],0); e&=abs(i-med).max(-1)<22; o=np.empty_like(i)
    for c in range(3): k=np.linalg.lstsq(A[e],i[...,c][e],rcond=None)[0]; o[...,c]=i[...,c]*G/np.clip(A@k,60,255)
    return np.clip(o,0,255)
def cut(it,v,job,flip=False):
    p=f"jobs/{job}/01.png"; i=even(cv2.imread(p)); i=i[:,::-1] if flip else i
    if it=="helmet":
        L=cv2.cvtColor((i/255).astype(np.float32),cv2.COLOR_BGR2LAB); w=np.clip((L[...,2]-6)/6,0,1); g=L[(L[...,2]>9)&(L[...,0]>30)&(L[...,0]<62)]; k=np.median(g,0); T0=np.array([40.,-2.0,13.9]); L+=w[...,None]*np.array([0,*(T0-k)[1:]],np.float32); L[...,0]*=1+w*(np.clip(T0[0]/k[0],.85,1.18)-1); i=np.clip(cv2.cvtColor(L,cv2.COLOR_LAB2BGR)*255,0,255); print("  ",v,k.round(1))
    bl=cv2.GaussianBlur(abs(i-G).max(-1),(0,0),2); z=np.clip((cv2.dilate(bl,np.ones((9,9)))-5)/6,0,1); z=cv2.GaussianBlur(z,(0,0),2)[...,None]; i=i*z+G*(1-z)
    d=bl>9; n,l,s,_=cv2.connectedComponentsWithStats(d.astype(np.uint8)); keep=[q for q in range(1,n) if s[q,4]>i.shape[0]*i.shape[1]*.0015]
    x0=min(s[q,0] for q in keep); y0=min(s[q,1] for q in keep); x1=max(s[q,0]+s[q,2] for q in keep); y1=max(s[q,1]+s[q,3] for q in keep); a=14
    x0,y0=max(0,x0-a),max(0,y0-a); x1,y1=min(i.shape[1],x1+a),min(i.shape[0],y1+a); c=i[y0:y1,x0:x1]
    m=M[it].get(v) or M[it]["left"]; q=0 if m["size_cm"][0]>=m["size_cm"][1] else 1; cm=m["size_cm"][q]/((x1-x0-2*a) if q==0 else (y1-y0-2*a))
    f=np.ones(c.shape[:2],np.float32); r=10
    for q in range(r): f[q]*=q/r; f[-1-q]*=q/r; f[:,q]*=q/r; f[:,-1-q]*=q/r
    return c*f[...,None]+G*(1-f[...,None]),cm
S={"neutrino":("Neutrino 2000",dict(back="turn1-neutrino-back",front="turn1-neutrino-front",left="turn2-neutrino-left",right="turn2-neutrino-right",top="turn2-neutrino-top",bottom="turn2-neutrino-bottom"),{"iso-back":"turn3-neutrino-iso-back-1","iso-front":"turn3-neutrino-iso-front-2","tq-back":"turn1-neutrino-tq-back","tq-front":"turn2-neutrino-tq-front"}),
"dragonfly":("Dragonfly wings",{k:f"turn{n}-dragonfly-{k}" for k,n in dict(back=1,front=1,left=2,right=2,top=1,bottom=1).items()},{"iso-back":"turn1-dragonfly-iso-back","iso-front":"turn2-dragonfly-iso-front","tq-back":"turn3-dragonfly-tq-back-2","tq-front":"turn3-dragonfly-tq-front-1"}),
"hummingbird":("Hummingbird wings",dict(back="turn1-hummingbird-back",front="turn3-hummingbird-front-1",left="turn1-hummingbird-left",right="turn1-hummingbird-left|m",top="turn2-hummingbird-top",bottom="turn2-hummingbird-bottom"),{"iso-back":"turn1-hummingbird-iso-back","iso-front":"turn2-hummingbird-iso-front","tq-back":"turn1-hummingbird-tq-back","tq-front":"turn2-hummingbird-tq-front"}),
"helmet":("Helmet",dict(front="turn1-helmet-front",back="turn2-helmet-back",left="turn1-helmet-right|m",right="turn1-helmet-right",top="turn1-helmet-top",bottom="turn1-helmet-bottom"),{"iso-front":"turn1-helmet-iso-front","iso-back":"turn2-helmet-iso-back","tq-front":"turn1-helmet-tq-front","tq-back":"turn1-helmet-tq-back"})}
if "neutrino": N2={"neutrino":{"back":"Left side","front":"Right side","left":"Muzzle end","right":"Grip end"}}
F=lambda n,b=False: ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),n)
W=3000; PAD=60
def rows(items,maxw,gap=70):
    out=[];r=[];w=0
    for t in items:
        if r and w+gap+t[1].shape[1]>maxw: out.append(r); r=[];w=0
        w+=(gap if r else 0)+t[1].shape[1]; r.append(t)
    return out+[r]
for it,(title,o,a) in S.items():
    C={k:cut(it,k,j.split("|")[0],j.endswith("|m")) for k,j in o.items()}; wd={k:c.shape[1]*cm for k,(c,cm) in C.items()}
    lay=[["front","back"],["left","right","top","bottom"]] if it in("dragonfly","hummingbird") else [list(o)[:4],["top","bottom"]] if it=="helmet" else [["back","front"],["left","right","top","bottom"]]
    pxcm=min((W-2*PAD-70*(len(r)-1))/sum(wd[k] for k in r) for r in lay); pxcm=min(pxcm,min(1/cm for c,cm in C.values())*1.15)
    H=[]
    rs=lambda c,s: cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    for r in lay: H.append([(k,rs(C[k][0],C[k][1]*pxcm)) for k in r])
    A={k:cut(it,k,j)[0] for k,j in a.items()}; h=560; sc=[min(h/c.shape[0],1.25) for c in A.values()]; tot=sum(c.shape[1]*s for c,s in zip(A.values(),sc)); q=min(1,(W-2*PAD-210)/tot); H.append([(k,rs(c,s*q)) for (k,c),s in zip(A.items(),sc)])
    hs=[max(c.shape[0] for _,c in r) for r in H]; T=150; Y=T+sum(h+110 for h in hs)+90
    im=np.full((Y,W,3),G,np.uint8); lab=[]; y=T
    for r,h in zip(H,hs):
        gap=(W-2*PAD-sum(c.shape[1] for _,c in r))/(len(r)+1); x=PAD+gap
        for k,c in r:
            yy=y+(h-c.shape[0])//2; xx=int(x); c=np.clip(c,0,255); im[yy:yy+c.shape[0],xx:xx+c.shape[1]]=c.astype(np.uint8); lab.append((xx+c.shape[1]//2,y+h+18,N2.get(it,{}).get(k,N[k]))); x+=c.shape[1]+gap
        y+=h+110
    p=Image.fromarray(im[...,::-1]); d=ImageDraw.Draw(p); d.text((PAD,36),title,font=F(64,True),fill=(28,28,28))
    for x,yy,t in lab: d.text((x,yy),t,font=F(34),fill=(28,28,28),anchor="ma")
    u=10 if it!="neutrino" else 5; u=50 if it in("dragonfly","hummingbird") else u; L=int(u*pxcm); d.rectangle((PAD,Y-60,PAD+L,Y-52),fill=(28,28,28)); d.text((PAD+L+20,Y-78),f"{u} cm, for the straight-on views",font=F(32),fill=(28,28,28))
    p.save(f"turn/sheet-{it}.png"); print(it,p.size,round(pxcm,2)); p.convert("RGB").resize((1500,int(Y/2))).save(f"turn/sheet-{it}.jpg",quality=92)
