"""Foaly side view: b7-side-1 (one pocket, clean shirt edge) gets the open pocket with pens from trial/b7-side-2-pens.png. Pixel patch only."""
import cv2,numpy as np
W=""
a=cv2.imread(W+"jobs/b7-side-1/01.png"); s=cv2.imread(W+"trial/b7-side-2-pens.png")
k=1.2; P=np.int32([(341,350),(408,350),(413,380),(406,492),(350,499),(299,478),(306,440),(316,412),(327,385),(335,364)])  # right of the button strip
ps=np.array([334,419]); pd=np.array([355,437])          # pocket centres: source, target
A=np.float32([[k,0,pd[0]-k*ps[0]],[0,k,pd[1]-k*ps[1]]]); size=(a.shape[1],a.shape[0])
w=cv2.warpAffine(s,A,size,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[P],255)
x,y,ww,hh=cv2.boundingRect(m); o=cv2.seamlessClone(w,a,m,(x+ww//2,y+hh//2),cv2.NORMAL_CLONE)
cv2.imwrite(W+"trial/b7-side-1-pens.png",o)
print("mask box",x,y,ww,hh)
