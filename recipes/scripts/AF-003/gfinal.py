"""Approved weapons sheet: heading changed, meaningless mark on the rifle's butt plate removed. Nothing else changes."""
import cv2,numpy as np,sys,hashlib
from PIL import Image,ImageDraw,ImageFont
src,dst=sys.argv[1:3]; S=Image.open(src).convert("RGB"); old=np.asarray(S).copy(); d=ImageDraw.Draw(S)
d.rectangle((50,125,2400,190),fill=(160,155,151)); d.text((60,135),"Not to scale with each other  ·  the books name these but hardly describe them, so the designs are ours  ·  reference sheet",fill=(30,30,30),font=ImageFont.truetype("C:/Windows/Fonts/arial.ttf",38))
a=np.asarray(S).copy(); x0,x1,y0,y1=2704,2738,2568,2616; m=np.zeros(a.shape[:2],np.uint8); m[y0:y1,x0:x1]=255
f=cv2.inpaint(a[2540:2650,2690:2760],m[2540:2650,2690:2760],5,cv2.INPAINT_TELEA).astype(np.float32); r=np.random.default_rng(1).normal(0,3,f.shape[:2]); k=cv2.GaussianBlur(m[2540:2650,2690:2760].astype(np.float32)/255,(0,0),1.5)[...,None]
b=a[2540:2650,2690:2760]; a[2540:2650,2690:2760]=np.clip(b*(1-k)+(f+cv2.GaussianBlur(r,(0,0),.8)[...,None])*k,0,255)
ch=np.abs(a.astype(int)-old).max(2)>0; ch[125:191,50:2401]=False; ch[2540:2650,2690:2760]=False; assert not ch.any(); Image.fromarray(a).save(dst)
