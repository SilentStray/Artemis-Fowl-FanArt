"""Version 2 with the trigger area of version 1, lined up on the frame and grip."""
import cv2,numpy as np,json,hashlib
A,B=[cv2.imread(f"jobs/g4-derringer-{k}/01.png") for k in(1,2)]; g=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
m=np.zeros(A.shape[:2],np.uint8); m[330:850,480:1020]=255; m[430:600,540:700]=0
cc,M=cv2.findTransformECC(g(B).astype(np.float32),g(A).astype(np.float32),np.eye(2,3,dtype=np.float32),cv2.MOTION_AFFINE,(3,200,1e-6),m,5); print("match",round(cc,4),M.round(3).tolist())
W=cv2.warpAffine(A,M,(A.shape[1],A.shape[0]),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
k=np.zeros(A.shape[:2],np.float32); cv2.fillPoly(k,[np.array([[500,425],[560,432],[640,470],[690,500],[690,620],[500,620]])],1.); k=cv2.GaussianBlur(k,(0,0),7)[...,None]
W+= np.median(B[590:640,480:540],(0,1))-np.median(W[590:640,480:540],(0,1)); o="jobs/g5-derringer-mix/01.png"; cv2.imwrite(o,np.clip(B*(1-k)+W*k,0,255).astype(np.uint8))
H=lambda p:hashlib.sha256(open(p,"rb").read()).hexdigest(); json.dump({"kind":"pixel mix, no model","sources":{p:H(p) for p in("jobs/g4-derringer-1/01.png","jobs/g4-derringer-2/01.png")},"sha256":H(o)},open("jobs/g5-derringer-mix/mix.json","w"),indent=2)
