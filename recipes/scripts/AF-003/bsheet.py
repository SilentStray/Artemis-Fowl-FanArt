"""Body sheet (python bsheet.py body) and line-up (python bsheet.py lineup)."""
import cv2,numpy as np,json,hashlib,os,sys
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter as GF
H=lambda p:hashlib.sha256(open(p,"rb").read()).hexdigest(); F=lambda s,b=1: ImageFont.truetype("C:/Windows/Fonts/"+("arialbd.ttf" if b else "arial.ttf"),s)
BG=np.array([160,155,151.])
def figure(p):
    """Figure mask, top and sole rows, middle column, and the picture with an evened-out background."""
    a=np.asarray(Image.open(p).convert("RGB")).astype(np.float32); h,w=a.shape[:2]
    ch=a.max(2)-a.min(2); side=np.r_[a[:,:40].reshape(-1,3),a[:,-40:].reshape(-1,3)]; bg=np.median(side,0); bch=float(bg.max()-bg.min())
    m=((a.mean(2)<bg.mean()-55)|(ch>bch+24)|(a.min(2)>205)).astype(np.uint8); m[int(h*.86):][(a[int(h*.86):].mean(2)>95)]=0
    m=cv2.morphologyEx(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m); m=(l==1+s[1:,4].argmax()).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(1-m,connectivity=4); m[np.isin(l,[i for i in range(1,n) if s[i,4]<2500])]=1
    ys=np.where(m.sum(1)>3)[0]; xs=np.where(m[ys.min():ys.min()+200].sum(0)>0)[0]
    q=(256,round(256*h/w)); sm=cv2.resize(a,q,interpolation=cv2.INTER_AREA); f=cv2.dilate((cv2.resize(m.astype(np.float32),q,interpolation=cv2.INTER_AREA)>.01).astype(np.uint8),np.ones((5,5)))>0; wt=(~f).astype(np.float32); den=GF(wt,9); lo=np.stack([GF(sm[...,j]*wt,9)/np.maximum(den,1e-4) for j in range(3)],-1); lo=np.where(den[...,None]>1e-3,lo,bg); lo=cv2.resize(lo.astype(np.float32),(w,h))
    k=1-cv2.GaussianBlur(m.astype(np.float32),(0,0),1.0)[...,None]; out=np.clip(a*(1+(BG/np.maximum(lo,1)-1)*k),0,255).astype(np.uint8); return m,ys.min(),ys.max(),int((xs.min()+xs.max())/2),Image.fromarray(out)
def put(S,p,cm,px,cx,base,width):
    m,yt,yb,hx,im=figure(p); z=cm*px/(yb-yt); w=int(width/z); c=im.crop((hx-w//2,0,hx-w//2+w,im.height)).resize((width,round(im.height*z)),Image.LANCZOS); oy=round(base-yb*z); x0=max(0,-(hx-w//2))*z; x1=min(width,(im.width-(hx-w//2))*z)
    cut=max(0,-oy); c=c.crop((0,cut,width,min(c.height,S.height-80-oy))); r=np.clip(np.minimum(np.arange(width)-x0,x1-1-np.arange(width))/40,0,1); v=np.clip(np.minimum(np.arange(c.height),np.arange(c.height)[::-1])/40,0,1)
    S.paste(c,(cx-width//2,max(0,oy)),Image.fromarray((np.minimum(r[None],v[:,None])*255).astype(np.uint8))); print(p,"rows",yt,yb,"scale",round(z,3)); return {"file":p,"sha256":H(p),"height_cm":cm,"figure_px":int(yb-yt)}
def ruler(d,x,base,px,top,step=10,big=50):
    for cm in range(0,top+1,step):
        y=base-cm*px; d.line((x,y,x+(65 if cm%big==0 else 35),y),fill=(30,30,30),width=3); d.text((x-12,y),str(cm),fill=(30,30,30),font=F(28,0),anchor="rm")
    d.line((x,base,x,base-top*px),fill=(30,30,30),width=3)

def body(V,o):
    S=Image.new("RGB",(3900,2000),tuple(int(x) for x in BG)); d=ImageDraw.Draw(S); base=1850; px=1540/208; info={}
    for i,(t,p) in enumerate(V):
        info[t]=put(S,p,208,px,600+i*725,base,740); d.text((600+i*725,1950),t,fill=(18,18,18),font=F(44),anchor="mm")
    ruler(d,130,base,px,200); y=base-208*px; d.line((130,y,3840,y),fill=(95,95,95),width=2); d.text((118,y),"208",fill=(30,30,30),font=F(28),anchor="rm")
    d.text((60,45),"Domovoi Butler, book 1",fill=(30,30,30),font=F(72)); d.text((60,135),"208 cm (6 ft 10 in): our choice, the books say almost seven feet  ·  plain black suit, boots, watch  ·  draft for approval",fill=(30,30,30),font=F(38,0)); done(S,o,info,"sole to top of head, every view scaled to the same height")
def lineup(front,o):
    sys.path.insert(0,"trial"); S=Image.new("RGB",(2600,2300),tuple(int(x) for x in BG)); d=ImageDraw.Draw(S); base=2120; px=1820/208; info={}
    R=os.path.abspath("../../../AF-002/debut/concepts-1"); src=open(os.path.join(os.environ["TEMP"],"af","pair5.py"),encoding="utf-8").read().split('fig("holly-side"')[0]; here=os.getcwd(); os.chdir(R); ns={}; exec(src,ns); os.chdir(here)
    P=ns["S"]; info["Holly Short"]=ns["info"]["holly-front"]; info["Artemis"]=ns["info"]["artemis-front"]; k=px/ns["PX"]
    info["Butler"]=put(S,front,208,px,1900,base,1000)
    for cx,(x0,x1) in((560,(480,960)),(1130,(990,1690))):
        c=P.crop((x0,0,x1,1925)); c=c.resize((round(c.width*k),round(c.height*k)),Image.LANCZOS); w=c.width; r=np.clip(np.minimum(np.arange(w),np.arange(w)[::-1])/40,0,1); S.paste(c,(cx-w//2,round(base-ns["base"]*k)),Image.fromarray((np.repeat(r[None],c.height,0)*255).astype(np.uint8)))
    ruler(d,150,base,px,200)
    for cm,cx,t,s in((91.44,560,"Holly Short","91.44 cm"),(146,1130,"Artemis, age 12","146 cm"),(208,1900,"Butler","208 cm")):
        y=base-cm*px; d.line((cx-190,y,cx+190,y),fill=(80,80,80),width=2); d.text((cx+200,y),s,fill=(18,18,18),font=F(34),anchor="lm"); d.text((cx,2225),t,fill=(18,18,18),font=F(44),anchor="mm")
    d.text((60,45),"Holly Short, Artemis Fowl II and Butler, same scale",fill=(18,18,18),font=F(60)); d.text((60,125),"Holly: from the books  ·  Artemis: our estimate  ·  Butler: our choice, the books say almost seven feet  ·  draft for approval",fill=(30,30,30),font=F(34,0)); done(S,o,info,"all three at one scale")
def done(S,o,info,note):
    assert not os.path.exists(o),o; S.save(o); S.resize((S.width//2,S.height//2),Image.LANCZOS).save(o.replace(".png","-small.jpg"),quality=93); json.dump({"sheet":o,"sha256":H(o),"status":"draft, not approved","measured":note,"sources":info},open(o.replace(".png",".json"),"w"),indent=2); print(o)
if __name__=="__main__":
    j="jobs/{}/01.png".format
    if sys.argv[1]=="body": body([(t,j(p)) for t,p in zip(("Front","Three-quarter","Left","Right","Back"),sys.argv[3:])],sys.argv[2])
    else: lineup(j(sys.argv[3]),sys.argv[2])
