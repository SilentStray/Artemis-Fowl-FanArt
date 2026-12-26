import cv2,numpy as np
from scipy.interpolate import RBFInterpolator
A=cv2.imread("jobs/f2-6/01.png"); B=cv2.imread("jobs/f2-4/01.png"); h,w=A.shape[:2]
# matching points, measured on trial/mix-grid.png: face 6 | face 4
R="""110 532 988 492|222 524 1083 498|178 520 1048 489|366 512 1222 486|515 478 1350 468|450 485 1290 465|170 505 1040 476|445 466 1285 453|62 470 950 425|210 465 1085 430|150 432 1015 398|315 440 1165 410|480 380 1310 372|555 410 1380 395|275 520 1135 500|285 680 1135 650|222 700 1078 660|388 690 1230 655|295 728 1140 680|330 697 1175 658|215 855 1078 785|437 832 1272 778|305 808 1165 750|330 835 1175 775|310 880 1165 818|330 1055 1210 980|250 1040 1110 965|160 905 1030 850|105 740 972 690|72 640 946 590|72 350 950 330|655 880 1500 830|715 780 1550 735|500 1005 1350 930|805 415 1615 375|862 510 1654 460|760 692 1590 630|730 440 1555 400|735 690 1560 628|405 43 1262 35|735 240 1560 220|655 130 1480 110|170 160 1030 130|95 260 968 250|770 390 1580 340|780 830 1600 760|300 260 1160 245|520 260 1370 245"""
P=np.array([[float(v) for v in r.split()] for r in R.split("|")]); a=P[:,:2]/1.6+[190,60]; b=(P[:,2:]-[896,0])/1.6+[250,100]
M,_=cv2.estimateAffinePartial2D(b[:25],a[:25],method=cv2.LMEDS); print("size of 4 relative to 6",round(1/np.hypot(M[0,0],M[1,0]),3)); B=cv2.warpAffine(B,M,(w,h),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE); b=b@M[:,:2].T+M[:,2]
fix=np.array([(x,y) for x,y in((0,0),(w/2,0),(w,0),(0,h),(w/2,h),(w,h),(0,500),(w,500),(0,900),(w,900))],float); a=np.r_[a,fix]; b=np.r_[b,fix]
gy,gx=np.mgrid[0:h+8:8,0:w+8:8]; yy,xx=np.mgrid[:h,:w].astype(np.float32); f=RBFInterpolator(a,b-a,smoothing=2)(np.c_[gx.ravel(),gy.ravel()].astype(float)).reshape(gx.shape+(2,)).astype(np.float32); F=cv2.remap(f,xx/8,yy/8,cv2.INTER_LINEAR)
L=lambda x:cv2.createCLAHE(2,(8,8)).apply(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)); Bw=cv2.remap(B,xx+F[...,0],yy+F[...,1],cv2.INTER_CUBIC); dis=cv2.DISOpticalFlow_create(2); dis.setFinestScale(2); d=cv2.GaussianBlur(dis.calc(L(A),L(Bw),None),(0,0),5)
m=np.zeros((h,w),np.uint8); cv2.ellipse(m,(390,470),(140,180),0,0,360,255,-1); m=cv2.GaussianBlur(m,(0,0),18)[...,None]/255.; d=(np.clip(d,-10,10)*m).astype(np.float32); F=(cv2.remap(F,xx+d[...,0],yy+d[...,1],cv2.INTER_LINEAR)+d).astype(np.float32)
s=np.clip((yy-690)/130,0,1); G=F*(1-s*s*(3-2*s))[...,None].astype(np.float32)
k=np.zeros((h,w),np.uint8); q=[(8,0),(43,0),(42,0),(39,0),(41,0),(40,0),(44,0),(34,0),(35,0),(36,0),(32,0),(31,0),(33,0),(25,0),(26,0),(27,0),(28,0),(29,0)]; cv2.fillPoly(k,[a[[i for i,_ in q]].astype(np.int32)],255); k=cv2.GaussianBlur(cv2.erode(k,np.ones((9,9))),(0,0),7)/255.
k=(k*np.clip((yy-170)/110,.35,1)).astype(np.float32)  # keep the scalp mostly from 6, which is cleanly shaved
def cross(t):
    X,Y=xx.copy(),yy.copy()
    for _ in range(25): q=cv2.remap(G,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); X=xx-t*q[...,0]; Y=yy-t*q[...,1]
    q=cv2.remap(F,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); r=lambda I,x,y:cv2.remap(I,x,y,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE).astype(float)
    c=cv2.remap(k,X,Y,cv2.INTER_LINEAR)[...,None]*t; return np.clip(r(A,X,Y)*(1-c)+r(B,X+q[...,0],Y+q[...,1])*c,0,255).astype(np.uint8)
o=[]
for t in(.35,.5,.65): r=cross(t); cv2.imwrite(f"trial/butler-mix-{int(t*100)}.png",r); o.append(r)
cv2.imwrite("trial/bmix.jpg",np.hstack([x[60:860,170:770] for x in [A,*o,B]]))
