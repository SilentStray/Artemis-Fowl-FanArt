"""Foaly new-face views (D-132): pixel patches only. Hair over the human ear (v5-tqb-1); pens from b6-tq-1 in the side view's pocket and its second pocket removed (b7-side-2)."""
import cv2,numpy as np
W=""; R=lambda n:cv2.imread(W+f"jobs/{n}/01.png").astype(np.float32)
def soft(s,P,f): m=np.zeros(s[:2],np.float32); cv2.fillPoly(m,[np.int32(P)],1); return cv2.GaussianBlur(m,(0,0),f)[...,None]
h=R("v5-tqb-1"); s=np.roll(h,(-6,-58),(0,1)); m=soft(h.shape,[(384,462),(400,456),(412,470),(410,500),(400,524),(380,532),(368,520),(372,490)],3.5); H=h*(1-m)+s*m; cv2.imwrite(W+"trial/v5-tqb-1-noear.png",H)
b=R("b7-side-2"); s=np.roll(b,(-62,5),(0,1)); m=soft(b.shape,[(248,374),(268,374),(268,446),(240,446),(243,410)],2.5); B=b*(1-m)+s*m
t=R("b6-tq-1"); x0,y0,x1,y1=560,350,630,396; c=t[y0:y1,x0:x1]; lab=cv2.cvtColor(c.astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32); d=np.median(lab[:8].reshape(-1,3),0); k=(np.abs(lab-d)*[.6,2,1.6]).max(-1)
al=np.clip((k-22)/16,0,1).astype(np.float32); sx=.74; A=np.float32([[sx,0,314],[sx*.10,1,345]]); size=(b.shape[1],b.shape[0]); C=cv2.warpAffine(c,A,size,flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); M=cv2.warpAffine(al,A,size,flags=cv2.INTER_LINEAR)
edge=np.zeros(b.shape[:2],np.float32); cv2.fillPoly(edge,[np.int32([(300,330),(385,330),(385,388),(374,387.5),(317,380.5),(300,379)])],1); M=(M*cv2.GaussianBlur(edge,(0,0),.6))[...,None]; B=B*(1-M)+C*M; cv2.imwrite(W+"trial/b7-side-2-pens.png",B)
