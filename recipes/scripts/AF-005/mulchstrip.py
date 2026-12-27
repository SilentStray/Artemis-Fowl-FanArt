"""Mulch's five body views (D-151 proportions 3) on one light backdrop, 91 cm to the top of the hair."""
import sys; sys.path.insert(0,".")
import cv2,numpy as np,strip,os
from lineup import mask
from mulchviews import ver
W="../AF-005/debut/concepts-1/jobs/"; ref=np.array([196,202,205],np.float32); J=[]; B=[]
for v in("front","tq","left","right","back"):
    i=cv2.imread(W+f"up-body-{v}/01.png"); o=cv2.imread(W+f"mz-body-{v}-1/01.png" if v!="tq" else W+"../references/body-3-final.png"); o=cv2.resize(o,(i.shape[1],i.shape[0]),interpolation=cv2.INTER_LANCZOS4)
    t=np.clip((np.arange(i.shape[0])/i.shape[0]-.36)/.08,0,1)[:,None,None]*.8; i=(i*(1-t)+o*t).clip(0,255).astype(np.uint8); cv2.imwrite(W+f"../trial/body-soft-{v}.png",i)   # the sharpener makes hairy skin look scaly: below the beard mostly the original
    mm=mask(i); c=np.where((mm>128).any(0))[0]; a,m=ver(i,mm,(c[0]+c[-1])/2); m=m.astype(np.float32)/255; H,w=m.shape
    r=np.where((m>.5).sum(1)>w*.05)[0]; q=np.where((m>.5).any(0))[0]; B.append([int(q[0]),int(r[0]),int(q[-1]-q[0]),int(r[-1]-r[0]+1)])
    f=a.astype(np.float32); al=np.clip((m-.35)/.5,0,1)[...,None]; inn=(m>.95).astype(np.float32); n=cv2.GaussianBlur(f*inn[...,None],(0,0),3)/np.maximum(cv2.GaussianBlur(inn,(0,0),3),1e-3)[...,None]; e=((m>.05)&(m<.95))[...,None]; fg=np.where(e,np.minimum(f,n+12),f)
    bg=np.full_like(f,1)*ref; sh=np.zeros((H,w),np.float32); cv2.ellipse(sh,(int((q[0]+q[-1])/2),int(r[-1]-14)),(int((q[-1]-q[0])*.52),34),0,0,360,.4,-1); bg*=1-cv2.GaussianBlur(sh,(0,0),26)[...,None]
    J.append(np.clip(fg*al+bg*(1-al),0,255).astype(np.uint8))
Q=iter(B); strip.fig=lambda i:next(Q)
S=strip.strip(J,91,"mulch-strip.png",gap=100); cv2.imwrite("build/mulch-chk.jpg",cv2.resize(S,(2400,round(S.shape[0]*2400/S.shape[1])),interpolation=cv2.INTER_AREA))
