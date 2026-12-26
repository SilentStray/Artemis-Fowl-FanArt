import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
src=cv2.imread("jobs/r9-body-2/01.png"); h,w=src.shape[:2]; f=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",34); T=[]
def fg(im,thr=11):
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.float32); bg=cv2.GaussianBlur(np.repeat(np.median(np.concatenate([lab[:,40:200],lab[:,-200:-40]],1),1)[:,None],w,1),(0,0),9)
    m=(np.linalg.norm(lab-bg,axis=2)>thr).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m)
    return (l==1+np.argmax(s[1:,4])).astype(np.uint8)
for n,lab_ in(("waistcoat","1  With waistcoat"),("no-waistcoat","2  Without waistcoat")):
    im=cv2.imread(f"jobs/r10-{n}/01.png"); region=np.zeros((h,w),np.uint8); region[60:300,390:650]=1; cv2.fillPoly(region,[np.array([[430,300],[610,300],[555,336],[485,336]])],1)
    head=cv2.dilate(fg(src)&region,np.ones((3,3),np.uint8)); a=cv2.GaussianBlur(head.astype(np.float32),(0,0),2.2)[...,None]
    out=src*a+im*(1-a)
    lab=cv2.cvtColor((out/255).astype(np.float32),cv2.COLOR_BGR2LAB); L,A,B=cv2.split(lab)
    suit=(fg(im)>0)&(L<58)&(np.hypot(A,B)<9); suit[:330]=False; suit=cv2.morphologyEx(suit.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); suit=cv2.morphologyEx(suit,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8))
    suit[(np.hypot(A,B)>12)|(L>66)]=0; m=cv2.GaussianBlur(suit.astype(np.float32),(0,0),1.2)
    L*=1-.28*m; out=np.clip(cv2.cvtColor(cv2.merge([L,A,B]),cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8); cv2.imwrite(f"touch/body-{n}-v3.png",out)
    T.append((Image.fromarray(out[...,::-1]),lab_))
S=Image.new("RGB",(2048,1810),"white"); d=ImageDraw.Draw(S)
for i,(im,l) in enumerate(T): S.paste(im,(1024*i,50)); d.text((1024*i+20,6),l,fill="black",font=f)
S.save("sheets/body-options-v3.jpg",quality=94)
