import cv2,numpy as np
from PIL import Image
a=np.asarray(Image.open("references/x-side-l.png").convert("RGB")).astype(np.float32); b=np.asarray(Image.open("jobs/p1-side-l/01.png").convert("RGB")).astype(np.float32)
yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]; line=np.clip((yy-(605+(327-xx)*.74))/24+.5,0,1)
sm=[cv2.GaussianBlur(x,(0,0),2) for x in(a,b)]; print("bg",a[60:200,650:800].mean((0,1)),b[60:200,650:800].mean((0,1)),"cloth",b[800:900,350:500].mean((0,1)))
g=[x[...,1]-x[...,0] for x in sm]                       # backdrop is greenish, cloth is neutral/warm
f=((g[0]<4)|(g[1]<4)).astype(np.uint8); f[yy<380]=0; f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((9,9),np.uint8))
n,l,s,_=cv2.connectedComponentsWithStats(f); k=1+s[1:,4].argmax(); fig=cv2.GaussianBlur((l==k).astype(np.float32),(0,0),1.5)
m=(line*fig)[...,None]; o=(a*(1-m)+b*m+.5).astype(np.uint8); Image.fromarray(o).save("references/off-side-l-2.png")
d=np.abs(o.astype(int)-a.astype(int)).max(2); print("changed fraction",(d>0).mean(),"figure",s[k]); Image.fromarray(np.hstack([o,np.repeat((m*255).astype(np.uint8),3,2)])).save("sheets/_side.jpg",quality=92)
