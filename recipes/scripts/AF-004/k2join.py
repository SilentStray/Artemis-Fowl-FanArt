"""K2 face and horse ears + small horns, head top and mane patch from try 4. No model."""
import cv2,numpy as np,json,hashlib,sys
K=cv2.imread("trial/nose-t2.png").astype(np.float32); N=cv2.imread("jobs/k2-4/01.png").astype(np.float32); h,w=K.shape[:2]
def poly(p,f): m=np.zeros((h,w),np.float32); cv2.fillPoly(m,[np.array(p)],1.,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),f)[...,None]
bg=lambda a:np.median(np.r_[a[20:300,20:180].reshape(-1,3),a[20:220,930:1010].reshape(-1,3)],0); N2=N+(bg(K)-bg(N)); lum=N.mean(2,keepdims=True); N=N+(N2-N)*np.clip((lum-70)/40,0,1)
top=poly([(180,0),(940,0),(940,330),(815,345),(760,310),(700,285),(690,262),(560,250),(505,268),(490,295),(400,300),(350,345),(300,372),(180,372)],7)
o=K*(1-top)+N*top
side=poly([(262,470),(338,470),(346,540),(344,600),(338,650),(270,650)],6); o=o*(1-side)+N*side
for p in([(236,122),(248,120),(262,140),(273,166),(294,196),(330,234),(360,258),(350,292),(318,338),(292,352),(262,346),(240,304),(222,244),(219,170)],[(896,236),(901,246),(887,310),(862,366),(824,412),(813,384),(806,352),(808,326),(819,304),(838,284),(863,262)]):
    e=poly(p,1.6); o=o*(1-e)+K*e
out=sys.argv[1]; cv2.imwrite(out,np.clip(o,0,255).astype(np.uint8)); H=lambda p:hashlib.sha256(open(p,"rb").read()).hexdigest(); json.dump({"kind":"pixel mix, no model","sources":{p:H(p) for p in("trial/nose-t2.png","jobs/k2-4/01.png")},"sha256":H(out)},open(out.replace(".png",".json"),"w"),indent=2)
