"""Owner's two picks in one helmet: shell, ear pieces, camera and lamps of hm4-slim-1; visor and mask of hm3-faint-2."""
import cv2,numpy as np
f=cv2.imread("jobs/hm3-faint-2/01.png").astype(np.float32); s=cv2.imread("jobs/hm4-slim-1/01.png").astype(np.float32); h,w=s.shape[:2]
P=np.array([(362,512),(975,512),(972,735),(905,800),(885,870),(805,985),(745,1080),(712,1132),(624,1132),(588,1080),(530,985),(450,870),(430,800),(364,735)],np.int32)
sx,sy=1.13,.99; M=np.float32([[sx,0,655-668*sx],[0,sy,553-512*sy]])
m=np.zeros((h,w),np.float32); cv2.fillPoly(m,[P],1.)
# match the mask's green to the slim shell
med=lambda i,b: np.median(i[b[1]:b[3],b[0]:b[2]].reshape(-1,3),0)
g=med(s,(540,220,770,320))/med(f,(600,260,740,360)); f=np.clip(f*g,0,255)
F=cv2.warpAffine(f,M,(w,h),flags=cv2.INTER_CUBIC); m=cv2.GaussianBlur(cv2.warpAffine(m,M,(w,h)),(0,0),2)[...,None]
o=np.clip(s*(1-m)+F*m,0,255).astype(np.uint8); cv2.imwrite("trial/helm-mix2.png",o); print("green gain",g.round(2))
