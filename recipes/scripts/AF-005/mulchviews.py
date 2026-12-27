"""D-151: gives every new Mulch body view the owner's chosen proportions 3 (head .64, body .67), same row-by-row resize as mulchsize.py. Works at any size."""
import cv2,numpy as np,sys; sys.path.insert(0,".")
from lineup import mask
def ver(M,mm,cx,s=.64,b=.67,y0=300,y1=520):
    H0,W0=M.shape[:2]; f=H0/1152; y=np.arange(H0); t=np.clip((y-y0*f)/((y1-y0)*f),0,1); t=t*t*(3-2*t); sv=s+(1-s)*t; sh=s+(b-s)*t
    oy=np.concatenate([[0],np.cumsum(sv)[:-1]]); oy+=H0-oy[-1]-1; Y=np.arange(H0); sy=np.interp(Y,oy,y,left=0); w=np.interp(sy,y,sh)
    mx=(cx+(np.arange(W0)[None]-cx)/w[:,None]).astype(np.float32); my=np.repeat(sy[:,None],W0,1).astype(np.float32); r=lambda i:cv2.remap(i,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    a,m=r(M),r(mm); m[:max(0,int(oy[0]))]=0; return a,m
if __name__=="__main__":
    J="../AF-005/debut/concepts-1/jobs/"; T=[]
    for n in("front-1","front-2","left-1","left-2","right-1","right-2","back-1","back-2","tqback-1","tqback-2"):
        M=cv2.imread(J+f"mz-body-{n}/01.png"); m=mask(M); c=np.where((m>128).any(0))[0]; r=np.where((m>128).any(1))[0]; a,k=ver(M,m,(c[0]+c[-1])/2); g=k>128; R=np.where(g.any(1))[0]; C=np.where(g.any(0))[0]; print(n,"source rows",r[0],r[-1],"width cm at 91:",round(91*(C[-1]-C[0])/(R[-1]-R[0]),1))
        q=(k[...,None]/255.); v=(a*q+np.array([158,163,168])*(1-q)).astype(np.uint8)[R[0]-5:,:].copy(); v=cv2.resize(v,(int(v.shape[1]*800/v.shape[0]),800),interpolation=cv2.INTER_AREA); d=max(0,(v.shape[1]-500)//2); v=v[:,d:d+500].copy(); cv2.putText(v,n,(8,28),0,.8,(0,0,0),2); T.append(v)
    w=min(x.shape[1] for x in T); T=[x[:,:w] for x in T]; cv2.imwrite("build/mulch-views.jpg",np.vstack([np.hstack(T[::2]),np.hstack(T[1::2])]))
