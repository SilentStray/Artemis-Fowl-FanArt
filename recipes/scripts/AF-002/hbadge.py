"""LEP shoulder badge designs drawn in code (single acorn from the books, LEP in the printed Gnommish key), put on flight suit 3."""
import sys; sys.path.insert(0,"trial")
import cv2,numpy as np,hgnom
hgnom.BX.update(L=(490,1008,572,1182),E=(1195,440,1280,615))
S=1000; Y,X=np.mgrid[0:S,0:S].astype(np.float32); rng=np.random.default_rng(3)
def poly(P): m=np.zeros((S,S),np.uint8); cv2.fillPoly(m,[np.round(np.array(P)*16).astype(np.int32)],255,cv2.LINE_AA,4); return m.astype(np.float32)/255
def ell(cx,cy,a,b,n=200): t=np.linspace(0,2*np.pi,n); return np.stack([cx+a*np.cos(t),cy+b*np.sin(t)],1)
def shield(k=1.):
    t=np.linspace(0,1,60); R=np.stack([500+400*k*np.cos(t*np.pi/2)**.75,470+470*k*np.sin(t*np.pi/2)],1); top=[(500-400*k,500-400*k),(500,500-450*k),(500+400*k,500-400*k)]
    return np.concatenate([top,R,np.stack([1000-R[::-1,0],R[::-1,1]],1)])
def acornshape(k=1.):
    t=np.linspace(0,np.pi,80); cap=np.stack([500-430*k*np.cos(t),430-330*k*np.sin(t)],1); u=np.linspace(0,1,60); r=np.stack([500+400*k*np.cos(u*np.pi/2)**.8,430+510*k*np.sin(u*np.pi/2)],1); return np.concatenate([cap,r,np.stack([1000-r[::-1,0],r[::-1,1]],1)])
def acorn(cx,cy,s):
    t=np.linspace(0,1,60); r=np.stack([cx+.36*s*np.cos(t*np.pi/2)**.7,cy+.62*s*np.sin(t*np.pi/2)**1.15],1); nut=poly(np.concatenate([r,np.stack([2*cx-r[::-1,0],r[::-1,1]],1)]))
    a=np.linspace(0,np.pi,80); cap=poly(np.concatenate([np.stack([cx-.46*s*np.cos(a),cy-.36*s*np.sin(a)],1),[(cx+.43*s,cy+.1*s),(cx-.43*s,cy+.1*s)]])); nut=np.maximum(nut,poly([(cx-.07*s,cy+.59*s),(cx+.07*s,cy+.59*s),(cx,cy+.71*s)])); stem=poly([(cx-.05*s,cy-.33*s),(cx-.02*s,cy-.55*s),(cx+.1*s,cy-.58*s),(cx+.06*s,cy-.33*s)])
    h=np.abs(np.sin((X+Y)*np.pi/(.13*s)))*np.abs(np.sin((X-Y)*np.pi/(.13*s))); return nut,cap,stem,h
def word(cx,cy,h,w="LEP",gap=.24):
    G=[hgnom.glyph(c) for c in w]; G=[cv2.dilate(cv2.copyMakeBorder(g,6,6,6,6,cv2.BORDER_CONSTANT),np.ones((6,6),np.uint8)) for g in G]; G=[cv2.resize(g,(max(1,int(g.shape[1]*h/g.shape[0])),int(h)),interpolation=cv2.INTER_AREA) for g in G]
    W=sum(g.shape[1] for g in G)+gap*h*(len(G)-1); x=cx-W/2; m=np.zeros((S,S),np.float32)
    for g in G: a,b=g.shape; y0=int(cy-a/2); x0=int(x); m[y0:y0+a,x0:x0+b]=np.maximum(m[y0:y0+a,x0:x0+b],g/255.); x+=b+gap*h
    return m
GOLD=np.float32([70,170,222]); 
def badge(shape,field,edge,metal,ac,wd,acs):
    A=poly(shape(1.)); F=poly(shape(.86)); im=np.ones((S,S,3),np.float32)*edge; im=im*(1-F[...,None])+np.float32(field)*F[...,None]
    im*=(1+.07*np.sin((X+Y*.25)*.55))[...,None]                                     # stitched twill
    nut,cap,stem,h=acorn(ac[0],ac[1],acs); M=np.float32(metal); lit=1.18-.55*np.clip((X-ac[0]+.36*acs)/(.72*acs),0,1)
    sh=cv2.GaussianBlur(np.roll(np.clip(nut+cap+stem,0,1),(12,12),(0,1)),(0,0),8); im*=(1-.45*sh)[...,None]
    im=im*(1-nut[...,None])+(M*lit[...,None])*nut[...,None]; im=im*(1-stem[...,None])+(M*.75)*stem[...,None]; c=(M*(lit*(.62+.5*h))[...,None]); im=im*(1-cap[...,None])+c*cap[...,None]
    w=word(*wd); im=im*(1-w[...,None])+M*1.12*w[...,None]; return np.clip(im+rng.normal(0,3,(S,S,1)),0,255),A
circ=lambda k=1.: ell(500,500,470*k,470*k)
D={"A":(shield,(40,52,34),GOLD*.85,GOLD,(500,365),(500,745,190),370),"B":(circ,(74,44,24),GOLD*.85,GOLD,(500,365),(500,740,185),370),"C":(shield,(58,76,68),(30,36,33),(30,34,31),(500,365),(500,745,190),370),"D":(acornshape,(38,50,33),GOLD*.85,GOLD,(500,370),(500,720,180),330)}
def put(I,im,A,q,k=8,gain=1.):
    q=np.float32(q); x0,y0=(q.min(0)-6).astype(int); x1,y1=(q.max(0)+8).astype(int); M=cv2.getPerspectiveTransform(np.float32([(0,0),(S,0),(S,S),(0,S)]),(q-np.float32([x0,y0]))*k); sz=(int(x1-x0)*k,int(y1-y0)*k)
    d=lambda v:cv2.resize(v,(int(x1-x0),int(y1-y0)),interpolation=cv2.INTER_AREA); a=cv2.warpPerspective(A,M,sz,flags=cv2.INTER_AREA); p=cv2.warpPerspective(im*A[...,None],M,sz,flags=cv2.INTER_AREA)
    R=I[y0:y1,x0:x1].astype(np.float32); sh=d(cv2.GaussianBlur(np.roll(a,(9,7),(0,1)),(0,0),6)); R*=(1-.5*sh)[...,None]; u=np.linspace(0,1,int(x1-x0))[None,:,None]; al=d(a)[...,None]; I[y0:y1,x0:x1]=np.clip(R*(1-al)+d(p)*gain*(.72+.36*u),0,255).round()
def base():
    I=cv2.imread("jobs/u1-belt-2/01.png"); f=I.astype(np.float32)
    # 1 blank patch off the sleeve: rows rebuilt from the clean cloth above and below, following the sleeve edge
    ya,yb=418,462; g=lambda y:next(x for x in range(285,340) if f[y,x].mean()<118); ea,eb=np.mean([g(y) for y in range(ya-3,ya+1)]),np.mean([g(y) for y in range(yb,yb+4)]); print("sleeve edge",ea,eb)
    ra,rb=f[ya-3:ya+1].mean(0),f[yb:yb+4].mean(0); xs=np.arange(290,356).astype(np.float32); tex=f[470:470+yb-ya,320:386]-cv2.GaussianBlur(f,(0,0),3)[470:470+yb-ya,320:386]
    for y in range(ya,yb):
        t=(y-ya)/(yb-ya); e=ea*(1-t)+eb*t; s=lambda r,e0:np.stack([np.interp(xs-e+e0,np.arange(f.shape[1]),r[:,c]) for c in range(3)],1); n=s(ra,ea)*(1-t)+s(rb,eb)*t; n[xs>e+3]+=tex[y-ya][xs>e+3]; w=np.clip((355-xs)/6,0,1)[:,None]; f[y,290:356]=f[y,290:356]*(1-w)+n*w
    I=np.clip(f,0,255).round().astype(np.uint8)
    # 2 chest acorns at 72 per cent
    x0,y0,x1,y1=458,370,520,440; r=I[y0:y1,x0:x1].copy(); hsv=cv2.cvtColor(r,cv2.COLOR_BGR2HSV); m=((hsv[...,1]>105)&(hsv[...,2]>60)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(st[1:,4])).astype(np.uint8); cv2.drawContours(m,cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],-1,1,-1); big=cv2.dilate(m,np.ones((9,9),np.uint8))
    yy,xx=np.nonzero(big==0); B=lambda x,y:np.stack([np.ones_like(x),x,y,x*y,x*x,y*y],-1).astype(np.float64); gy,gx=np.mgrid[0:r.shape[0],0:r.shape[1]]; cl=np.stack([B(gx/60,gy/60)@np.linalg.lstsq(B(xx/60,yy/60),r[yy,xx,c].astype(float),rcond=None)[0] for c in range(3)],-1)
    t=I[445:445+r.shape[0],470:470+r.shape[1]].astype(np.float32); cl+=np.random.default_rng(5).normal(0,1.6,cl.shape[:2])[...,None]; bm=cv2.GaussianBlur(big.astype(np.float32),(0,0),1.5)[...,None]; o=r*(1-bm)+cl*bm
    z=.72; ys,xs2=np.nonzero(m); cx,cy=xs2.mean(),ys.mean(); T=np.float32([[z,0,cx*(1-z)],[0,z,cy*(1-z)]]); wh=(r.shape[1],r.shape[0]); am=cv2.warpAffine(cv2.GaussianBlur(m.astype(np.float32),(0,0),.6),T,wh,flags=cv2.INTER_AREA)[...,None]; ai=cv2.warpAffine(r.astype(np.float32),T,wh,flags=cv2.INTER_AREA); s=cv2.GaussianBlur(np.roll(am[...,0],(2,2),(0,1)),(0,0),1.5)[...,None]
    I[y0:y1,x0:x1]=np.clip(o*(1-.4*s)*(1-am)+ai*am,0,255).round()
    # 3 name tag with the real letters
    c=I[385:445,555:650]; w=(c.min(2)>150).astype(np.uint8); w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); cn=max(cv2.findContours(w,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[:,0]+[555,385]; s_=cn.sum(1); d_=cn[:,0]-cn[:,1]; q=[cn[s_.argmin()],cn[d_.argmax()],cn[s_.argmax()],cn[d_.argmin()]]; q=np.float32(q)+np.float32([(-1,-1),(1,-1),(1,1),(-1,1)]); print("tag",q.tolist()); hgnom.put(I,q)
    return I
if __name__=="__main__":
    I=base(); cv2.imwrite("trial/suit3-base.png",I); P=[];Z=[]; big=[]
    for k,v in D.items():
        im,A=badge(*v); bg=np.full((S,S,3),90,np.float32); big.append(cv2.resize((bg*(1-A[...,None])+im*A[...,None]).astype(np.uint8),(480,480),interpolation=cv2.INTER_AREA)); O=I.copy()
        put(O,im,A,[(316,372),(365,375),(362,431),(311,428)]); cv2.imwrite(f"trial/suit3-badge-{k}.png",O); Z.append(cv2.resize(O[330:570,270:510],(480,480),interpolation=cv2.INTER_CUBIC))
    lab=lambda a,s:(cv2.rectangle(a,(0,0),(a.shape[1],58),(41,43,38),-1),cv2.putText(a,s,(18,41),0,1.1,(240,240,236),2,cv2.LINE_AA),a)[2]
    F=[lab(cv2.copyMakeBorder(cv2.resize(cv2.imread(f"trial/suit3-badge-{k}.png")[40:1740,210:810],(600,1700)),58,0,0,0,cv2.BORDER_CONSTANT),"Badge "+k) for k in D]; q=[cv2.resize(x,(600,600),interpolation=cv2.INTER_CUBIC) for x in big]; c=[cv2.resize(cv2.imread(f"trial/suit3-badge-{k}.png")[320:560,280:520],(600,600),interpolation=cv2.INTER_CUBIC) for k in D]
    cv2.imwrite("trial/holly-badge-choices.png",np.vstack([np.hstack(F),np.hstack(c),np.hstack(q)])); O=cv2.imread("trial/suit3-badge-A.png"); cv2.imwrite("trial/bd2.jpg",cv2.resize(O[330:580,280:670],(1872,1200),interpolation=cv2.INTER_CUBIC))
    cv2.imwrite("trial/bd.jpg",np.vstack([np.hstack(big),np.hstack(Z)]))
