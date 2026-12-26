"""Holly's face sheet with the locked face v4 (D-074). Hair colour and freckles of every view matched in code; the front view keeps the locked face pixel for pixel."""
import cv2,numpy as np,json,hashlib,os,sys
from PIL import Image,ImageDraw,ImageFont
lin=lambda b:(b.astype(np.float32)/255.)**2.2
out=lambda l:(np.clip(l,0,1)**(1/2.2)*255).round().astype(np.uint8)
g=lambda i:cv2.GaussianBlur(cv2.cvtColor(i,cv2.COLOR_BGR2GRAY),(0,0),3).astype(np.float32)
def warp(a,b): return cv2.findTransformECC(g(a),g(b),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,150,1e-6),None,5)[1]
def poly(P,s,k=1.6):
    m=np.zeros((1264,1024),np.uint8); cv2.fillPoly(m,[(np.array(P)*k).astype(np.int32)],255,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),s)/255.
os.makedirs("trial/fs6",exist_ok=True)
t=cv2.imread("trial/fv4f-tqr.png"); t0=cv2.imread("jobs/fv5-tqr-1/01.png"); Z=poly([(300,395),(400,385),(440,375),(535,390),(530,440),(480,455),(400,450),(320,450)],10); R=np.clip(cv2.GaussianBlur(lin(t),(0,0),.7)/np.maximum(cv2.GaussianBlur(lin(t0),(0,0),.7),1e-3),.2,1)
Hp=poly([(180,235),(200,150),(290,85),(400,85),(500,130),(555,215),(545,275),(400,265),(300,265),(230,245)],12)
for k in("determined","wry","annoyed","surprised","worried","angry","thinking"):
    b=cv2.imread(f"jobs/ex4-{k}/01.png"); M=cv2.invertAffineTransform(warp(t,b)); W=lambda i,v:cv2.warpAffine(i.astype(np.float32),M,(1024,1264),borderValue=v,flags=cv2.INTER_LINEAR)
    # t -> b coordinates
    M2=cv2.invertAffineTransform(M); W=lambda i,v:cv2.warpAffine(i.astype(np.float32),M2,(1024,1264),borderValue=v)
    h=W(Hp,0); lab=cv2.cvtColor(b,cv2.COLOR_BGR2LAB).astype(float); bg=((lab[...,0]>150)&(abs(lab[...,1]-128)<7)&(abs(lab[...,2]-128)<10)).astype(np.float32); nb=1-cv2.GaussianBlur(bg,(0,0),1.5); L=lin(b)
    c=h>.9; c0=Hp>.9; gain=np.clip(lin(t)[c0].mean(0)/L[c].mean(0),.8,1.4); q=L*(1+(h*nb)[...,None]*(gain-1)); r=W(R,(1,1,1)); z=W(Z,0)[...,None]; q*=1+z*(r**.75-1); cv2.imwrite(f"trial/fs6/{k}.png",out(q)); print(k,gain.round(2))
# front: suit warped under the untouched locked head
a=cv2.imread("references/locked-face-v4-front.png"); b=cv2.imread("jobs/fv6-front-suit/01.png"); M=warp(a,b); pad=150; Hh=1230
N=cv2.invertAffineTransform(M); N[1,2]+=pad; body=cv2.warpAffine(b,N,(1024,Hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
A=cv2.copyMakeBorder(a,pad,Hh-pad-1024,0,0,cv2.BORDER_REPLICATE); m=np.zeros((Hh,1024),np.uint8); P=[(0,0),(1024,0),(1024,pad+640),(735,pad+640),(722,pad+700),(672,pad+722),(656,pad+745),(640,pad+800),(560,pad+815),(470,pad+790),(400,pad+745),(352,pad+705),(330,pad+640),(0,pad+640)]
cv2.fillPoly(m,[np.array(P,np.int32)],255,cv2.LINE_AA); m=cv2.GaussianBlur(m,(0,0),3)[...,None]/255.
bgA=np.median(A[pad+600:pad+640,20:200].reshape(-1,3),0); bgB=np.median(body[pad+600:pad+640,20:200].reshape(-1,3),0); body=np.clip(body*(bgA/bgB),0,255); f=(A*m+body*(1-m)).round().astype(np.uint8)
yy,xx=np.mgrid[0:Hh,0:1024].astype(np.float32); u=xx/1024-.5; v=yy/Hh-.5; X=np.stack([np.ones_like(u),u,v,u*u,v*v,u*v],-1); E=np.zeros((Hh,1024),bool); E[pad+4:pad+22]=True; E[pad:pad+640,:150]=True; E[pad:pad+640,-150:]=True
fit=np.stack([X@np.linalg.lstsq(X[E],f[...,c][E].astype(np.float32),rcond=None)[0] for c in range(3)],-1); rng=np.random.default_rng(1); k=np.clip((pad+18-yy)/18,0,1)[...,None]; f=np.clip(f*(1-k)+(fit+rng.normal(0,1.0,(Hh,1024,1)))*k,0,255).round().astype(np.uint8)
cv2.imwrite("trial/fs6/front.png",f); print("face untouched",np.array_equal(f[pad+100:pad+600,330:740],a[100:600,330:740]))
cv2.imwrite("trial/fs6/left.png",cv2.imread("trial/fv4f-left.png")); cv2.imwrite("trial/fs6/right.png",cv2.imread("trial/fv4f-left.png")[:,::-1]); cv2.imwrite("trial/fs6/tqr.png",t); cv2.imwrite("trial/fs6/tql.png",t[:,::-1])
for v in("back","tqb"):
    b=cv2.imread(f"jobs/fv6-{v}-suit/01.png"); r=cv2.imread(f"trial/fv4f-{v}.png"); L=lin(b); s=(slice(120,400),slice(330,680)); q=np.clip(lin(r)[s].reshape(-1,3).mean(0)/L[s].reshape(-1,3).mean(0),.8,1.4); lab=cv2.cvtColor(b,cv2.COLOR_BGR2LAB).astype(float); w=np.clip((lab[...,1]-130)/6,0,1)*np.clip((520-np.arange(1264)[:,None])/60,0,1); i=out(L*(1+cv2.GaussianBlur(w,(0,0),2)[...,None]*(q-1))); e=cv2.GaussianBlur(np.repeat(np.median(i[2:14],0,keepdims=True).astype(np.uint8),80,0),(201,1),0); cv2.imwrite(f"trial/fs6/{v}.png",np.vstack([e,i[:-80]]))
# one backdrop grey for every picture
T=np.array([170.,172.,174.])
for p in os.listdir("trial/fs6"):
    i=cv2.imread("trial/fs6/"+p); c=np.vstack([i[20:220,10:110].reshape(-1,3),i[20:220,-110:-10].reshape(-1,3)]); k=T/np.median(c,0); lab=cv2.cvtColor(i,cv2.COLOR_BGR2LAB).astype(float); w=((lab[...,0]>140)&(abs(lab[...,1]-128)<7)&(abs(lab[...,2]-128)<10)).astype(np.uint8); n,l=cv2.connectedComponents(w); w=np.isin(l,[x for x in{l[5,5],l[5,-5]} if x]).astype(np.float32); w=cv2.GaussianBlur(w,(0,0),1.5)[...,None]; cv2.imwrite("trial/fs6/"+p,np.clip(i*(1+w*(k-1)),0,255).round().astype(np.uint8))
F=lambda s,b=1: ImageFont.truetype("C:/Windows/Fonts/"+("arialbd.ttf" if b else "arial.ttf"),s); H=lambda p:hashlib.sha256(open(p,"rb").read()).hexdigest(); D="trial/fs6/"
tag=sys.argv[1] if len(sys.argv)>1 else "draft for approval"; o=sys.argv[2] if len(sys.argv)>2 else "sheets/holly-debut-face-sheet-v6.png"
A=[("Front (locked face)","front"),("Three-quarter, left","tql"),("Three-quarter, right","tqr"),("Left","left"),("Right","right"),("Three-quarter back","tqb"),("Back","back")]
B=[(x,x.split()[0].lower()) for x in("Determined","Wry smile","Annoyed","Surprised","Worried","Angry","Thinking")]
S=Image.new("RGB",(3400,1540),(38,43,41)); d=ImageDraw.Draw(S); d.text((60,45),"Holly Short, book 1",fill=(240,240,236),font=F(72)); d.text((60,135),"Face and expressions  ·  hazel eyes, short auburn curls  ·  "+tag,fill=(180,186,182),font=F(38,0))
def row(items,y,g=20):
    w=(3280-g*(len(items)-1))//len(items); h=round(w*1.23)
    for i,(x_,p) in enumerate(items):
        im=Image.open(D+p+".png").convert("RGB"); W,h0=im.size; ch=min(h0,W*h/w)*(.88 if p=="front" else 1); cw=ch*w/h; cx={"tqr":.54,"tql":.46}.get(p,.54 if len(items)==7 and items is B else .5)*W; x0=min(max(cx-cw/2,0),W-cw); im=im.resize((w,h),Image.LANCZOS,box=(x0,60*(p=="front"),x0+cw,ch+60*(p=="front"))); x=60+i*(w+g); S.paste(im,(x,y)); d.text((x+w/2,y+h+34),x_,fill=(230,230,226),font=F(31),anchor="mm")
    return y+h
y=row(A,230); row(B,y+110)
if tag!="draft for approval": assert not os.path.exists(o)
S.save(o); S.resize((1700,770),Image.LANCZOS).save("trial/fs6.jpg",quality=93)
json.dump({"sheet":o,"sha256":H(o),"status":tag,"locked_face":"D-074","uniform":"D-055","sources":{t:{"file":D+p+".png","sha256":H(D+p+".png")} for t,p in A+B},"note":"Right and three-quarter left are mirrored from the other side."},open(o.replace(".png",".json"),"w"),indent=2)
