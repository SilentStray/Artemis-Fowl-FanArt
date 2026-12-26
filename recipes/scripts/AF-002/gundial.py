"""Ribbed dial of the isometric back view copied from the second try of the same angle, aligned on the panel's corners."""
import cv2,numpy as np
a,b=[cv2.imread(f'jobs/turn4-neutrino-iso-back-{t}/01.png') for t in(1,2)]; o=np.float32([40,380])
A=np.float32([(592,252),(655,517),(768,232),(882,215),(790,425)])/2.5+o; B=np.float32([(617,265),(672,533),(795,243),(900,215),(808,440)])/2.5+o
H=np.linalg.lstsq(np.c_[B,np.ones(5)],A,rcond=None)[0].T; print(H.round(3)); w=cv2.warpAffine(b,H,(1024,1024),flags=cv2.INTER_CUBIC).astype(np.float32)
P=np.float32([(596,250),(745,190),(765,222),(880,200),(893,260),(850,408),(800,435),(655,522),(645,420),(632,310)])/2.5+o; m=np.zeros((1024,1024),np.uint8); cv2.fillPoly(m,[P.astype(np.int32)],255); m=cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5))),(0,0),2.2)[...,None]/255.
r=m[...,0]>.1; k=np.median(a[r],0)/np.median(w[r],0); w=np.clip(w*k,0,255); c=(a*(1-m)+w*m).astype(np.uint8); cv2.imwrite('jobs/tv-neutrino-iso-back/01.png',c); cv2.imwrite('trial/gunab.jpg',cv2.resize(c[330:760,30:560],None,fx=2.4,fy=2.4,interpolation=cv2.INTER_CUBIC))
