"""Puts single body views on one backdrop at one scale with a ruler (cm). Holly: net lines of the older suit views softened to the approved uniform (D-093)."""
import cv2,numpy as np,os
R="../../"; OUT="build/"
def fig(i):
    s=cv2.resize(i,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).astype(np.float32); h,w=s.shape[:2]; L=s[:,:w//14].mean(1,keepdims=True); Q=s[:,-w//14:].mean(1,keepdims=True); t=np.linspace(0,1,w)[None,:,None]; m=(abs(s-(L*(1-t)+Q*t)).max(-1)>30).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m); k=1+np.argmax(st[1:,4]); x,y,ww,hh=st[k][:4]; return [int(v*4) for v in(x,y,ww,hh)]
def strip(imgs,cm,out,H=2600,gap=150,top=None,step=10,ups=1):
    P=[]
    for n,i in enumerate(imgs):
        x,y,w,h=fig(i); 
        if top and n in top: y,h=top[n]
        k=H/h; m=int(gap/k); a=i[:, max(0,x-m):x+w+m]; a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); y0=int(y*k); T=170; Bt=150; c=np.zeros((T+H+Bt,a.shape[1],3),np.float32); a=a.astype(np.float32); s0=y0-T; idx=np.clip(np.arange(T+H+Bt)+s0,0,a.shape[0]-1); c=a[idx]; P.append(c); print("fig",n,(x,y,w,h),round(k,3))
    ref=np.median(np.concatenate([np.concatenate([p[:,:20],p[:,-20:]],1) for p in P],1),1,keepdims=True); ref=cv2.GaussianBlur(ref,(1,301),60).reshape(ref.shape); Z=[]
    for p in P:
        w=p.shape[1]; L=cv2.GaussianBlur(np.median(p[:,:24],1,keepdims=True),(1,201),40).reshape(-1,1,3); Q=cv2.GaussianBlur(np.median(p[:,-24:],1,keepdims=True),(1,201),40).reshape(-1,1,3); t=np.linspace(0,1,w)[None,:,None]; Z.append(p+(ref-(L*(1-t)+Q*t)))
    rl=np.repeat(ref,230,1); S=np.concatenate([rl]+Z+[np.repeat(ref,60,1)],1); S=np.clip(S,0,255).astype(np.uint8).copy(); b=170+H; px=H/cm
    ink=(40,40,40) if S.mean()>110 else (190,190,190)
    cv2.line(S,(170,170),(S.shape[1]-30,170),ink,2,cv2.LINE_AA); cv2.imwrite(OUT+out,S); xs=[]; x=230
    for p in P: xs.append(round(100*(x+p.shape[1]/2)/S.shape[1],1)); x+=p.shape[1]
    print(out,S.shape,"labels",xs); return S
def soft(i):
    f=i.astype(np.float32); lab=cv2.cvtColor(i,cv2.COLOR_BGR2LAB).astype(np.float32); s=cv2.resize(i,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); med=cv2.resize(cv2.medianBlur(s,21),(i.shape[1],i.shape[0]),interpolation=cv2.INTER_LINEAR).astype(np.float32); ml=cv2.cvtColor(med.astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32); g=((ml[...,1]<131)&(ml[...,2]>134)&(ml[...,0]<125)).astype(np.float32); g=cv2.GaussianBlur(cv2.erode(g,np.ones((7,7))),(0,0),4); d=lab[...,0]-ml[...,0]; hi=np.clip(d,0,None)*((lab[...,1]<133)); lab[...,0]-=hi*.62*g; lab[...,2]-=0; return cv2.cvtColor(np.clip(lab,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
def holly():
    H=R+"local-assets/AF-002/debut/concepts-1/trial/"; I=[cv2.imread(H+f"body-{v}-v4.png") for v in("front","tq","left","right","back")]; a=cv2.imread(H+"uniform-final-v1.png")
    p=np.int32([(480+x*1.3333,500+y*1.3333) for x,y in((497,312),(524,258),(556,256),(554,292),(541,300),(522,316))]); m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[p],255); m=cv2.GaussianBlur(m,(0,0),4)[...,None]/255.; I=[soft(i) for i in I]; I[0]=(I[0]*(1-m)+a*m).astype(np.uint8)
    S=strip(I,91.44,"holly-body.png",gap=235); f=cv2.resize(I[0][500:2100,480:1580],(825,1200),interpolation=cv2.INTER_AREA); cv2.imwrite("build/holly-chk.jpg",np.hstack([f,cv2.resize(S,(int(S.shape[1]*1200/S.shape[0]),1200),interpolation=cv2.INTER_AREA)]))
if __name__=="__main__": holly()
