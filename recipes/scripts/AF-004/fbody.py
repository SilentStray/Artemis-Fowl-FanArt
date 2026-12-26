"""Foaly's body sheet from the locked pictures (D-081). Views are only cropped and scaled so the top of the head stands at 130 cm (our choice, D-040)."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
F=lambda n,b=False: ImageFont.truetype("C:/Windows/Fonts/"+("segoeuib.ttf" if b else "segoeui.ttf"),n)
# job, label, crop x0..x1 (2688 scale), top of hat y, ground y
V=[("up-body-front","Front",(690,1920),165,2490),("up-body-tq","Three-quarter",(540,2290),165,2540),("up-body-side","Side",(300,2440),110,2555),("up-body-tqb","Three-quarter back",(530,2220),130,2470),("b5-back-1","Back",(780,1890),195,2500)]
H=1500; TOP=330; G=np.array([135,138,140.]); PAD=90; ims=[]
for j,l,(x0,x1),t,g in V:
    i=cv2.imread(f"jobs/{j}/01.png"); i=cv2.resize(i,(2688,2688),interpolation=cv2.INTER_CUBIC) if i.shape[0]!=2688 else i
    i=i.astype(np.float32); y0,y1=max(0,t-160),2688; c=i[y0:y1,x0:x1]; e=np.concatenate([c[:,:30],c[:,-30:]],1); row=cv2.GaussianBlur(np.median(e,1)[:,None],(1,0) if 0 else (1,201),40); c=np.clip(c*(G[None,None]/row),0,255)
    f=H/(g-t); c=cv2.resize(c,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); ims.append((c,l,int((t-y0)*f)))
W=sum(c.shape[1] for c,_,_ in ims)+2*PAD+30*(len(ims)-1); HH=TOP+H+330; im=np.full((HH,W,3),G,np.float32); x=PAD; lab=[]
for c,l,ty in ims:
    y=TOP-ty; h=min(c.shape[0],HH-y); w=c.shape[1]; a=np.ones((h,w),np.float32); r=45
    k=np.linspace(0,1,r); a[:,:r]*=k; a[:,-r:]*=k[::-1]; a[:r]*=k[:,None]; a[-r:]*=k[::-1][:,None]; a=a[...,None]; im[y:y+h,x:x+w]=im[y:y+h,x:x+w]*(1-a)+c[:h]*a; lab.append((x+w//2,l)); x+=w+30
p=Image.fromarray(np.clip(im,0,255).astype(np.uint8)[...,::-1]); d=ImageDraw.Draw(p); k=(25,25,25)
d.text((PAD,50),"Foaly, book 1: body",font=F(84,True),fill=k); d.text((PAD,165),"About 130 cm to the top of the head (our choice, the books give no height)",font=F(42),fill=k)
for cm in range(0,131,10):
    y=TOP+H-cm*H/130; L=50 if cm%50==0 else 28; d.line((20,y,20+L,y),fill=k,width=4)
    if cm in(0,50,100,130): d.text((20,y-46),str(cm),font=F(34),fill=k)
for x,l in lab: d.text((x,HH-90),l,font=F(48),fill=k,anchor="ma")
p.save("sheets/foaly-debut-body-sheet-v1.png"); print(p.size); p.convert("RGB").resize((2000,int(2000*HH/W))).save("trial/fbody.jpg",quality=92)
