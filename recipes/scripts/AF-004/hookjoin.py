"""H3 horns on the locked face + only the foil hat from each try. No model."""
import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
s1="trial/h3-join1.png"; K8=cv2.imread(s1); K=K8.astype(np.float32); h,w=K.shape[:2]
def poly(p,f): m=np.zeros((h,w),np.float32); cv2.fillPoly(m,[np.array(p)],1.,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),f)[...,None]
top=[(330,60),(880,60),(860,200),(815,275),(812,395),(785,392),(764,345),(728,300),(690,278),(560,262),(505,275),(470,306),(405,326),(372,392),(285,400),(288,300),(330,215)]
wide=[(0,0),(w,0),(w,640),(812,640),(792,560),(785,470),(778,385),(757,330),(725,295),(690,272),(560,255),(505,270),(470,300),(405,318),(372,390),(352,470),(345,560),(335,640),(0,640)]
L=[("1","neat cuffs","cuffs-1",top),("2","thin straps","narrow-1",top),("3","twisted ties","twist-2",top),("4","spiral wrap","spiral-1",wide),("5","folded over","fold-1",top),("6","messy, homemade","messy-2",top)]
S=Image.new("RGB",(2710,1790),(38,43,41)); d=ImageDraw.Draw(S); f=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",48)
for i,(n,t,k,p) in enumerate(L):
    N=cv2.imread(f"jobs/d1-{k}/01.png").astype(np.float32); y0=N[:80].reshape(-1,3); sat=N.max(2,keepdims=True)-N.min(2,keepdims=True); off=np.median(K[:80].reshape(-1,3),0)-np.median(y0,0); N=N+off*np.clip((30-sat)/15,0,1)
    m=poly(p,5); O=np.clip(K*(1-m)+N*m,0,255).astype(np.uint8); q=f"trial/hook-{n}.png"; cv2.imwrite(q,O); print(n,k,"offset",off.round(1),"face changed",(np.abs(O.astype(int)-K8).max(2)>3)[400:900,410:735].sum())
    im=Image.open(q).crop((40,40,1024,960)).resize((880,823),Image.LANCZOS); x,y=15+(i%3)*900,15+(i//3)*895; S.paste(im,(x,y)); d.text((x+12,y+830),f"{n}   {t}",fill=(235,235,230),font=f)
S.save("sheets/foaly-hooked-hat-v1.png"); S.resize((1626,1074),Image.LANCZOS).save("trial/hk.jpg",quality=93)
