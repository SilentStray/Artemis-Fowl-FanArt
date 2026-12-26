import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import label,binary_opening
F=lambda s,b=1: ImageFont.truetype("C:/Windows/Fonts/"+("arialbd.ttf" if b else "arial.ttf"),s)
W,Hh=3400,2000; top,base=330,1840; S=Image.new("RGB",(W,Hh),(203,202,197)); d=ImageDraw.Draw(S); P=base-top
for k,(n,t) in enumerate((("front","Front"),("three-quarter","Three-quarter"),("left","Left"),("right","Right"),("back","Back"))):
    im=Image.open({"right":"references/x-body-right.png","three-quarter":"jobs/v5-body-three-quarter/01.png","left":"references/x-body-left.png"}.get(n,f"jobs/v4-body-{n}/01.png")).convert("RGB"); a=np.asarray(im).astype(float); bg=np.median(np.r_[a[:,:60].reshape(-1,3),a[:,-60:].reshape(-1,3)],0)
    a2=a; m=binary_opening((a.mean(2)<bg.mean()-60),iterations=2); l,c=label(m); big=np.argmax(np.bincount(l.ravel())[1:])+1; ys,xs=np.where(l==big); y1=ys.max(); hx0=int(np.median(xs)); m2=np.isin(l,[i for i in range(1,c+1) if (l==i).sum()>1500]); y0=np.where(m2[:,hx0-200:hx0+200])[0].min(); 
    z=P/(y1-y0); from scipy.ndimage import gaussian_filter as G; import cv2; sm=cv2.resize(a.astype(np.float32),(256,440)); fg=cv2.resize((np.abs(a-bg).max(2)>38).astype(np.float32),(256,440))>.02; fg=cv2.dilate(fg.astype(np.uint8),np.ones((9,9)))>0; wt=(~fg).astype(np.float32); lo=np.stack([G(sm[...,i]*wt,14)/np.maximum(G(wt,14),1e-4) for i in range(3)],-1); lo=np.where(G(wt,14)[...,None]>1e-3,lo,bg); lo=cv2.resize(lo.astype(np.float32),(im.width,im.height)); im=Image.fromarray(np.clip(a*(np.array([203,202,197])/np.maximum(lo,1)),0,255).astype(np.uint8)); hx=int(np.median(xs)); w=int(600/z); c=im.crop((hx-w//2,0,hx-w//2+w,im.height)).resize((600,round(im.height*z)),Image.LANCZOS); x=300+k*620; oy=round(top-y0*z)
    c=c.crop((0,max(0,-oy)+0,600,min(c.height,Hh-90-oy))); mk=Image.new("L",c.size,0); g=np.zeros((c.height,600)); r=np.minimum(np.arange(600),np.arange(600)[::-1])/45; v=np.minimum(np.arange(c.height),np.arange(c.height)[::-1])/45; g=np.clip(np.minimum(r[None],v[:,None]),0,1)*255
    S.paste(c,(x,max(0,oy)),Image.fromarray(g.astype(np.uint8))); d.text((x+300,1950),t,fill=(40,40,40),font=F(44),anchor="mm"); print(n,"figure px",y1-y0)
for cm in range(0,151,10):
    y=base-cm/146*P; d.line((150,y,185 if cm%50 else 215,y),fill=(70,70,70),width=3); d.text((138,y),str(cm),fill=(70,70,70),font=F(28,0),anchor="rm")
d.line((150,base,150,base-150/146*P),fill=(70,70,70),width=3); d.line((225,top,W-60,top),fill=(140,140,140),width=2)
d.text((60,50),"Artemis Fowl II, age 12",fill=(30,30,30),font=F(72)); d.text((60,140),"146 cm (our estimate, not stated in the books)  ·  deep blue eyes, black hair  ·  draft for approval",fill=(70,70,70),font=F(38,0)); S.save("sheets/artemis-12-body-sheet-v2.png"); S.resize((1700,1000),Image.LANCZOS).save("sheets/_body2.jpg",quality=92)
