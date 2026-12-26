"""D-096 step 1: Hummingbird wt2-hb-techneco without wing lights; Dragonfly wt2-df-techwear2 with the garbled letters taken off the tank. Then both are upscaled (ah_wingup)."""
import cv2,numpy as np
h=cv2.imread("jobs/wt2-hb-techneco/01.png"); m=np.zeros(h.shape[:2],np.uint8)
for a,b in(((252,161),(303,184)),((1219,189),(1268,166))): cv2.line(m,a,b,255,9,cv2.LINE_8)
# along the band the material is the same, so each light pixel is taken from the band just past the light's ends
o=h.astype(np.float32).copy()
for a,b in(((252,161),(303,184)),((1219,189),(1268,166))):
    a,b=np.array(a,float),np.array(b,float); n=int(np.hypot(*(b-a))); d=(b-a)/n; p=np.array([-d[1],d[0]]); yy,xx=np.mgrid[0:h.shape[0],0:h.shape[1]].astype(np.float32); u=(xx-a[0])*d[0]+(yy-a[1])*d[1]; v=(xx-a[0])*p[0]+(yy-a[1])*p[1]
    s=lambda U:cv2.remap(h,(a[0]+U*d[0]+v*p[0]).astype(np.float32),(a[1]+U*d[1]+v*p[1]).astype(np.float32),cv2.INTER_CUBIC).astype(np.float32)
    t=np.clip(u/n,0,1)[...,None]; f=s(np.full_like(u,-3.))*(1-t)+s(np.full_like(u,n+3.))*t; w=((u>-2)&(u<n+2)&(abs(v)<7.5)).astype(np.float32); w=cv2.GaussianBlur(w,(0,0),.9)[...,None]; o=o*(1-w)+f*w
cv2.imwrite("trial/hb-nolight.png",np.clip(o,0,255).astype(np.uint8))
d=cv2.imread("jobs/wt2-df-techwear2/01.png").astype(np.float32); x0,x1,y0,y1=913,1013,476,503; up=cv2.GaussianBlur(d[y0-5:y0-1,x0:x1].mean(0,keepdims=True),(9,1),3); dn=cv2.GaussianBlur(d[y1+1:y1+5,x0:x1].mean(0,keepdims=True),(9,1),3); t=np.linspace(0,1,y1-y0)[:,None,None]
src=d[y1+2:y1+2+(y1-y0),x0:x1]; det=src-cv2.GaussianBlur(src,(0,0),4); f=up*(1-t)+dn*t+det*.9; w=np.zeros((y1-y0,x1-x0),np.float32); w[2:-2,2:-2]=1; w=cv2.GaussianBlur(w,(0,0),1.5)[...,None]; d[y0:y1,x0:x1]=d[y0:y1,x0:x1]*(1-w)+f*w
D=np.clip(d,0,255).astype(np.uint8); cv2.imwrite("trial/df-blank.png",D); H=cv2.imread("trial/hb-nolight.png")
z=lambda i,x,y,w,hh:cv2.resize(i[y:y+hh,x:x+w],(1000,int(hh*1000/w)),interpolation=cv2.INTER_CUBIC)[:445]
cv2.imwrite("trial/w.jpg",np.vstack([np.hstack([z(D,800,430,290,130),z(H,560,100,420,190)]),np.hstack([z(H,200,140,300,134),z(H,1080,140,300,134)])]))
