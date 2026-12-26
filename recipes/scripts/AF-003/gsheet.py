"""Weapons sheet: python trial/gsheet.py out.png derringer-job"""
import sys; sys.path.insert(0,"trial"); from bsheet import *
def even(p):
    a=np.asarray(Image.open(p).convert("RGB")).astype(np.float32); h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w]/np.array([h,w],float)[:,None,None]
    e=np.zeros((h,w),bool); e[:45]=e[-45:]=True; e[:,:45]=e[:,-45:]=True
    med=np.median(a[e],0); ok=e&(np.abs(a-med).max(2)<30); A=np.stack([np.ones_like(x),x,y,x*x,y*y,x*y],-1)
    fit=np.stack([A@np.linalg.lstsq(A[ok],a[...,c][ok],rcond=None)[0] for c in range(3)],-1); return np.clip(a*BG/fit,0,255).astype(np.uint8)
def cell(S,p,cx,cy,W,Hh,fill=.92):
    a=even(p); df=np.abs(a.astype(np.float32)-BG).max(2)>34; m=cv2.morphologyEx(df.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); ys=np.where(m.sum(1)>2)[0]; xs=np.where(m.sum(0)>2)[0]
    z=min(W*fill/(xs.max()-xs.min()),Hh*fill/(ys.max()-ys.min()),1.25); im=Image.fromarray(a); mx,my=(xs.min()+xs.max())/2,(ys.min()+ys.max())/2
    x0,x1=max(0,mx-W/2/z),min(im.width,mx+W/2/z); y0,y1=max(0,my-Hh/2/z),min(im.height,my+Hh/2/z); c=im.crop(tuple(map(round,(x0,y0,x1,y1)))); c=c.resize((round(c.width*z),round(c.height*z)),Image.LANCZOS)
    r=np.minimum(np.arange(c.width),np.arange(c.width)[::-1]); v=np.minimum(np.arange(c.height),np.arange(c.height)[::-1]); k=np.clip(np.minimum(r[None],v[:,None])/30,0,1)
    S.paste(c,(round(cx-(mx-x0)*z),round(cy-(my-y0)*z)),Image.fromarray((k*255).astype(np.uint8))); print(p,"scale",round(z,2)); return {"file":p,"sha256":H(p)}
I=[("g1-pistol-1","Sig Sauer nine-millimetre","“in his shoulder holster”",700,620,1240,760),
("g2-knives-2","Two throwing knives","“shrike-throwing knives in his boots”",1900,620,900,760),
(sys.argv[2],"Two-shot pistol","“a derringer two-shot up his sleeve”",3100,620,560,480),
("g2-watch-2","Watch with a hidden wire","“garrotte wire in his watch”",700,1560,900,760),
("g1-grenades-1","Three stun grenades","“concealed in various pockets”",1800,1560,1000,760),
("g3-cosh-1","Cosh","“ball-bearing cosh stuffed down his shirt”",3000,1560,960,760),
("g2-rifle-1","Dart rifle","“specially tooled for a Kenyan ivory hunter”, with a “starlight scope”",1950,2530,2700,800)]
if __name__=="__main__":
    S=Image.new("RGB",(3900,3150),tuple(int(x) for x in BG)); d=ImageDraw.Draw(S); info={}
    for p,t,q,cx,cy,W,Hh in I: info[t]=cell(S,f"jobs/{p}/01.png",cx,cy,W,Hh)
    for p,t,q,cx,cy,W,Hh in I: y=cy+(430 if cy<2000 else 420); d.text((cx,y),t,fill=(18,18,18),font=F(44),anchor="mm"); d.text((cx,y+52),q,fill=(45,45,45),font=F(34,0),anchor="mm")
    d.text((60,45),"Domovoi Butler, book 1 weapons",fill=(30,30,30),font=F(72)); d.text((60,135),"Not to scale with each other  ·  the books name these but hardly describe them, so the designs are ours  ·  draft for approval",fill=(30,30,30),font=F(38,0))
    done(S,sys.argv[1],info,"Quotes from AF-B1 9/20, 9/22 and 12/73. Designs are our choices.")
