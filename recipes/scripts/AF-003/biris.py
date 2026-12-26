import cv2,numpy as np,json,hashlib
H=lambda p:hashlib.sha256(open(p,"rb").read()).hexdigest(); E=[]
for k,l in((35,"A"),(50,"B"),(65,"C")):
    p=f"jobs/m1-{k}/01.png"; I=cv2.imread(p); f=I.astype(np.float32); m=((f[...,0]-f[...,2]>14)&(f.max(2)<150)).astype(np.uint8); z=np.zeros_like(m); z[340:420,250:350]=1; z[320:400,410:520]=1; m=cv2.morphologyEx(m*z,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,L,st,_=cv2.connectedComponentsWithStats(m); keep=[i for i in range(1,n) if st[i,4]>250]; print(l,"iris areas",[st[i].tolist() for i in keep]); assert len(keep)==2
    a=cv2.GaussianBlur(np.isin(L,keep).astype(np.float32),(0,0),1.0)[...,None]; g=f.mean(2,keepdims=True); c=g+(f-g)*.42
    for i in keep:  # pupil: a little darker toward the middle so it reads as a real eye
        x,y,w,h,_=st[i]; yy,xx=np.mgrid[:I.shape[0],:I.shape[1]]; r=np.hypot(xx-(x+w/2),yy-(y+h/2-1))/(w/2); c=np.where((r<1.1)[...,None]&(g<90),c*np.clip(.55+.75*(r-.3),.55,1.05)[...,None],c)
    o=f"concepts/butler-mix-{l}.png"; O=np.clip(f*(1-a)+c*a,0,255).round().astype(np.uint8); cv2.imwrite(o,O); E.append(cv2.resize(O[320:420,230:530],None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)); json.dump({"file":o,"sha256":H(o),"from":p,"from_sha256":H(p),"status":"candidate, not approved","mix":f"{100-k}% face 6, {k}% face 4","iris":"blue toned down by script biris.py"},open(o.replace(".png",".json"),"w"),indent=2)
cv2.imwrite("trial/m1-eyes2.jpg",np.vstack(E))
for n,p,b in(("6","jobs/f2-6/01.png",(150,20)),("A","concepts/butler-mix-A.png",(150,20)),("B","concepts/butler-mix-B.png",(150,20)),("C","concepts/butler-mix-C.png",(150,20)),("4","jobs/f2-4/01.png",(200,65))):
    x,y=b; cv2.imwrite(f"trial/s-{n}.png",cv2.imread(p)[y:y+860,x:x+680])
