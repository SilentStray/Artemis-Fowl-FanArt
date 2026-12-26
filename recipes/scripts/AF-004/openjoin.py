"""Hat 6 with bare horn fronts: H3 picture + the middle of hat 6 + its two corners behind the horns. No model."""
import cv2,numpy as np
s1,s2="trial/h3-join1.png","trial/hook-6.png"; K8=cv2.imread(s1); K=K8.astype(np.float32); N=cv2.imread(s2).astype(np.float32); h,w=K.shape[:2]
def poly(p,f): m=np.zeros((h*4,w*4),np.uint8); cv2.fillPoly(m,[np.array(p)*4],255); m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255; return cv2.GaussianBlur(m,(0,0),f)[...,None]
mid=poly([(425,60),(735,60),(735,213),(722,221),(713,231),(707,241),(712,252),(704,262),(700,274),(690,284),(560,275),(500,270),(484,266),(475,255),(479,244),(473,234),(480,222),(474,205),(467,185),(458,165),(448,150),(437,130)],1.1)
tl=poly([(353,249),(361,280),(372,306),(358,316),(342,312),(330,324),(316,317),(297,316),(294,290),(316,260),(335,246)],1.6)
tr=poly([(787,304),(799,298),(812,313),(816,334),(806,341),(798,331),(790,322)],1.4)
sh=lambda m,s:1-s*(cv2.GaussianBlur(m,(0,0),5)[...,None]*(1-m)) if m.ndim==3 else m
O=K*(1-mid)+N*mid; O=O*(1-tl)+N*.82*tl; O=O*(1-tr)+N*.82*tr
O=np.clip(O,0,255).astype(np.uint8); cv2.imwrite("trial/open-1.png",O); print((np.abs(O.astype(int)-K8).max(2)>3)[400:900,410:735].sum())
