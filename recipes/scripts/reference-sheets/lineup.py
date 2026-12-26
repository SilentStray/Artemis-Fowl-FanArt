"""Height line-up of all characters with approved pictures, same scale, same floor (owner's request 2026-12-26). Figures are cut from approved pictures, not redrawn; only the backdrop is replaced."""
import cv2,numpy as np,os,subprocess
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from refsheet import *
R=ROOT+"/"; K=12.7   # px per cm
# name, picture, crop, head-top y and sole y inside the crop (None = measured), cm, text, source of the height
FIG=[("Domovoi Butler","local-assets/reference-sheets/build/butler-body.png",(215,0,690,1650),(60,1600),208,"our choice; books: almost seven feet"),
("Juliet Butler","local-assets/reference-sheets/build/juliet-strip.png",(520,0,740,2920),(170,2770),168,"our choice"),
("Artemis Fowl II","local-assets/reference-sheets/build/artemis-strip.png",(450,0,730,2920),(170,2770),146,"age 12, our estimate"),
("Foaly","local-assets/AF-004/debut/concepts-1/jobs/b6-tq-1/01.png",None,(80,1269),130,"to the top of the head, our choice"),
("Julius Root","characters/AF-006-julius-root/references/debut/root-debut-v1-command-uniform.png",None,None,97,"our choice; books: just over three feet"),
("Holly Short","local-assets/reference-sheets/build/holly-body.png",(380,0,910,2920),(170,2770),91.44,"from the books: exactly three feet"),
("Mulch Diggums","local-assets/AF-005/debut/concepts-1/references/body-4-final.png",None,(199,1107),91,"our choice; books: barely three feet")]
def mask(i):
    """BiRefNet through the local ComfyUI, cached by picture content."""
    import hashlib,json,time,urllib.request as u
    k=hashlib.sha256(i.tobytes()).hexdigest()[:12]; f=f"{B}/mask-{k}.png"; C=os.environ["COMFY_DIR"]
    if not os.path.exists(f):
        cv2.imwrite(f"{C}/input/af-lineup-{k}.png",i); n=lambda t,**q:{"class_type":t,"inputs":q}
        G={"1":n("LoadImage",image=f"af-lineup-{k}.png"),"2":n("LoadBackgroundRemovalModel",bg_removal_name="birefnet.safetensors"),"3":n("RemoveBackground",bg_removal_model=["2",0],image=["1",0]),"4":n("MaskToImage",mask=["3",0]),"5":n("SaveImage",images=["4",0],filename_prefix=f"artemis_studio/lineup/mask-{k}")}
        p=json.load(u.urlopen(u.Request("http://127.0.0.1:8188/prompt",json.dumps({"prompt":G,"front":True}).encode(),{"Content-Type":"application/json"})))["prompt_id"]
        for _ in range(400):
            h=json.load(u.urlopen("http://127.0.0.1:8188/history/"+p))
            if p in h: break
            time.sleep(1)
        o=h[p]["outputs"]["5"]["images"][0]; cv2.imwrite(f,cv2.imread(f"{C}/output/{o['subfolder']}/{o['filename']}",0))
    return cv2.imread(f,0)
def cut(f,box):
    i=cv2.imread(R+f); assert i is not None,f
    if box: x,y,w,h=box; i=i[y:y+h,x:x+w]
    h,w=i.shape[:2]; a=i.astype(np.float32); e=max(8,w//45); L=cv2.GaussianBlur(np.median(a[:,:e],1).reshape(-1,1,3),(1,101),25).reshape(-1,1,3); Q=cv2.GaussianBlur(np.median(a[:,-e:],1).reshape(-1,1,3),(1,101),25).reshape(-1,1,3); t=np.linspace(0,1,w)[None,:,None]; bg=L*(1-t)+Q*t; d=cv2.GaussianBlur(abs(a-bg),(0,0),1.2).max(-1)
    M=mask(i).astype(np.float32)/255; z=900/h; M=np.clip((M-.35)/.5,0,1); g=(cv2.resize(M,(int(w*z),900),interpolation=cv2.INTER_AREA)>.5).astype(np.uint8)
    return a,bg,M,g,z
def main():
    W=int(1480*4); H=int(744*4); base=H-int(11*K); y=np.linspace(0,1,H)[:,None,None]; tgt=(np.float32([158,163,168])*(1.03-.13*y)); C=np.repeat(tgt,W,1).astype(np.float32); f0=base-int(6*K); C[f0:]*=np.linspace(1,1.05,H-f0)[:,None,None]
    from concurrent.futures import ThreadPoolExecutor as TP; P=[]; list(TP(6).map(lambda q:cut(q[1],q[2]),FIG))
    for n,f,b,ends,cm,src in FIG:
        a,bg,M,g,z=cut(f,b); ys=np.where(g.sum(1)>3)[0]; top,bot=ends or (ys.min()/z,(ys.max()+1)/z); xs=np.where(g.any(0))[0]; k=K*cm/(bot-top); P.append((n,a,bg,M,k,top,bot,xs.min()/z*k,(xs.max()+1)/z*k,cm,src)); print(n,"scale",round(k,2),"ends",round(top),round(bot),"seen",round(ys.min()/z),round(ys.max()/z))
    left=int(26*K); hw=[(p[8]-p[7])/2 for p in P]; right=W-int(16*K); LW=4*178   # names need 178 px each
    def place(m):
        c=[left+hw[0]+m/2]
        for q in range(1,len(P)): c.append(c[-1]+max(LW,hw[q-1]+hw[q]+m))
        return c
    lo,hi=0,2000
    for _ in range(40):
        m=(lo+hi)/2; lo,hi=(m,hi) if place(m)[-1]+hw[-1]+m/2<=right else (lo,m)
    CX=place(lo); print("gap",round(lo/4),"last edge",round((CX[-1]+hw[-1])/4),"limit",round(right/4)); X=[]
    for v in range(0,220,20): yy=int(base-v*K); C[yy-1:yy+2,left-40:]*=.93
    for (n,a,bg,M,k,top,bot,x0,x1,cm,src),cx in zip(P,CX):
        x=cx-(x1-x0)/2
        it=cv2.INTER_AREA if k<1 else cv2.INTER_LANCZOS4; r=lambda q:cv2.resize(q,(int(a.shape[1]*k),int(a.shape[0]*k)),interpolation=it); a2,b2,m2=r(a),r(np.repeat(bg,1,1).astype(np.float32)),np.clip(r(M),0,1)[...,None]; oy=int(base-bot*k); ox=int(x-x0); h,w=a2.shape[:2]; ya,yb=max(0,oy),min(H,oy+h); xa,xb=max(0,ox),min(W,ox+w); s=(slice(ya-oy,yb-oy),slice(xa-ox,xb-ox)); D=C[ya:yb,xa:xb]
        ratio=np.clip(a2[s]/np.maximum(b2[s],1),0,1); g1=ratio.mean(-1,keepdims=True); hh,ww=g1.shape[:2]; fx=np.clip(np.minimum(np.arange(ww),np.arange(ww)[::-1])/90,0,1)[None,:,None]; low=np.clip((np.arange(hh)[:,None,None]-(hh-(yb-base)-22*K))/(6*K),0,1); g1=1-(1-g1)*fx*low; g1=np.where(g1>.985,1,g1); C[ya:yb,xa:xb]=D*g1*(1-m2[s])+a2[s]*m2[s]; X.append(((x+(x1-x0)/2)/W,n,cm,src))
    cv2.imwrite(B+"/lineup.png",np.clip(C,0,255).astype(np.uint8))
    Y=lambda v:(base-v*K)/4; rul="".join(f'<path d="M46 {Y(v):.1f}h{14 if v%20==0 else 7}"/>'+(f'<text x="40" y="{Y(v)+5:.1f}">{v}</text>' if v%20==0 else "") for v in range(0,211,10))+f'<path d="M46 {Y(0):.1f}V{Y(210):.1f}M1434 {Y(0):.1f}V{Y(84*2.54):.1f}"/><text x="40" y="{Y(210)-4:.1f}">cm</text><text x="1440" y="{Y(84*2.54)-16:.1f}" style="text-anchor:start">in</text>'+"".join(f'<path d="M1434 {Y(v*2.54):.1f}h-{14 if v%12==0 else 7}"/>'+(f'<text x="1440" y="{Y(v*2.54)+5:.1f}" style="text-anchor:start">{v}</text>' if v%12==0 else "") for v in range(0,85,6))
    lab=""
    for c,n,cm,src in X:
        half=round(cm/2.54*2); ft,h2=divmod(half,24); inn=f"{h2//2 or ''}{'½' if h2%2 else ''}" or '0'; lab+=f'<div class="nm" style="left:{c*100:.2f}%"><b>{E(n)}</b><i>{cm:g} cm / {half/2:g} inches</i><em>{ft} ft {inn} in</em><span>{E(src)}</span></div>'; 
    tops="".join(f'<path class="dash" d="M{c*1480-62-(54 if n=="Foaly" else 0):.0f} {Y(cm):.1f}h124"/>' for c,n,cm,src in X)
    css=CSS+""".rul text{font-size:17px}.nm{text-wrap:balance;position:absolute;bottom:-1px;transform:translate(-50%,100%);text-align:center;width:176px;line-height:1.2}.nm b{display:block;font-size:20px;font-weight:400;color:#f0cf8c;letter-spacing:.04em}.nm i{display:block;font-style:normal;font-size:18px}.nm em{display:block;font-style:normal;font-size:15px}.nm span{display:block;font-size:13.5px;color:#d3dac8}.dash{stroke:#7a2f1c!important;stroke-dasharray:5 4}"""
    HT=f'<!doctype html><meta charset="utf-8"><style>{css}</style><body><div class="top">{banner("fairy")}{CREST}<div class="hd">Artemis Fowl<small>Height comparison sheet</small></div><div class="proj lab">Artemis Fowl fan art</div></div><section class="p" style="left:12px;top:98px;width:1512px;height:898px">{corner()}<h2><span>Everyone at the same scale, book 1</span></h2><div style="position:absolute;left:15px;top:20px;width:1480px;height:744px"><img src="lineup.png" style="width:1480px;height:744px;display:block;border-radius:2px"><svg class="rul" viewBox="0 0 1480 744">{rul}{tops}</svg>{lab}</div></section><div class="ft"><span>Unofficial, non-commercial fan art. The characters belong to Eoin Colfer and his publishers.</span></div>'
    h=B+"/lineup.html"; open(h,"w",encoding="utf-8").write(HT); out=HERE+"/height-comparison-sheet-v3.png"
    subprocess.run([EDGE,"--headless=new","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files",f"--user-data-dir={os.path.join(B,'profile-lineup')}","--force-device-scale-factor=4","--window-size=1536,1024","--virtual-time-budget=8000",f"--screenshot={out}","file:///"+h.replace("\\","/")],capture_output=True,timeout=100); i=cv2.imread(out); print(i.shape); cv2.imwrite(B+"/lineup-view.jpg",cv2.resize(i,(2048,1365),interpolation=cv2.INTER_AREA),[1,92])
if __name__=="__main__": main()
