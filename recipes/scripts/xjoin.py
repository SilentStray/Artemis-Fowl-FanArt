import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
I=[("E",cv2.imread("references/locked-face-v2-E.png"))]
for t,n,chin in((35,"X: more E",657),(50,"Y: half and half",650),(65,"Z: more 3",643)):
    a=cv2.imread(f"trial/cross-{t}.png"); b=cv2.imread(f"jobs/x1-collar-{t}/01.png"); h,w=a.shape[:2]; m=np.zeros((h,w),np.uint8)
    cv2.fillPoly(m,[np.array([(0,0),(w,0),(w,520),(600,520),(560,535),(536,575),(505,608),(465,chin-12),(416,chin+1),(368,chin-12),(326,605),(298,570),(275,530),(235,520),(0,520)],np.int32)],255)
    k=cv2.GaussianBlur(m,(0,0),5)[...,None]/255.; face=np.s_[300:600,300:530]; print(t,"repair shifted the face by",np.round(cv2.phaseCorrelate(a[face].mean(2),b[face].mean(2))[0],2),"mean difference",np.abs(a[face].astype(float)-b[face]).mean().round(1))
    r=(a*k+b*(1-k)).astype(np.uint8); cv2.imwrite(f"references/candidate-cross-{t}.png",r); I.append((n,r))
I.append(("3",cv2.imread("references/locked-face-v3-age12.png"))); f=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",30); S=Image.new("RGB",(2600,790),"white"); D=ImageDraw.Draw(S)
for i,(t,m) in enumerate(I): S.paste(Image.fromarray(m[...,::-1]).crop((130,20,702,820)).resize((512,716),Image.LANCZOS),(i*522,60)); D.text((i*522+6,12),t,fill="black",font=f)
S.save("sheets/a5-cross.jpg",quality=95)
