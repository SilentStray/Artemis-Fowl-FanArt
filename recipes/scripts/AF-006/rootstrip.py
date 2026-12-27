import sys; sys.path.insert(0,".")
import cv2,numpy as np,strip
W="../AF-006/debut/concepts-1/"; I=[cv2.imread(W+f) for f in("sheet/rs-body-front-4.png","trial/root-command-v1.png","sheet/rs-body-left-2.png","sheet/rs-body-right-4.png","sheet/rs-body-back-2.png")]
def head(i):  # top of the hair: first row, 60 px wide or more, that differs from the backdrop of that row
    f=cv2.GaussianBlur(i,(0,0),3).astype(np.float32); bg=f[:,60:200].mean(1,keepdims=True); d=(abs(f-bg).max(-1)>16)[:,500:1300].sum(1); return next(y for y in range(20,900) if (d[y:y+12]>60).all())
F=[strip.fig(i) for i in I]; T={n:(head(i),F[n][1]+F[n][3]-head(i)) for n,i in enumerate(I)}; print("tops",T)
for n,t in((0,136),(4,120)): T[n]=(t,F[n][1]+F[n][3]-t)
S=strip.strip(I,97,"root-strip.png",gap=190,top=T); cv2.imwrite("build/root-chk.jpg",cv2.resize(S,None,fx=.35,fy=.35,interpolation=cv2.INTER_AREA))
