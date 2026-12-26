# Builds the name tag from the alphabet key printed in the owner's own book 1 copy (stays local, not committed).
import cv2,numpy as np,os
K=cv2.imread(os.path.join(os.environ["TEMP"],"af","gnom","b1-0.jpg"),0); s=1600/1568
BX=dict(C=(690,450,828,620),A=(225,445,408,617),P=(228,1322,326,1495),T=(1182,1291,1309,1510),I=(955,716,1082,896),N=(924,1010,1096,1184),S=(936,1316,1121,1486),H=(701,718,857,892),O=(1136,1046,1354,1174),R=(692,1313,821,1490))
def glyph(c):
    x0,y0,x1,y1=[int(v*s) for v in BX[c]]; g=255-K[y0:y1,x0:x1]; ys,xs=np.nonzero(g>100); return g[ys.min():ys.max()+1,xs.min():xs.max()+1]
def plate(bold=0,W=1100,Hh=460):
    y=np.linspace(0,1,Hh)[:,None]; x=np.linspace(0,1,W)[None]; b=205-26*y+10*np.sin(x*3.1); P=np.repeat(b[...,None],3,2).astype(np.float32); P+=np.random.default_rng(1).normal(0,2.2,(1,W,1)) if 0 else np.random.default_rng(1).normal(0,2.2,(Hh,1,1))
    ink=np.zeros((Hh,W),np.float32)
    for word,cy in(("CAPTAIN",128),("SHORT",332)):
        G=[glyph(c) for c in word]; z=.86; G=[cv2.resize(g,None,fx=z,fy=z,interpolation=cv2.INTER_AREA) for g in G]
        if bold: G=[cv2.dilate(cv2.copyMakeBorder(g,bold,bold,bold,bold,cv2.BORDER_CONSTANT),np.ones((bold,bold),np.uint8)) for g in G]
        if sum(g.shape[1] for g in G)+14*(len(G)-1)>W-70: f=(W-70-14*(len(G)-1))/sum(g.shape[1] for g in G); G=[cv2.resize(g,None,fx=f,fy=f,interpolation=cv2.INTER_AREA) for g in G]
        gap=min(46,(W-70-sum(g.shape[1] for g in G))/(len(G)-1)); x=(W-sum(g.shape[1] for g in G)-gap*(len(G)-1))/2
        for g in G: h,w=g.shape; yy=int(cy-h/2); xx=int(x); ink[yy:yy+h,xx:xx+w]=np.maximum(ink[yy:yy+h,xx:xx+w],g/255.); x+=w+gap
    hl=np.roll(ink,(3,3),(0,1)); P=P+22*np.clip(hl-ink,0,1)[...,None]; P=P*(1-.86*ink[...,None])+38*.86*ink[...,None]
    e=np.minimum(np.minimum(np.arange(W)[None],np.arange(W)[::-1][None]),np.minimum(np.arange(Hh)[:,None],np.arange(Hh)[::-1][:,None])); P+=np.where(e<10,18,0)[...,None]
    return np.clip(P,0,255)
def put(I,q,bold=9,gain=.94):
    P=plate(bold); Hh,W=P.shape[:2]; k=8; q=np.array(q,np.float32); x0,y0=(q.min(0)-6).astype(int); x1,y1=(q.max(0)+8).astype(int); M=cv2.getPerspectiveTransform(np.float32([(0,0),(W,0),(W,Hh),(0,Hh)]),(q-[x0,y0]).astype(np.float32)*k); sz=((x1-x0)*k,(y1-y0)*k)
    im=cv2.warpPerspective(P.astype(np.float32),M,sz,flags=cv2.INTER_AREA); a=np.zeros((Hh,W),np.float32); cv2.rectangle(a,(0,0),(W,Hh),1,-1); a=cv2.warpPerspective(a,M,sz); d=lambda v:cv2.resize(v,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA)
    sh=cv2.GaussianBlur(np.roll(a,(10,8),(0,1)),(0,0),7); R=I[y0:y1,x0:x1].astype(np.float32); R=R*(1-.55*d(sh)[...,None]); pm=d(im*a[...,None]); al=d(a)[...,None]; I[y0:y1,x0:x1]=np.clip(R*(1-al)+pm*gain,0,255).round()
if __name__=="__main__":
    cv2.imwrite("trial/tag-plate.png",plate()); out=[]
    # corners: top-left, top-right, bottom-right, bottom-left
    for k,src,dst,q in(("front","jobs/b1-front-2/01.png","references/body-front-v2.png",[(549,415.5),(621.5,418.5),(621,447),(549,444)]),
                       ("tq","references/approved-uniform-C-v5.png","concepts/holly-uniform-C-v6.png",[(582,408),(640,412.5),(640.5,438),(583,433.5)]),
                       ("left","jobs/b1-left-1/01.png","references/body-left-v2.png",[(464,403),(500,406),(496,431),(457,427.5)])):
        I=cv2.imread(src); B=I.copy(); put(I,q); assert not os.path.exists(dst) or os.environ.get("REDO"); cv2.imwrite(dst,I); n=np.argwhere(np.abs(I.astype(int)-B).max(2)>0); print(k,"changed",n.min(0)[::-1],n.max(0)[::-1])
        c=np.array(q).mean(0).astype(int); out.append(cv2.resize(I[c[1]-60:c[1]+60,c[0]-70:c[0]+70],(980,840),interpolation=cv2.INTER_CUBIC))
    cv2.imwrite("trial/tags.png",np.hstack(out))
    r=cv2.imread("jobs/b1-right-1/01.png")[700:1180,250:730]; cv2.imwrite("trial/pk-in.png",cv2.resize(r,(1152,1152),interpolation=cv2.INTER_LANCZOS4))
    l=cv2.imread("jobs/b1-left-1/01.png")[:,::-1]; cv2.imwrite("trial/pk-ref.png",cv2.resize(l[860:1180,1024-300-420+0:1024-300-420+320],(1152,1152),interpolation=cv2.INTER_LANCZOS4))
