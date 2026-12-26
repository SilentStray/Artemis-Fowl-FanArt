import sys,cv2,numpy as np
out=sys.argv[1]; T=[]
L=cv2.imread("references/locked-face-soft.png")[20:720,130:700]; T.append(cv2.resize(L,(400,491)))
for a in sys.argv[2:]:
    im=cv2.imread(a); lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(float); d=lab[...,0]<95; d[:, :150]=0; d[:, -150:]=0
    r=np.where(d.sum(1)>10)[0]; top,bot=r[0],r[-1]; cx=int(np.median(np.where(d[top:top+110])[1])); print(a.split("/")[-2] if "jobs" in a else a,"top",top,"bottom",bot,"height",bot-top)
    c=im[max(0,top-20):top+275,cx-120:cx+120]; T.append(cv2.resize(c,(400,491),interpolation=cv2.INTER_LANCZOS4))
cv2.imwrite(out,np.hstack(T),[1,93])
