import cv2,numpy as np
from scipy.optimize import least_squares
from scipy.interpolate import RBFInterpolator
from scipy.ndimage import gaussian_filter as G,map_coordinates
from skimage.color import rgb2lab,lab2rgb
z=np.load("blender/t4/flat.npz"); D=z["depth"]; c=z["c"]; H=float(z["H"])
LM=[((680,592),(331,397)),((911,590),(492,395)),((637,592),(298,403)),((727,594),(365,407)),((867,591),(458,404)),((956,592),(523,403)),((770,737),(392,501)),((819,738),(429,501)),((707,820),(354,562)),((883,821),(471,560)),((800,825),(410,562)),((797,855),(412,588)),((797,787),(412,543)),((800,966),(413,661)),((465,525),(207,383)),((540,736),(255,505)),((1150,528),(630,381)),((1075,740),(585,508))]
P=[]
for (x,y),_ in LM: P.append((c[0]+(x/1600-.5)*H,np.nanmedian(D[y//4-1:y//4+2,x//4-1:x//4+2]),c[2]-(y/1600-.5)*H))
P=np.array(P); Q=np.array([q for _,q in LM],float)
def pr(v,X):
    f,rx,ry,rz,tx,ty,tz=v; R=cv2.Rodrigues(np.array([rx,ry,rz]))[0]; Y=np.c_[X[:,0],-X[:,2],X[:,1]]@R.T+[tx,ty,tz]; return f*Y[:,:2]/Y[:,2:]+[416,512]
r=least_squares(lambda v:np.r_[(pr(v,P)-Q).ravel(),(v[0]-1500)/400],[1500,0,0,0,0,0,1.6],x_scale=[500,.1,.1,.1,.1,.1,1],loss="soft_l1",f_scale=4); e=np.linalg.norm(pr(r.x,P)-Q,axis=1); print("camera",r.x.round(3),"mean error px",e.mean().round(2),"max",e.max().round(1))
rb=RBFInterpolator(pr(r.x,P),Q-pr(r.x,P),kernel="thin_plate_spline",smoothing=3); V=np.load("blender/t4/verts.npz"); co,no,col,vis=(V[k] for k in("co","no","col","vis")); q=pr(r.x,co.astype(float)); near=(q[:,0]>150)&(q[:,0]<690)&(q[:,1]>150)&(q[:,1]<720); q[near]+=rb(q[near]); print("residual after warp",np.linalg.norm(pr(r.x,P)+rb(pr(r.x,P))-Q,axis=1).max().round(2))
# lighting-flattened colour map made from the book-colour picture
A=cv2.imread("references/candidate-face-book-colours.png")[...,::-1]/255.; L=rgb2lab(A); h,w=L.shape[:2]
def poly(p,b): m=np.zeros((h,w),np.float32); cv2.fillPoly(m,[np.array(p,np.int32)],1); return G(m,b) if b else m
face=[(262,268),(300,240),(345,222),(412,218),(480,216),(528,232),(562,270),(576,330),(580,400),(568,480),(552,545),(528,592),(490,630),(450,651),(412,656),(370,648),(330,622),(296,580),(276,530),(262,470),(250,400),(250,330)]
sk=poly(face,0)
for p in([(262,350),(300,338),(390,350),(388,375),(330,368),(262,380)],[(428,355),(520,335),(566,372),(560,384),(500,366),(430,376)],[(286,404),(310,378),(350,376),(378,410),(340,418),(300,416)],[(446,408),(475,376),(515,378),(540,408),(500,416),(465,412)],[(346,562),(385,538),(412,543),(440,538),(480,560),(440,592),(385,592)],[(380,494),(442,494),(442,512),(380,512)]): cv2.fillPoly(sk,[np.array(p,np.int32)],0)
def low(x,s): return G(x*sk,s)/np.maximum(G(sk,s),1e-3)
T=np.array([np.percentile(L[...,0][sk>0],66),L[...,1][sk>0].mean(),L[...,2][sk>0].mean()]); inside=poly(face,0); U=L.copy(); s=11
U[...,0]+=inside*.82*(T[0]-low(L[...,0],s)); U[...,1]+=inside*.45*(T[1]-low(L[...,1],s)); U[...,2]+=inside*.6*(T[2]-low(L[...,2],s)); print("skin Lab target",T.round(1))
cv2.imwrite("blender/t4/face-colour.png",(np.clip(lab2rgb(U),0,1)[...,::-1]*255+.5).astype(np.uint8))
mk=poly(face,0); mk=G(cv2.erode(mk,np.ones((13,13))),6); s2=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
wt=map_coordinates(mk,[q[:,1],q[:,0]],order=1,mode='constant')*vis*s2(.12,.42,-no[:,1]); wt[co[:,1]>c[1]+.03]=0
# recolour everything else: skin to the same tone, hair black
B=rgb2lab(col[None])[0]; zt=co[:,2]; yp=(0.5-(zt-c[2])/H)*1600; xp=((co[:,0]-c[0])/H+.5)*1600
skin=s2(38,50,B[:,0])*s2(985,960,yp) if False else s2(36,48,B[:,0])*(1-s2(955,985,yp)); white=s2(76,86,B[:,0])*(1-s2(3,7,np.hypot(B[:,1],B[:,2])))*s2(880,900,yp); skin*=1-white
hair=(1-s2(34,46,B[:,0]))*(1-s2(830,880,yp)); midf=(xp>560)&(xp<1040)&(yp>505)&(yp<860)&(no[:,1]<-.1); hair[midf]=0
B[:,0]+=skin*.75*(T[0]-B[:,0]); B[:,1]+=skin*.6*(T[1]+1-B[:,1]); B[:,2]+=skin*.8*(T[2]-B[:,2]); B[:,0]*=1-.2*hair; B[:,1]*=1-.8*hair; B[:,2]=B[:,2]*(1-.85*hair)-hair
base=np.clip(lab2rgb(B[None])[0],0,1); np.savez("blender/t4/apply.npz",uv=np.c_[(q[:,0]+.5)/w,1-(q[:,1]+.5)/h].astype(np.float32),w=wt.astype(np.float32),base=base.astype(np.float32)); print("face vertices covered",int((wt>.5).sum()))
