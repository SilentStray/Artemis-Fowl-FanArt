"""D-131: Foaly 1 (recipe fm-1a-1) slimmed slightly at the jaw, chin and neck. Moves pixels only. Run before foalyfinal.py."""
import cv2,numpy as np
W="local-assets/AF-004/debut/concepts-1/";a=cv2.imread(W+"jobs/fm-1a-1/01.png");H,Wd=a.shape[:2];yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32)
g=lambda cx,cy,sx,sy:np.exp(-((xx-cx)**2/(2*sx**2)+(yy-cy)**2/(2*sy**2)))
k=1.0;dx=k*(26*g(375,690,75,95)-14*g(720,700,55,85));dy=k*(-20*g(590,810,120,45))
cv2.imwrite(W+"trial/foaly1-slim-2.png",cv2.remap(a,xx-dx,yy-dy,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
