"""D-100: character reference sheets, our own interpretation of the owner's layout. Text and frames are drawn as vectors by a browser, pictures are crops of approved pictures; nothing is repainted. Output 6144x4096.
Run: python refsheet.py artemis butler foaly ..."""
import sys,os,html,random,subprocess,cv2,numpy as np
from sheetdata import DATA
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE)); B=os.path.join(HERE,"build"); EDGE=os.path.join(os.environ["ProgramFiles(x86)"],"Microsoft/Edge/Application/msedge.exe"); cache={}
def crop(who,n,src,box=None):
    p=os.path.join(ROOT,src)
    if p not in cache: cache[p]=cv2.imread(p); assert cache[p] is not None,p
    i=cache[p]
    if box: x,y,w,h=box; i=i[max(y,0):y+h,max(x,0):x+w]
    f=f"{who}-{n}.png"; cv2.imwrite(os.path.join(B,f),i); return f,i
E=html.escape
def corner(): return "".join(f'<svg class="k k{i}" viewBox="0 0 20 20"><path d="M1 20V8L8 1H20" /><path d="M4 20V9.5L9.5 4H20" class="t"/></svg>' for i in range(4))
def panel(t,body,cls="",st=""): return f'<section class="p {cls}" style="{st}">{corner()}<h2><span>{E(t)}</span></h2><div class="in">{body}</div></section>'
def banner(kind):
    r=random.Random(7); W,H=640,70; o=[]
    def ridge(b,a,st): return "M0 0"+"".join(f"L{x} {b+r.uniform(-a,a):.1f}" for x in range(0,W+1,st))+f"L{W} 0Z"
    if kind=="fairy":
        o.append(f'<path d="{ridge(20,9,14)}" fill="#0b1d17"/><path d="{ridge(11,7,9)}" fill="#050f0c"/>')
        for d,c in((0,"#1a4435"),(1,"#102c22")):
            x=20
            while x<W-20:
                w=r.uniform(14,34); h=r.uniform(9,26)-6*d; o.append(f'<path d="M{x:.0f} {H}V{H-h:.0f}Q{x+w/2:.0f} {H-h-w*.45:.0f} {x+w:.0f} {H-h:.0f}V{H}Z" fill="{c}"/>'); x+=w+r.uniform(0,8)
        o.append('<g stroke="#c79a4a" stroke-width=".6" fill="#1b4536"><path d="M282 62V48A38 34 0 0 1 358 48V62Z"/><path d="M282 48H358M301 48Q304 24 320 14Q336 24 339 48M320 14V62M289 33H351" fill="none"/></g>')
        for _ in range(230): o.append(f'<circle cx="{r.uniform(20,W-20):.1f}" cy="{H-r.uniform(2,24):.1f}" r="{r.uniform(.35,.95):.2f}" fill="#f2c063" opacity="{r.uniform(.35,1):.2f}"/>')
    else:
        o.append('<circle cx="520" cy="20" r="9" fill="#d9cda6" opacity=".75"/>')
        for _ in range(70): o.append(f'<circle cx="{r.uniform(0,W):.0f}" cy="{r.uniform(2,38):.0f}" r=".5" fill="#e8dcb5" opacity="{r.uniform(.2,.8):.2f}"/>')
        o.append(f'<path d="M0 {H}V56Q120 40 240 52T470 48T{W} 55V{H}Z" fill="#0a1a15"/><g fill="#06110d" stroke="#8a6c37" stroke-width=".5"><path d="M236 70V40H262V28L268 18L274 28V40H300V32L320 22L340 32V40H366V28L372 18L378 28V40H404V70Z"/></g>')
        for x in list(range(242,262,7))+list(range(279,300,7))+list(range(306,338,8))+list(range(345,366,7))+list(range(382,402,7)):
            for y in(45,55): o.append(f'<rect x="{x}" y="{y}" width="2.6" height="5" fill="#f2c063" opacity="{r.uniform(.3,1):.2f}"/>')
        for x in range(8,W,9):
            if not 225<x<412: h=r.uniform(8,20); o.append(f'<path d="M{x-6} 70Q{x-7} {68-h:.0f} {x} {66-h:.0f}Q{x+7} {68-h:.0f} {x+6} 70Z" fill="#050d0a"/>')
    return f'<svg class="ban" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMax slice">{"".join(o)}</svg>'
CREST='<svg class="crest" viewBox="0 0 60 70"><path d="M30 2L57 9V36Q55 57 30 68Q5 57 3 36V9Z" fill="#0b2119" stroke="#c79a4a" stroke-width="2.4"/><path d="M30 7L52 13V36Q50 53 30 62Q10 53 8 36V13Z" fill="none" stroke="#8a6c37"/><path d="M15 32Q15 18 30 17Q45 18 45 32Z" fill="#c79a4a"/><path d="M29 17V11H32V17" fill="#c79a4a"/><path d="M17 35H43Q42 49 30 56Q18 49 17 35Z" fill="#a37b36"/><path d="M19 27H41M22 22H38" stroke="#5c451d" stroke-width="1"/></svg>'
FCREST=CREST[:CREST.index('<path d="M15 32')]+'<path d="M20 17H42L41 25H40Q39 20 34 20H29V32H33Q36 32 36 29H38V38H36Q36 35 33 35H29V46Q29 49 32 49V51H21V49Q24 49 24 46V22Q24 19 20 19Z" fill="#c79a4a"/></svg>'
LEAF='<svg class="leaf {c}" viewBox="0 0 40 90"><path d="M34 88Q6 60 12 4" fill="none" stroke="#a37b36" stroke-width="1.3"/>'+"".join(f'<path transform="translate({x} {y}) rotate({a})" d="M0 0Q6 -5 14 0Q6 5 0 0Z" fill="#a37b36"/>' for x,y,a in((27,79,190),(27,79,-70),(19,65,200),(19,65,-60),(14,49,205),(14,49,-50),(12,33,215),(12,33,-45),(11,17,225),(12,17,-45),(12,5,-90)))+'</svg>'
CSS="""*{box-sizing:border-box;margin:0;padding:0}html,body{width:1536px;height:1024px;overflow:hidden}.rul{position:absolute;inset:0;width:100%;height:100%}.rul path{stroke:#1c1c1c;stroke-width:1.1;fill:none}.rul.lt path{stroke:#f1ead8}.rul.lt text{fill:#f1ead8 !important}.rul text{font:12.5px 'Segoe UI',Arial,sans-serif;fill:#161616;text-anchor:end}body{background:radial-gradient(ellipse at 50% 35%,#0a2119,#04100c 75%);color:#e9dfc4;font:13.5px/1.32 'Palatino Linotype','Book Antiqua',serif;font-variant-numeric:lining-nums;color:#f4ecd6;position:relative}
h1,h2,.lab,.hd{font-family:"Palatino Linotype","Book Antiqua",serif;letter-spacing:.09em;text-transform:uppercase;color:#e3bd74;font-weight:400}
.top{position:absolute;left:0;top:0;width:1536px;height:72px;border-bottom:1.5px solid #a37b36}.crest{position:absolute;left:32px;top:5px;height:74px;z-index:3}.hd{position:absolute;left:112px;top:12px;font-size:24px;line-height:1.1}.hd small{display:block;font-size:14.5px;letter-spacing:.16em;margin-top:4px;color:#cdb98b}.ban{position:absolute;left:500px;top:0;width:680px;height:71px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent)}
.proj{position:absolute;right:26px;top:17px;border:1.2px solid #a37b36;padding:7px 18px;font-size:13px;clip-path:polygon(9px 0,calc(100% - 9px) 0,100% 50%,calc(100% - 9px) 100%,9px 100%,0 50%)}
.name{position:absolute;left:16px;top:80px;width:1504px;height:70px;border:1.2px solid #a37b36;border-left:0;border-right:0;display:flex;align-items:center;padding:0 52px;background:#071812aa}.name h1{font-size:36px;flex:1;white-space:nowrap}.name h1 i{font-size:17px;letter-spacing:.05em;color:#cdb98b;margin-left:14px;text-transform:none}.meta{display:grid;grid-template-columns:auto auto;gap:5px 40px;border-left:1px solid #a37b36;padding-left:26px}.meta div{display:flex;gap:9px;align-items:baseline;font-size:16px}.meta .lab{font-size:13px;min-width:98px}.leaf{position:absolute;top:0;height:70px}.lr{transform:scaleX(-1);right:0}.ll{left:0}
.p{position:absolute;border:1.2px solid #a37b36;background:#06150fcc;border-radius:3px}.k{position:absolute;width:20px;height:20px;fill:none;stroke:#e3bd74;stroke-width:1.5}.k .t{stroke:#8a6c37;stroke-width:.8}.k0{left:-3px;top:-3px}.k1{right:-3px;top:-3px;transform:scaleX(-1)}.k2{left:-3px;bottom:-3px;transform:scaleY(-1)}.k3{right:-3px;bottom:-3px;transform:scale(-1)}
h2{position:absolute;top:-11px;left:0;right:0;text-align:center;font-size:14.5px;line-height:1;z-index:2}h2 span{display:inline-block;background:#081c15;border:1.1px solid #a37b36;padding:4px 20px 3px;clip-path:polygon(9px 0,calc(100% - 9px) 0,100% 50%,calc(100% - 9px) 100%,9px 100%,0 50%)}
.in{position:absolute;inset:16px 10px 9px}.fill{width:100%;height:100%;object-fit:cover;display:block;border-radius:2px}.port .in{inset:14px 7px 7px}.strip{position:absolute;inset:0 0 20px;border-radius:2px;overflow:hidden}.strip img{width:100%;height:100%;object-fit:contain;display:block}.vl{position:absolute;bottom:0;transform:translateX(-50%);font-size:13px}
.g{display:grid;gap:7px;height:100%}.c{display:flex;flex-direction:column;min-height:0;min-width:0}.c .w{flex:1;min-height:0;border:1px solid #7d6231;border-radius:3px;overflow:hidden;background:#99948c}.c .w img{width:100%;height:100%;object-fit:cover;display:block}.c.ct .w img{object-fit:contain}.c .lab{font-size:12px;text-align:center;padding-top:3px;line-height:1.08;letter-spacing:.01em;color:#f0cf8c}
table{width:100%;border-collapse:collapse}td{border-bottom:1px solid #7d623166;padding:2.6px 4px;vertical-align:top}td:first-child{color:#e3bd74;white-space:nowrap;padding-right:9px}td:last-child{color:#d3dac8;font-size:13px;text-align:right;white-space:nowrap}
ul{list-style:none}li{padding:2.6px 0 2.6px 13px;border-bottom:1px solid #7d623155;position:relative}li:before{content:"";position:absolute;left:2px;top:8px;width:5px;height:5px;border-radius:50%;background:#c79a4a}
.q{font-style:italic;font-size:17px;line-height:1.18;text-align:center;padding:4px 4px}.q small{display:block;font-style:normal;font-size:13px;color:#d3dac8;margin-top:2px}.q+.q{border-top:1px solid #7d623177}
.sw{display:grid;grid-template-columns:50px 1fr;gap:6px 11px;align-items:center;height:100%}.sw b{display:block;height:100%;max-height:30px;min-height:20px;border:1px solid #c79a4a;border-radius:4px}.sw span small{color:#d3dac8;display:block;font-size:12.5px;line-height:1.1}
.ft{position:absolute;left:20px;right:20px;bottom:3px;font-size:12px;color:#d3dac8;display:flex;justify-content:space-between}"""
def cells(who,key,L,cols,ct=False,w=None):
    o=[]
    for n,(l,s,b) in enumerate(L):
        f,i=crop(who,f"{key}{n}",s,b); g=np.median(np.concatenate([i[:9].reshape(-1,3),i[-9:].reshape(-1,3),i[:,:9].reshape(-1,3),i[:,-9:].reshape(-1,3)]),0)[::-1].astype(int); o.append(f'<div class="c{" ct" if ct else ""}"><div class="w" style="background:rgb({g[0]},{g[1]},{g[2]})"><img src="{f}"></div><div class="lab">{E(l)}</div></div>')
    return f'<div class="g" style="grid-template-columns:{" ".join(f"{x}fr" for x in(w or [1]*cols))}">{"".join(o)}</div>'
def ruler(who,R):
    """Covers the small old ruler with the backdrop beside it, adds room on the left, returns a large sharp ruler as SVG."""
    x,pad,y0,k,top,step,padR=R; f=os.path.join(B,who+"-body.png"); i=cv2.imread(f).astype(np.float32)
    if x: c=cv2.GaussianBlur(np.median(i[:,x+4:x+24],1).reshape(-1,1,3),(1,151),30).reshape(-1,1,3); i[:,:x]=c+np.random.default_rng(1).normal(0,1.2,(i.shape[0],x,1))
    if pad: c=cv2.GaussianBlur(np.median(i[:,:20],1).reshape(-1,1,3),(1,151),30).reshape(-1,1,3); i=np.concatenate([np.repeat(c,pad,1)+np.random.default_rng(2).normal(0,1.2,(i.shape[0],pad,1)),i],1)
    w0=i.shape[1]; c=cv2.GaussianBlur(np.median(i[:,-20:],1).reshape(-1,1,3),(1,151),30).reshape(-1,1,3); i=np.concatenate([i,np.repeat(c,padR,1)+np.random.default_rng(3).normal(0,1.2,(i.shape[0],padR,1))],1)
    i=np.clip(i,0,255).astype(np.uint8); cv2.imwrite(f,i); h,w=i.shape[:2]; W,H=697.6,352.6; z=min(W/w,H/h); ox,oy=(W-w*z)/2,(H-h*z)/2; Y=lambda v:oy+(y0-k*v)*z; X=33; o=[f'<path d="M{X} {Y(0):.1f}V{Y(top):.1f}"/>']; V=[v for v in range(0,int(top)+1,step) if v==0 or (top-v)*k*z>11]
    for v in V: o.append(f'<path d="M{X} {Y(v):.1f}h8"/><text x="{X-4}" y="{Y(v)+4:.1f}">{v}</text>')
    o.append(f'<path d="M{X} {Y(top):.1f}h14"/><text x="{X-4}" y="{Y(top)+4:.1f}" font-weight="bold">{round(top)}</text><text x="{X-4}" y="{Y(top)-10:.1f}">cm</text>')
    X=W-31; o.append(f'<path d="M{X} {Y(0):.1f}V{Y(top):.1f}"/>'); T=top/2.54
    for v in [v for v in range(0,int(T)+1,6 if T<60 else 12) if v==0 or (T-v)*2.54*k*z>13]: o.append(f'<path d="M{X} {Y(v*2.54):.1f}h-8"/><text x="{X+4}" y="{Y(v*2.54)+4:.1f}" style="text-anchor:start">{v}</text>')
    o.append(f'<path d="M{X} {Y(top):.1f}h-14"/><text x="{X+4}" y="{Y(top)+4:.1f}" font-weight="bold" style="text-anchor:start">{T:.1f}</text><text x="{X+4}" y="{Y(top)-10:.1f}" style="text-anchor:start">in</text>'.replace(".0</text>","</text>"))
    return i,w0/w,f'<svg class="rul" viewBox="0 0 {W} {H}">{"".join(o)}</svg>'
def make(who):
    D=DATA[who]; port,_=crop(who,"port",*D["portrait"]); st,si=crop(who,"body",*D["body"]); si,sh,rul=ruler(who,D["ruler"]); c,c2=[z.reshape(-1,3).mean(0)[::-1].astype(int) for z in(si[4:40,4:40],si[-40:-4,4:40])]; ink=D.get("ink")
    if ink: rul=rul.replace('<svg class="rul"',f'<svg class="rul lt"')
    P=[]; a=P.append
    a(panel("Portrait",f'<img class="fill" src="{port}" style="object-position:{D.get("pos","50% 30%")}">',"port","left:16px;top:168px;width:318px;height:400px"))
    W=720; a(panel(f'Full body: {D["height"]}',f'<div class="strip" style="background:linear-gradient(rgb({c[0]},{c[1]},{c[2]}) 50%,rgb({c2[0]},{c2[1]},{c2[2]}) 50%)"><img src="{st}">{rul}</div>'+"".join(f'<div class="lab vl" style="left:{x*sh:.1f}%">{E(l)}</div>' for l,x in D["labels"]),"",f"left:350px;top:168px;width:{W}px;height:400px"))
    a(panel("Head and hair studies",cells(who,"h",D["heads"],3),"","left:1086px;top:168px;width:434px;height:400px"))
    a(panel("From the books",'<table>'+"".join(f'<tr><td>{E(f)}</td><td>“{E(q)}”</td><td>{E(l)}</td></tr>' for f,q,l in D["canon"])+'</table>',"","left:16px;top:592px;width:470px;height:204px"))
    a(panel(D.get("exprtitle","Expressions"),cells(who,"e",D["expr"],len(D["expr"])),"","left:502px;top:592px;width:668px;height:204px"))
    a(panel("Key descriptions (verbatim)","".join(f'<div class="q">“{E(q)}”<small>{E(l)}</small></div>' for q,l in D["quotes"]),"","left:1186px;top:592px;width:334px;height:204px"))
    a(panel(D["itemtitle"],cells(who,"i",D["items"],len(D["items"]),D.get("itemct",False),D.get("itemw")),"","left:16px;top:820px;width:600px;height:180px"))
    a(panel("Clothing and details",cells(who,"d",D["details"],len(D["details"])),"","left:632px;top:820px;width:338px;height:180px"))
    sw=[]
    for l,t,s,b in D["palette"]:
        _,i=crop(who,"sw",s,b); m=np.median(i.reshape(-1,3),0)[::-1].astype(int); sw.append(f'<b style="background:rgb({m[0]},{m[1]},{m[2]})"></b><span>{E(l)}<small>{E(t)}</small></span>')
    a(panel("Colours",f'<div class="sw">{"".join(sw)}</div>',"","left:986px;top:820px;width:218px;height:180px"))
    a(panel("Our own choices",'<ul>'+"".join(f"<li>{E(x)}</li>" for x in D["choices"])+'</ul>',"","left:1220px;top:820px;width:300px;height:180px"))
    f=D["world"]=="fairy"; m="".join(f'<div><span class="lab">{E(k)}</span>{E(v)}</div>' for k,v in D["meta"])
    H=f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body><div class="top">{banner(D["world"])}{CREST if f else FCREST}<div class="hd">{D.get("head") or ("LEP · Lower Elements" if f else "Fowl Manor · Mud People")}<small>Character reference sheet</small></div><div class="proj lab">Artemis Fowl fan art</div></div><div class="name">{LEAF.format(c="ll")}{LEAF.format(c="lr")}<h1>{E(D["name"])}<i>{E(D["sub"])}</i></h1><div class="meta">{m}</div></div>{"".join(P)}<div class="ft"><span>Unofficial, non-commercial fan art. The character belongs to Eoin Colfer and his publishers.</span><span>Words in quotation marks are exact words from the novels</span></div>'
    h=os.path.join(B,who+".html"); open(h,"w",encoding="utf-8").write(H); out=os.path.join(HERE,f'{who}-reference-sheet-{D.get("v","v1")}.png')
    subprocess.run([EDGE,"--headless=new","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files",f"--user-data-dir={os.path.join(B,'profile-'+who)}","--force-device-scale-factor=4","--window-size=1536,1024","--virtual-time-budget=8000",f"--screenshot={out}","file:///"+h.replace("\\","/")],capture_output=True,timeout=100)
    i=cv2.imread(out); print(who,i.shape); cv2.imwrite(os.path.join(B,who+"-view.jpg"),cv2.resize(i,(2048,1365),interpolation=cv2.INTER_AREA),[1,92])
if __name__=="__main__":
    for w in sys.argv[1:]: make(w)
