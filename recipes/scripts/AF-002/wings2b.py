"""D-096 step 2: correct Gnommish LEPRECON painted on the tank of the sharpened Dragonfly (same method as wingfin.py); Hummingbird saved as is."""
import sys; sys.path.insert(0,"trial")
import cv2,numpy as np,hgnom,hbadge
D=cv2.imread("jobs/up-df2/01.png"); G=[cv2.resize(hgnom.glyph(c),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC) for c in "LEPRECON"]; G=[cv2.dilate(cv2.copyMakeBorder(g,12,12,12,12,cv2.BORDER_CONSTANT),np.ones((18,18),np.uint8)) for g in G]; h0=300; G=[cv2.resize(g,(int(g.shape[1]*h0/g.shape[0]),h0),interpolation=cv2.INTER_AREA) for g in G]; gap=58
tw=sum(g.shape[1] for g in G)+gap*7; ink=np.zeros((h0,tw),np.float32); x=0
for g in G: ink[:,x:x+g.shape[1]]=g/255.; x+=g.shape[1]+gap
k=2.25; x0,y0,x1,y1=[int(v*k) for v in(908,452,1028,552)]; S=4; yy,xx=np.mgrid[y0*S:y1*S,x0*S:x1*S].astype(np.float32); xx/=S*k; yy/=S*k
lx,rx=921.5,1015.5; q=(xx-lx)/(rx-lx); wdt=rx-lx; hh=1.45*wdt*h0/tw; yc=496-1.5*q; th=np.clip((yy-yc)/49,-.98,.98); vv=np.arcsin(th)*49/hh+.5; bow=9*(1-np.sqrt(1-th**2)); uu=(xx+bow-lx)/wdt
lab=cv2.remap(ink,uu*(tw-1),vv*(h0-1),cv2.INTER_LINEAR,borderValue=0); A=cv2.resize(lab,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA); r=np.s_[y0:y1,x0:x1]; R=D[r].astype(np.float32); lum=cv2.GaussianBlur(R.mean(2),(0,0),7)
rng=np.random.default_rng(4); wear=cv2.GaussianBlur(rng.random(A.shape).astype(np.float32),(0,0),1.6); wear=(wear-wear.mean())/wear.std(); tex=R.mean(2)/np.maximum(lum,1); wa=np.clip(1-.55*np.clip(wear-1.15,0,1)*2,0,1); a=(A*.93*wa)[...,None]; paint=np.float32((150,196,214))[None,None]*np.clip(lum/80,.5,1.1)[...,None]*(.75+.25*tex)[...,None]
D[r]=np.clip(R*(1-a)+paint*a,0,255).round(); cv2.imwrite("trial/dragonfly-v4.png",D); cv2.imwrite("trial/hummingbird-v4.png",cv2.imread("jobs/up-hb2/01.png"))
c=D[int(430*k):int(560*k),int(800*k):int(1090*k)]; cv2.imwrite("trial/w.jpg",np.vstack([cv2.resize(D,(1728,864),interpolation=cv2.INTER_AREA),cv2.resize(c,(1728,775),interpolation=cv2.INTER_CUBIC)]))
