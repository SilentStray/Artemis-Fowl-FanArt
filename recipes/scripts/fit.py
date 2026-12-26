import cv2,numpy as np
z=np.load("blender/t4/flat.npz"); D=z["depth"]; c=z["c"]; H=float(z["H"])
A=cv2.imread("references/locked-face-soft.png"); B=cv2.imread("blender/t4/flat.png")[:,:,:3]
cl=cv2.createCLAHE(3,(8,8)); g=lambda x:cl.apply(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)); sf=cv2.SIFT_create(6000,contrastThreshold=.012)
ka,da=sf.detectAndCompute(g(A),None); kb,db=sf.detectAndCompute(g(B),None); M=[m for m,n in cv2.BFMatcher().knnMatch(db,da,k=2) if m.distance<.8*n.distance]
P=[];Q=[]
for m in M:
    x,y=kb[m.queryIdx].pt; d=D[min(399,int(y/4)),min(399,int(x/4))]
    if np.isfinite(d): P.append((c[0]+(x/1600-.5)*H,d,c[2]-(y/1600-.5)*H)); Q.append(ka[m.trainIdx].pt)
P=np.array(P,np.float64);Q=np.array(Q,np.float64); X=np.c_[P[:,0],-P[:,2],P[:,1]]; print("matches",len(P)); best=None
for f in(900,1100,1300,1600,2000,2600,3500,5000):
    K=np.array([[f,0,416],[0,f,512],[0,0,1.]]); ok,r,t,i=cv2.solvePnPRansac(X,Q,K,None,reprojectionError=8,iterationsCount=20000,flags=cv2.SOLVEPNP_EPNP)
    if not ok or i is None: continue
    i=i[:,0]; r,t=cv2.solvePnPRefineLM(X[i],Q[i],K,None,r,t); e=np.linalg.norm(cv2.projectPoints(X[i],r,t,K,None)[0][:,0]-Q[i],axis=1); print(f,len(i),"mean px",e.mean().round(2),"rot deg",np.degrees(r.ravel()).round(1),"t",t.ravel().round(2))
    k=(len(i),-e.mean())
    if best is None or k>best[0]: best=(k,f,r,t,i)
_,f,r,t,i=best; np.savez("blender/t4/cam.npz",f=f,r=r,t=t); K=np.array([[f,0,416],[0,f,512],[0,0,1.]])
# warp photo into the orthographic front view for a visual check
jj,ii=np.meshgrid(np.arange(400),np.arange(400)); V=np.stack([c[0]+((jj+.5)/400-.5)*H,-(c[2]-((ii+.5)/400-.5)*H),np.nan_to_num(D)],-1).reshape(-1,3); q=cv2.projectPoints(V.astype(np.float64),r,t,K,None)[0].reshape(400,400,2).astype(np.float32); q[~np.isfinite(D)]=-1
W=cv2.remap(A,cv2.resize(q[...,0],(1600,1600)),cv2.resize(q[...,1],(1600,1600)),cv2.INTER_CUBIC); s=np.s_[0:950,330:1270]; cv2.imwrite("sheets/_fit.jpg",np.hstack([B[s],W[s],cv2.addWeighted(B[s],.5,W[s],.5,0)]))
