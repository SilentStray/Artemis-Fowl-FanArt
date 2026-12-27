"""Root's sheet views: the garbled gold acorn is taken out and the exact approved one (rootacorn.py) drawn in its place, 2x canvas. Angry face: flat red softened to a flush."""
import cv2,numpy as np
W="local-assets/AF-006/debut/concepts-1/"; src=open(W+"trial/rootacorn.py",encoding="utf-8").read(); exec(src[:src.index("def go(")])
def acorn(k,box,wid,sq=1.,rot=0,inp=None):
    I=cv2.imread(W+f"jobs/{k}/01.png") if inp is None else inp; x,y,w,h=box; r=I[y:y+h,x:x+w]; hsv=cv2.cvtColor(r,cv2.COLOR_BGR2HSV); g=((hsv[...,1]>125)&(hsv[...,2]>75)&(hsv[...,0]<32)).astype(np.uint8)
    g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,st,ce=cv2.connectedComponentsWithStats(g); j=1+np.argmax(st[1:,4]); bx=st[j]; c=(x+bx[0]+bx[2]/2,y+bx[1]+bx[3]/2)
    M=np.zeros(I.shape[:2],np.uint8); M[y:y+h,x:x+w]=(l==j)*255; e=max(9,int(bx[3]*.22))|1; M=cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(e,e)))
    J=cv2.inpaint(I,M,5,cv2.INPAINT_TELEA).astype(np.float32); G=I.astype(np.float32)-cv2.GaussianBlur(I,(0,0),3); J+=np.clip(np.roll(G,(int(bx[3]*1.5),0),(0,1)),-9,9)*(cv2.GaussianBlur(M,(0,0),1)[...,None]/255.)
    J=cv2.resize(np.clip(J,0,255).astype(np.uint8),None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    wd=wid or bx[3]*.92; s=wd*2/69; D=np.float32([[s*sq,0],[0,s]]); t=np.deg2rad(rot); A=np.float32([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])@D; T=np.float32(c)*2-A@np.float32([57.5,42]); F=np.hstack([A,T[:,None]]).astype(np.float32); z=(J.shape[1],J.shape[0])
    a=np.clip(cv2.warpAffine(m,F,z,flags=cv2.INTER_CUBIC),0,1); p=np.clip(cv2.warpAffine(gold,F,z,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255); o=max(2,int(s*2)); sh=cv2.GaussianBlur(np.roll(a,(o*2,o),(0,1)),(0,0),1.5*o)[...,None]
    J*=1-.5*sh; a=a[...,None]; J=J*(1-a)+p*a*.95; J=np.clip(J,0,255).astype(np.uint8); cv2.imwrite(W+f"sheet/{k}.png",J); print(k,"acorn",[round(v) for v in c],bx[2:4]); return J,c,wd
def plain(k): J=cv2.resize(cv2.imread(W+f"jobs/{k}/01.png"),None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4); cv2.imwrite(W+f"sheet/{k}.png",J); return J
def flush(k):
    I=cv2.imread(W+f"jobs/{k}/01.png"); lab=cv2.cvtColor(I,cv2.COLOR_BGR2LAB).astype(np.float32); a,b=lab[...,1]-128,lab[...,2]-128; m0=np.clip((a-16)/14,0,1); m0=cv2.GaussianBlur(m0,(0,0),2)
    na=np.minimum(a,16+(a-16)*.42); nb=np.maximum(b,14+.18*b); lab[...,1]=128+a*(1-m0)+na*m0; lab[...,2]=128+b*(1-m0)+nb*m0; lab[...,0]+=7*m0; return cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
if __name__=="__main__":
    o=[]; v=lambda r,cw:o.append(cv2.resize(r[0][max(0,int(2*r[1][1]-cw)):int(2*r[1][1]+cw),max(0,int(2*r[1][0]-cw)):int(2*r[1][0]+cw)],(480,480)))
    v(acorn("rs-body-front-4",(515,300,52,62),36),160); v(acorn("rs-body-left-2",(393,298,42,60),34,.62,0),160); plain("rs-body-right-4")  # seen edge-on: its own small acorn stays
    v(acorn("rs-head-front-4",(700,760,125,140),100),330); v(acorn("rs-head-left-4",(485,800,95,135),96,.68),330); v(acorn("rs-head-angry-3",(660,940,135,160),108,inp=flush("rs-head-angry-3")),330); v(acorn("rs-head-smile-3",(675,930,140,160),112),330)
    [plain(k) for k in("rs-body-back-2","rs-body-tqback-4","rs-head-back-3","rs-head-tqback-3")]
    a=cv2.resize(cv2.imread(W+"sheet/rs-head-angry-3.png")[:1960],(502,480)); o.append(a[:,:480]); u=cv2.imread("characters/AF-006-julius-root/references/debut/root-debut-v1-command-uniform.png"); print("approved",u.shape); h,w=u.shape[:2]
    cv2.imwrite(W+"rsv.jpg",np.vstack([np.hstack(o[:3]),np.hstack(o[3:6])])); cv2.imwrite(W+"rsu.jpg",cv2.resize(u[:int(h*.55)],None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
