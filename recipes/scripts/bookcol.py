import numpy as np, hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from skimage.color import rgb2lab,lab2rgb
from scipy.ndimage import gaussian_filter as G
src=Path("references/locked-face-soft.png"); im=Image.open(src).convert("RGB"); a=np.asarray(im).astype(np.float64)/255; L=rgb2lab(a); o=L.copy()
h,w=L.shape[:2]; yy,xx=np.mgrid[:h,:w].astype(float); s=lambda e0,e1,x:(lambda t:t*t*(3-2*t))(np.clip((x-e0)/(e1-e0),0,1))
eye=np.zeros((h,w))
for cx,cy,lid in((331,396,389),(492,393,388.5)):
    r=np.hypot(xx-cx,yy-cy); eye=np.maximum(eye,(1-s(15.8,18,r))*s(lid-1,lid+1.5,yy))
eye*=1-.85*s(72,85,L[...,0])                       # keep the light reflections
iris=s(12,34,o[...,0]); L[...,1]=L[...,1]*(1-eye)+eye*(iris*(0+.35*(o[...,1]+4))); L[...,2]=L[...,2]*(1-eye)+eye*iris*(-19+.55*(o[...,2]-4)); L[...,0]-=eye*iris*.20*o[...,0]
C=np.hypot(o[...,1],o[...,2]); warm=s(-3,0,o[...,1]+.6*o[...,2])
hair=(1-s(24,37,G(o[...,0],1.2)))*np.maximum(warm,1-s(10,16,o[...,0]))*(1-s(395,420,yy)); from PIL import ImageFilter
fm=Image.new("L",(w,h),0); ImageDraw.Draw(fm).polygon([(262,262),(330,222),(400,212),(480,206),(535,222),(552,262),(574,330),(584,440),(246,440),(246,330)],fill=255)
hair*=1-np.asarray(fm.filter(ImageFilter.GaussianBlur(9)))/255.; hair=G(hair,1.0)
L[...,1]*=1-.8*hair; L[...,2]=L[...,2]*(1-.85*hair)-1.0*hair; L[...,0]*=1-.24*hair
m=np.maximum(eye,hair)[...,None]; out=np.where(m>.004,np.clip(lab2rgb(L),0,1),a); u=(out*255+.5).astype(np.uint8); orig=np.asarray(im); u[m[...,0]<=.004]=orig[m[...,0]<=.004]
p=Path("references/candidate-face-book-colours.png"); Image.fromarray(u).save(p)
ch=(u!=orig).any(2); ch[:,:]=ch; print("changed %.1f%%"%(100*ch.mean()),"mid-face changed outside irises:",int((ch&(eye<=.004))[318:700,250:575].sum()),"sha",hashlib.sha256(p.read_bytes()).hexdigest(),"locked",hashlib.sha256(src.read_bytes()).hexdigest()[:16])
f=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",26); N=Image.fromarray(u); S=Image.new("RGB",(1680,1310),"white"); d=ImageDraw.Draw(S)
for i,(t,x) in enumerate((("Your locked face",im),("Book colours: deep blue eyes, black hair",N))):
    S.paste(x,(i*848,42)); d.text((i*848+8,6),t,fill="black",font=f); S.paste(x.crop((270,350,560,430)).resize((832,230),Image.LANCZOS),(i*848,1076))
S.save("sheets/t4-book-colours.jpg",quality=95)
