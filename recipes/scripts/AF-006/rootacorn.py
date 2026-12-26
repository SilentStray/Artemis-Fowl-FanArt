"""D-097: gold triple acorn (same shape as Holly's approved silver one) drawn on Root's lapel (command) and chest (field), 2x canvas."""
import cv2,numpy as np
W="local-assets/AF-006/debut/concepts-1/"; u=cv2.imread("local-assets/AF-002/debut/concepts-1/trial/uniform-final-v1.png")[770:890,850:970].astype(np.float32)
P=np.float32([(47,5),(62,5),(66,14),(73,23),(84,34),(92,46),(89,60),(81,72),(74,76),(65,71),(56,57),(48,73),(39,80),(29,74),(23,52),(27,37),(36,28),(41,17)]); m=np.zeros((960,960),np.uint8); cv2.fillPoly(m,[(P*8).astype(np.int32)],255,cv2.LINE_AA); m=cv2.resize(cv2.GaussianBlur(m,(0,0),5),(120,120),interpolation=cv2.INTER_AREA).astype(np.float32)/255
L=u.mean(2)/255; t=np.clip((L-.18)/.62,0,1)[...,None]; dark,mid,hi=[np.float32(c) for c in((16,34,48),(52,112,148),(142,190,212))]; gold=np.where(t<.6,dark+(mid-dark)*t/.6,mid+(hi-mid)*(t-.6)/.4)
def go(k,box,c,wid,sq,rot,out,sh0):
    I=cv2.imread(W+f"jobs/{k}/01.png"); M=np.zeros(I.shape[:2],np.uint8); cv2.ellipse(M,box,255,-1); J=cv2.inpaint(I,M,5,cv2.INPAINT_TELEA).astype(np.float32); x,y=int(box[0][0]),int(box[0][1])
    g=I.astype(np.float32)-cv2.GaussianBlur(I,(0,0),3); J+=np.clip(np.roll(g,sh0,(0,1)),-9,9)*(cv2.GaussianBlur(M,(0,0),1)[...,None]/255.); J=cv2.resize(np.clip(J,0,255).astype(np.uint8),None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    s=wid*2/69; R=cv2.getRotationMatrix2D((57.5,42),rot,1)[:,:]; A=np.float32([[s*sq,0],[0,s]])@R[:,:2]; T=np.float32(c)*2-A@np.float32([57.5,42])-np.float32([[s*sq,0],[0,s]])@(R[:,2]-(np.float32([57.5,42])-R[:,:2]@np.float32([57.5,42])))
    F=np.hstack([A,T[:,None]]).astype(np.float32); z=(J.shape[1],J.shape[0]); a=np.clip(cv2.warpAffine(m,F,z,flags=cv2.INTER_CUBIC),0,1); p=np.clip(cv2.warpAffine(gold,F,z,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),0,255)
    sh=cv2.GaussianBlur(np.roll(a,(4,2),(0,1)),(0,0),3)[...,None]; J*=1-.5*sh; a=a[...,None]; J=J*(1-a)+p*a*.95; cv2.imwrite(W+f"trial/{out}.png",np.clip(J,0,255).astype(np.uint8)); return np.clip(J,0,255).astype(np.uint8)
b=go("r11-b-2",((502,324),(46,36),0),(502,325),38,.95,0,"root-command-v1",(-42,20)); c=go("r11-c-1",((350,347),(40,44),0),(350,347),35,.86,-14,"root-field-v1",(-45,0))
z=lambda i,x,y:cv2.resize(i[y:y+240,x:x+240],(720,720),interpolation=cv2.INTER_CUBIC)
cv2.imwrite(W+"trial/w.jpg",np.hstack([z(b,884,530),z(c,580,574)])); cv2.imwrite(W+"trial/root-uniforms.jpg",np.hstack([cv2.resize(i,(896,1536),interpolation=cv2.INTER_AREA) for i in(b,c)]),[1,93])
