"""D-098: turnaround sheets of the new wings. Correct LEPRECON lettering placed in code on the tank where its back face shows; then the common sheet builder with the new views."""
import sys,os; sys.path.insert(0,"trial")
import cv2,numpy as np,hgnom,hbadge
G=[cv2.dilate(cv2.copyMakeBorder(cv2.resize(hgnom.glyph(c),None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),12,12,12,12,cv2.BORDER_CONSTANT),np.ones((18,18),np.uint8)) for c in "LEPRECON"]; h0=300; G=[cv2.resize(g,(int(g.shape[1]*h0/g.shape[0]),h0),interpolation=cv2.INTER_AREA) for g in G]; tw=sum(g.shape[1] for g in G)+58*7; ink=np.zeros((h0,tw),np.float32); x=0
for g in G: ink[:,x:x+g.shape[1]]=g/255.; x+=g.shape[1]+58
sys.path.insert(0,os.path.abspath("../../../reference-sheets"))
def tone(i):
    # tank and leather of the new views brought to the darker brown-red of the approved Dragonfly
    L=cv2.cvtColor((i/255).astype(np.float32),cv2.COLOR_BGR2LAB); w=cv2.GaussianBlur(np.clip((L[...,1]-13)/8,0,1),(0,0),1.5)[...,None]; q=L.copy(); q[...,0]*=.80; q[...,1]*=.62; q[...,2]*=.72; return np.clip(cv2.cvtColor(L*(1-w)+q*w,cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8)
def letter(src,name,c,ang,r,wd,bow,up=0,k=2):
    D=tone(cv2.imread(src)); D=cv2.resize(D,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4); h,w=D.shape[:2]; S=3; m=int((wd/2+r)*1.2); x0,y0=(c[0]-m)*k,(c[1]-m)*k; n=2*m*k; yy,xx=np.mgrid[0:n*S,0:n*S].astype(np.float32); X=(xx/S+x0)/k-c[0]; Y=(yy/S+y0)/k-c[1]; a=np.radians(ang); u=X*np.cos(a)+Y*np.sin(a); v=-X*np.sin(a)+Y*np.cos(a); hh=1.45*wd*h0/tw
    th=np.clip(v/r,-.98,.98); arc=np.arcsin(th)*r+up; q=u-bow*np.sqrt(1-th**2)+bow
    A=cv2.remap(ink,np.float32((q/wd+.5)*(tw-1)),np.float32((arc/hh+.5)*(h0-1)),cv2.INTER_LINEAR,borderValue=0); A=cv2.resize(A,(n,n),interpolation=cv2.INTER_AREA); R=D[y0:y0+n,x0:x0+n].astype(np.float32); lum=cv2.GaussianBlur(R.mean(2),(0,0),7); tex=R.mean(2)/np.maximum(lum,1); al=(A*.9)[...,None]; P=np.float32((150,196,214))[None,None]*np.clip(lum/80,.5,1.1)[...,None]*(.75+.25*tex)[...,None]; D[y0:y0+n,x0:x0+n]=np.clip(R*(1-al)+P*al,0,255); os.makedirs("jobs/"+name,exist_ok=True); cv2.imwrite(f"jobs/{name}/01.png",D); return cv2.resize(D[y0:y0+n,x0:x0+n],(700,700),interpolation=cv2.INTER_CUBIC)
z=[letter("jobs/turn7-df2-back-1/01.png","tv-df-back",(783,570),0,45,100,0),letter("jobs/turn7-df2-iso-back-1/01.png","tv-df-iso-back",(521,598),-26,36,60,6)]; cv2.imwrite("trial/w.jpg",np.hstack(z))
def ongrey(f):
    from lineup import mask
    i=cv2.imread(f); m=cv2.GaussianBlur(mask(i),(0,0),1.2).astype(np.float32)/255; m=np.clip((m-.45)/.45,0,1)[...,None]; return (i*m+150*(1-m)).astype(np.uint8)
for v in("front-1","right-1","top-1","bottom-2","iso-front-1","tq-front-1"): os.makedirs("jobs/tv-df2-"+v,exist_ok=True); cv2.imwrite(f"jobs/tv-df2-{v}/01.png",tone(cv2.imread(f"jobs/turn7-df2-{v}/01.png")))
os.makedirs("jobs/tv-df2-left",exist_ok=True); cv2.imwrite("jobs/tv-df2-left/01.png",tone(cv2.imread("jobs/turn6-df2-left-b/01.png")))
for n,f in(("tv-df-tq-back","dragonfly"),("tv-hb-back","hummingbird")): os.makedirs("jobs/"+n,exist_ok=True); cv2.imwrite(f"jobs/{n}/01.png",ongrey(f"trial/{f}-v4.png"))
s=open("trial/turnsheet.py",encoding="utf-8").read(); a=s.index('S={"neutrino"'); b=s.index('if "neutrino"')
S={"dragonfly":("Dragonfly wings",{"back":"tv-df-back","front":"tv-df2-front-1","left":"tv-df2-left","right":"tv-df2-right-1","top":"tv-df2-top-1","bottom":"tv-df2-bottom-2"},{"iso-back":"tv-df-iso-back","iso-front":"tv-df2-iso-front-1","tq-back":"tv-df-tq-back","tq-front":"tv-df2-tq-front-1"}),
"hummingbird":("Hummingbird wings",{"back":"tv-hb-back","front":"turn7-hb2-front-2","left":"turn6-hb2-left-b","right":"turn6-hb2-left-b|m","top":"turn7-hb2-top-1","bottom":"turn7-hb2-bottom-1"},{"iso-back":"turn7-hb2-iso-back-1","iso-front":"turn7-hb2-iso-front-2","tq-back":"turn7-hb2-tq-back-1","tq-front":"turn6-hb2-tq-front-a"})}
s=s[:a]+"S="+repr(S)+"\n"+s[b:]; s=s.replace("turn/sheet-{it}","turn/sheet2-{it}")
s=s.replace('f"{u} cm, for the straight-on views"','f"{u} cm / {u/2.54:.1f} inches, for the straight-on views.   Span {wd["back"]-28*C["back"][1]:.0f} cm / {(wd["back"]-28*C["back"][1])/2.54:.0f} inches"'); exec(compile(s,"turnsheet","exec"))
