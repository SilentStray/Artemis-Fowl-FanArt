import cv2,numpy as np
from scipy.interpolate import RBFInterpolator
from PIL import Image,ImageDraw,ImageFont
A=cv2.imread("references/locked-face-v2-E.png"); B=cv2.imread("references/locked-face-v3-age12.png"); h,w=A.shape[:2]
P=[((335,397),(342,365)),((497,395),(486,362)),((388,360),(388,333)),((442,358),(432,333)),((272,372),(283,340)),((565,370),(546,340)),((412,505),(411,468)),((393,500),(393,462)),((431,500),(428,462)),((363,568),(367,527)),((470,566),(461,525)),((415,568),(414,525)),((415,597),(414,553)),((415,673),(418,628)),((212,375),(228,345)),((638,375),(615,343)),((255,508),(280,468)),((585,510),(560,468)),((400,43),(410,48)),((440,203),(436,197)),((305,612),(313,595)),((540,610),(538,592)),((415,735),(420,735)),((325,803),(325,798)),((515,810),(522,797)),((185,770),(195,755)),((660,770),(655,750))]
P+= [((x,y),(x,y)) for x,y in((0,0),(w,0),(0,h),(w,h),(w//2,0),(w//2,h),(0,400),(w,400))]
a=np.array([p for p,_ in P],float); b=np.array([q for _,q in P],float); gy,gx=np.mgrid[0:h+8:8,0:w+8:8]; g=np.c_[gx.ravel(),gy.ravel()].astype(float)
f=RBFInterpolator(a,b-a,smoothing=2)(g).reshape(gx.shape+(2,)).astype(np.float32); yy,xx=np.mgrid[:h,:w].astype(np.float32); F=cv2.remap(f,xx/8,yy/8,cv2.INTER_LINEAR)
Bw=cv2.remap(B,xx+F[...,0],yy+F[...,1],cv2.INTER_CUBIC); dis=cv2.DISOpticalFlow_create(2); dis.setFinestScale(1); G=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY); d=cv2.GaussianBlur(dis.calc(G(A),G(Bw),None),(0,0),4); print("fine adjustment px, mean/99%",np.hypot(d[...,0],d[...,1]).mean().round(1),np.percentile(np.hypot(d[...,0],d[...,1]),99).round(1))
F=cv2.remap(F,xx+d[...,0],yy+d[...,1],cv2.INTER_LINEAR)+d   # E pixel -> matching pixel in 3
def cross(t):
    # position in the cross -> E pixel, solved by iteration
    X,Y=xx.copy(),yy.copy()
    for _ in range(25): q=cv2.remap(F,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); X=xx-t*q[...,0]; Y=yy-t*q[...,1]
    q=cv2.remap(F,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); ea=cv2.remap(A,X,Y,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(float); eb=cv2.remap(B,X+q[...,0],Y+q[...,1],cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(float); return np.clip(ea*(1-t)+eb*t,0,255).astype(np.uint8)
I=[("E",A)]
for t in(.35,.5,.65): r=cross(t); cv2.imwrite(f"trial/cross-{int(t*100)}.png",r); I.append((f"{ {35:'X: more E',50:'Y: half and half',65:'Z: more 3'}[int(t*100)]}",r))
I.append(("3",B)); f=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",30); S=Image.new("RGB",(2600,790),"white"); D=ImageDraw.Draw(S)
for i,(t,m) in enumerate(I): S.paste(Image.fromarray(m[...,::-1]).crop((130,20,702,820)).resize((512,716),Image.LANCZOS),(i*522,60)); D.text((i*522+6,12),t,fill="black",font=f)
S.save("sheets/a4-cross.jpg",quality=95)
