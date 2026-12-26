"""Eight skin shades of one blend, in code: only the skin gets darker (light on it, freckles and pores stay); eyes, hair, clothes and background untouched."""
import cv2,numpy as np,sys
src=sys.argv[1]; b=cv2.imread(src); H,W=b.shape[:2]
def soft(P,s,k=None):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],255,cv2.LINE_AA); return cv2.GaussianBlur(m,(0,0),s)/255.
face=soft([(322,470),(318,400),(345,345),(400,318),(470,318),(540,300),(600,285),(660,300),(712,335),(738,400),(742,480),(730,560),(714,640),(690,700),(655,730),(660,800),(655,835),(600,850),(540,835),(450,790),(370,750),(355,700),(350,640),(332,585)],5)
side=soft([(258,285),(345,290),(345,460),(330,480),(295,425),(275,400)],8); side2=soft([(705,285),(768,280),(752,400),(738,430)],6)
lab=cv2.cvtColor(b,cv2.COLOR_BGR2LAB).astype(float); warm=np.clip((lab[...,2]-136)/6,0,1); warm=cv2.GaussianBlur(warm,(0,0),1.2)
skinlum=np.clip((lab[...,0]-62)/38,0,1); yy=np.arange(H)[:,None]*np.ones((1,W)); fore=soft([(285,400),(285,200),(745,200),(745,400)],14)*np.clip((yy-215)/85,0,1)**.8
ears=np.maximum(soft([(200,390),(240,390),(300,420),(330,470),(338,580),(300,585),(240,520)],3),soft([(812,378),(770,385),(735,430),(722,565),(755,565),(790,470)],3))*warm
neck=soft([(350,640),(720,640),(700,730),(660,740),(660,860),(340,860),(340,700)],2)*np.clip((lab[...,1]-lab[...,2]*0-131)/4,0,1)
m=np.maximum.reduce([face,fore,side*warm,side2*warm,ears,neck])
bg=((lab[...,0]>160)&(abs(lab[...,1]-128)<7)&(abs(lab[...,2]-128)<9)).astype(np.uint8); nb,lb=cv2.connectedComponents(bg); keep=np.isin(lb,[lb[5,5],lb[5,W-5]])&(bg>0); m*=1-cv2.GaussianBlur(cv2.dilate(keep.astype(np.uint8),np.ones((3,3),np.uint8)).astype(float),(0,0),1.2)
for c,ax in(((449,447),(42,18)),((648,441),(40,17))):
    e=np.zeros((H,W),np.uint8); cv2.ellipse(e,c,ax,0,0,360,255,-1,cv2.LINE_AA); m*=1-cv2.GaussianBlur(e,(0,0),2)/255.
lip=soft([(485,655),(520,628),(555,620),(600,622),(630,652),(595,682),(555,690),(515,680)],4); m*=1-.3*lip
lin=(b[...,::-1]/255.)**2.2; core=soft([(400,480),(700,480),(680,600),(620,600),(480,600),(400,600)],1)>.9; med=np.median(lin[core],0); print("skin now",(med**(1/2.2)*255).round())
Y=lin.mean(2); hi=np.clip((Y-np.percentile(Y[core],90))/(Y[core].max()-np.percentile(Y[core],90)+1e-6),0,1)[...,None]*.35
T=[(143,98,68),(131,88,60),(120,79,53),(109,70,47),(98,62,42),(87,54,37),(76,47,33),(65,40,29)]
o=[]; w=520
def tag(i,t): i=cv2.resize(i[20:900,120:900],(w,int(880*w/780)),interpolation=cv2.INTER_AREA); cv2.rectangle(i,(0,0),(130 if len(t)<3 else 190,46),(24,24,24),-1); cv2.putText(i,t,(12,34),0,1.05,(255,255,255),2,cv2.LINE_AA); return i
for n,t in enumerate(T,1):
    r=((np.array(t)/255.)**2.2)/med; out=lin*(r*(1-hi)+hi*np.maximum(r,.8)); q=lin*(1-m[...,None])+out*m[...,None]; q=(np.clip(q,0,1)**(1/2.2)*255).round().astype(np.uint8)[...,::-1]; cv2.imwrite(f"trial/shade-{n}.png",q); o.append(tag(q,str(n)))
cv2.imwrite("trial/shades8.jpg",np.vstack([np.hstack(o[:4]),np.hstack(o[4:])]),[1,94]); cv2.imwrite("trial/shademask.jpg",(m*255).astype(np.uint8))
