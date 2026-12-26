"""D-128: Artemis = face of 2b (al-2-2) + hair of 6 (am-soft-wide-2) + eye colour of 3 (am-full-thin-1). Joined in code; the face of 2b is untouched below the forehead except the iris colour."""
import cv2,numpy as np
W="local-assets/AF-001/debut/concepts-1/";J=W+"jobs/"
a,b,c=[cv2.imread(J+k+"/01.png").astype(np.float32) for k in("al-2-2","am-soft-wide-2","am-full-thin-1")];H,Wd=a.shape[:2]
yy,xx=np.mgrid[0:H,0:Wd].astype(np.float32)
up=14*np.clip((400-yy)/140,0,1);up=up*up*(3/14)/up.clip(1e-6)*14/3 if False else 14*(lambda t:t*t*(3-2*t))(np.clip((410-yy)/150,0,1))
hw=cv2.remap(b,xx-6,yy+up,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
# seam: across the forehead, dipping through the temple hair on both sides
sx=[0,200,262,300,360,420,480,540,580,640,831];sy=[330,330,335,300,285,280,285,300,330,330,330];seam=np.interp(np.arange(Wd),sx,sy)[None,:]
m=np.clip((seam+14-yy)/28,0,1);m=m*m*(3-2*m);m=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)
# tone match: forehead skin and backdrop separately, soft
f=(slice(285,325),slice(330,500));g=(slice(250,330),slice(60,170));g2=(slice(250,330),slice(680,780));med=lambda i,s:np.median(i[s].reshape(-1,3),0)
print("skin",med(a,f).round(),med(hw,f).round(),"back",med(a,g).round(),med(hw,g).round(),med(a,g2).round(),med(hw,g2).round())
lum=hw.mean(2);skin=np.clip((lum-95)/40,0,1)*((xx>255)&(xx<585)&(yy>190));skin=cv2.GaussianBlur(skin.astype(np.float32),(0,0),4)[...,None];hw=hw+(med(a,f)-med(hw,f))*skin
out=a*(1-m[...,None])+hw*m[...,None]
def iris(i,cx,cy,r=19):
    L=cv2.cvtColor(np.clip(i,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32);d=np.hypot(xx-cx,yy-cy);q=(d<r)&(L[...,2]<(122 if i is not c else 116));return L,q
E1=[];ref=[]
for cx,cy in((330,428),(490,418)):L,q=iris(c,cx,cy);print("ref iris",q.sum(),L[q].mean(0).round(1),np.argwhere(q).mean(0).round());ref.append(L[q])
R=np.vstack(ref);Lo=cv2.cvtColor(np.clip(out,0,255).astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32)
for cx,cy in((336,411),(494,408)):
    L,q=iris(a,cx,cy);print("2b iris",q.sum(),L[q].mean(0).round(1),np.argwhere(q).mean(0).round());P=L[q]
    n=cv2.morphologyEx(q.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)).astype(np.float32);w=cv2.GaussianBlur(n,(0,0),1.1)[...,None]
    t=Lo.copy();t[...,0]=(t[...,0]-P[:,0].mean())*1.15+R[:,0].mean()*.92+P[:,0].mean()*.08;t[...,1]+=R[:,1].mean()-P[:,1].mean();t[...,2]+=R[:,2].mean()-P[:,2].mean()
    hi=np.clip((Lo[...,0]-150)/40,0,1)[...,None];w=w*(1-hi);Lo=Lo*(1-w)+t*w
new=cv2.cvtColor(np.clip(Lo,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR).astype(np.float32)
e=np.zeros((H,Wd),np.float32);[cv2.circle(e,p,26,1,-1) for p in((336,411),(494,408))];e=cv2.GaussianBlur(e,(0,0),2)[...,None];out=out*(1-e)+new*e
out=np.clip(out,0,255).astype(np.uint8);cv2.imwrite(W+"trial/artemis-mix.png",out)
k=lambda i:np.clip(i,0,255).astype(np.uint8)[20:700,140:700];z=lambda i:cv2.resize(np.clip(i,0,255).astype(np.uint8)[370:450,280:560],(1120,320),interpolation=cv2.INTER_CUBIC)
cv2.imwrite("local-assets/night-2026-12-26/_ag.jpg",np.vstack([np.hstack([k(i) for i in(a,b,c,out)]),np.hstack([z(c),z(out)])]))
