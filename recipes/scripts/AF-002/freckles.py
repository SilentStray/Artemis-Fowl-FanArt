"""Stronger freckles on shade 3 (face bl1-half-2), in code: her own freckles deepened, plus small new ones across nose and cheeks. Nothing else changes."""
import cv2,numpy as np
b=cv2.imread("trial/shade-3.png").astype(np.float32); H,W=b.shape[:2]
def soft(P,s):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],255,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),s)/255.
zone=soft([(352,500),(420,488),(500,495),(530,470),(585,470),(612,495),(670,490),(722,495),(715,580),(680,630),(620,612),(500,612),(430,645),(372,600)],16)
def hole(c,ax,s=4):
    global zone; e=np.zeros((H,W),np.uint8); cv2.ellipse(e,c,ax,0,0,360,255,-1); zone=zone*(1-cv2.GaussianBlur(e,(0,0),s)/255.)
hole((448,446),(62,36)); hole((650,441),(60,36)); hole((558,574),(58,20)); hole((512,556),(12,24)); hole((606,556),(12,24))
L=cv2.cvtColor(b.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)
own=np.clip(cv2.GaussianBlur(L,(0,0),7)-cv2.GaussianBlur(L,(0,0),1.8)-1.2,0,6)/6
R=np.random.default_rng(3); S=4; new=np.zeros((H*S,W*S),np.float32); n=0
while n<330:
    x=R.normal(552,112); y=R.normal(535,46)
    if not(0<x<W and 0<y<H) or R.random()>zone[int(y),int(x)]: continue
    r=float(np.clip(R.lognormal(.45,.4),.9,3.6)); t=np.zeros_like(new[:60,:60]); cv2.ellipse(t,(30,30),(max(1,int(r*S)),max(1,int(r*S*R.uniform(.78,1)))),R.uniform(0,180),0,360,float(R.uniform(.2,1)**1.3),-1,cv2.LINE_AA)
    X,Y=int(x*S)-30,int(y*S)-30; new[Y:Y+60,X:X+60]=np.maximum(new[Y:Y+60,X:X+60],t); n+=1
new=cv2.GaussianBlur(cv2.resize(new,(W,H),interpolation=cv2.INTER_AREA),(0,0),1.15)
o=[]; tint=np.array([.52,.60,.72],np.float32)
for i,(a,c) in enumerate([(.3,.5),(.4,.8),(.5,1.1)],1):
    k=(np.clip(own*a+new*c,0,1)*zone)[...,None]; q=np.clip(b*(1-k)+b*tint*k,0,255).round().astype(np.uint8); cv2.imwrite(f"trial/shade3-freckles-{i}.png",q); o.append((q,f"3{'abc'[i-1]}"))
o=[(b.astype(np.uint8),"3")]+o
def tag(i,t): cv2.rectangle(i,(0,0),(92,50),(24,24,24),-1); cv2.putText(i,t,(12,37),0,1.1,(255,255,255),2,cv2.LINE_AA); return i
top=np.hstack([tag(cv2.resize(i[20:900,120:900],(600,677),interpolation=cv2.INTER_AREA),t) for i,t in o]); low=np.hstack([cv2.resize(i[400:640,340:740],(600,360),interpolation=cv2.INTER_CUBIC) for i,_ in o])
cv2.imwrite("trial/freckles3.jpg",np.vstack([top,low]),[1,94])
