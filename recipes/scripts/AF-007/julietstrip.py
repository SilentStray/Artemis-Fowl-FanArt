import sys; sys.path.insert(0,".")
import cv2,numpy as np,strip
W="../AF-007/debut/concepts-1/jobs/"; I=[cv2.imread(W+f"js-body-{f}/01.png") for f in("front-2","tqback-1","left-2","right-1","back-2")]
def ends(i):  # top of the hair and lowest shoe pixel against the backdrop of each row
    f=cv2.GaussianBlur(i,(0,0),2).astype(np.float32); bg=f[:,20:110].mean(1,keepdims=True); d=(abs(f-bg).max(-1)>22)[:,240:700].sum(1); y=[k for k in range(15,1520) if d[k]>18]; return y[0],y[-1]
def fig(i):
    f=cv2.GaussianBlur(i,(0,0),2).astype(np.float32); bg=f[:,20:110].mean(1,keepdims=True); m=(abs(f-bg).max(-1)>24)[60:1400]; x=np.where(m[:,150:760].sum(0)>25)[0]+150; a,b=ends(i); return [int(x[0]),a,int(x[-1]-x[0]),b-a]
strip.fig=fig; print([ends(i) for i in I]); S=strip.strip(I,168,"juliet-strip.png",gap=190); cv2.imwrite("build/juliet-chk.jpg",cv2.resize(S,None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA))
