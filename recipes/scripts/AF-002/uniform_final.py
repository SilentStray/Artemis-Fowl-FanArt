"""Chosen uniform lu2-technoir at 2048x3584 with the approved parts put back in code: Gnommish name plate, badge, pistol, wrist locator; coil stub above the holster removed; helmet D-088 seated."""
import sys,cv2,numpy as np; sys.path.insert(0,"trial"); import hgnom
S=cv2.imread("jobs/up-lu2-technoir/01.png").astype(np.float32); A=cv2.imread("trial/body-front-v4.png").astype(np.float32); O=S.copy()
def patch(P,dx,dy,fe=1.5,src=A,gain=1.):
    global S; P=np.array(P,np.int32); m=np.zeros(S.shape[:2],np.float32); cv2.fillPoly(m,[P+[dx,dy]],1.); m=cv2.GaussianBlur(m,(0,0),fe)[...,None]; T=np.roll(src,(dy,dx),(0,1)); S=S*(1-m)+np.clip(T*gain,0,255)*m
q=lambda *p:[(x+1000-600,y+640) for x,y in p]   # panel coordinates of the check picture, middle panel
r=lambda *p:[(x+1300-1200,y+1450) for x,y in p]
# coil stub: mirrored clean cloth from the other side of the zip
cx=612+400; M=S[:,::-1]; M=np.roll(M,int(2*cx-(S.shape[1]-1)),1); st=q((742,284),(748,250),(786,214),(812,226),(806,250),(792,262),(770,290)); 
b=lambda I:np.median(I[640+214:640+262,400+822:400+842].reshape(-1,3),0); patch(st,0,0,3,M,np.clip(b(S)/b(M),.85,1.15))
# pistol (approved picture sits 4 px lower)
patch(q((712,272),(722,262),(748,270),(764,286),(784,262),(806,262),(822,262),(842,268),(842,326),(806,352),(803,372),(746,376),(742,332),(722,322)),0,-4)
z=S[640+246:640+292,400+738:400+806]; rd=np.clip((z[...,2]-z[...,0]*1.28-6)/14,0,1)[...,None]; z[:]=z*(1-rd)+z.min(-1,keepdims=True)*np.float32([.75,.85,.82])*rd
# badge on the right arm
patch([(x+420,y+640) for x,y in((228,152),(268,152),(268,180),(262,228),(246,256),(230,260),(218,246),(222,200))],2,0,1.5)
# wrist locator
patch(r((1277,209),(1303,206),(1305,192),(1312,189),(1386,189),(1394,198),(1394,264),(1387,270),(1311,269),(1302,254),(1279,256)),-11,-16,1.2)
I=np.clip(S,0,255).astype(np.uint8); x0,y0=1068,781; x1,y1=1212,848; R=hgnom.put(I,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]); S=(R if isinstance(R,np.ndarray) else I).astype(np.float32)
# helmet
h=cv2.imread("trial/helmet-final-alpha.png",-1); a=h[...,3]; ys,xs=np.where(a>128); k=2048/896; f=188*k/(xs.max()-xs.min()); X=446*k; top=62*k
W=np.float32([[f,0,X-f*(xs.min()+xs.max())/2],[0,f,top-f*ys.min()]]); sz=(S.shape[1],S.shape[0]); P=cv2.warpAffine(cv2.GaussianBlur(h[...,:3],(0,0),.7),W,sz,flags=cv2.INTER_AREA).astype(np.float32); m=cv2.warpAffine(a,W,sz,flags=cv2.INTER_AREA)[...,None]/255.
sh=cv2.GaussianBlur(np.roll(m[...,0],16,0),(0,0),10); e0=top+f*(ys.max()-ys.min())*.86; sh*=np.clip((np.arange(sz[1])[:,None]-e0)/45,0,1); bg=np.median(S[20:60,40:400].reshape(-1,3),0); body=(abs(S-bg).max(-1)>34).astype(np.float32); sh=(sh*cv2.GaussianBlur(body,(0,0),2)).astype(np.float32); S*=1-.45*sh[...,None]*(1-m)
S=S*(1-m)+P*m; I=np.clip(S,0,255).astype(np.uint8); cv2.imwrite("trial/uniform-final-v1.png",I)
f=lambda i:np.hstack([i[640:1240,420:1020],i[640:1240,1000:1600],i[1450:2050,1300:1900]]); cv2.imwrite("trial/uc.jpg",np.vstack([f(I),np.hstack([i for i in (I[100:700,720:1320],I[540:1140,720:1320],cv2.resize(I,(343,600)))]+[np.zeros((600,257,3),np.uint8)])]))
