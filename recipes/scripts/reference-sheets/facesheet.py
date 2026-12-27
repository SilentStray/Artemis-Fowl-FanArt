"""Face sheet in the style of refsheet.py: seven angles, seven expressions, close studies, book words, our choices. Output 6144x4096. Nothing is repainted.
Run: python facesheet.py holly"""
import sys,os,subprocess,cv2
sys.path.insert(0,".")
from refsheet import *
from facedata import FACES
def makeface(who):
    D=FACES[who]; k=who+"-face"; P=[]; a=P.append; full="left:16px;width:1504px;"
    a(panel("Angles",cells(k,"h",D["heads"],7),"",full+"top:168px;height:302px")); a(panel("Expressions",cells(k,"e",D["expr"],7),"",full+"top:492px;height:302px"))
    a(panel("Close studies",cells(k,"i",D["items"],len(D["items"])),"","left:16px;top:816px;width:690px;height:184px"))
    a(panel("From the books",'<table>'+"".join(f'<tr><td>{E(f)}</td><td>“{E(q)}”</td><td>{E(l)}</td></tr>' for f,q,l in D["canon"])+'</table>',"","left:722px;top:816px;width:446px;height:184px"))
    a(panel("Our own choices",'<ul>'+"".join(f"<li>{E(x)}</li>" for x in D["choices"])+'</ul>',"","left:1184px;top:816px;width:336px;height:184px"))
    m="".join(f'<div><span class="lab">{E(x)}</span>{E(v)}</div>' for x,v in D["meta"]); f=D["world"]=="fairy"
    H=f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><body><div class="top">{banner(D["world"])}{CREST if f else FCREST}<div class="hd">{"LEP · Lower Elements" if f else "Fowl Manor · Mud People"}<small>Face sheet</small></div><div class="proj lab">Artemis Fowl fan art</div></div><div class="name">{LEAF.format(c="ll")}{LEAF.format(c="lr")}<h1>{E(D["name"])}<i>{E(D["sub"])}</i></h1><div class="meta">{m}</div></div>{"".join(P)}<div class="ft"><span>Unofficial, non-commercial fan art. The character belongs to Eoin Colfer and his publishers.</span><span>Words in quotation marks are exact words from the novels</span></div>'
    h=os.path.join(B,k+".html"); open(h,"w",encoding="utf-8").write(H); out=os.path.join(HERE,f'{who}-face-sheet-{D["v"]}.png')
    subprocess.run([EDGE,"--headless=new","--disable-gpu","--hide-scrollbars","--allow-file-access-from-files",f"--user-data-dir={os.path.join(B,'profile-'+k)}","--force-device-scale-factor=4","--window-size=1536,1024","--virtual-time-budget=8000",f"--screenshot={out}","file:///"+h.replace("\\","/")],capture_output=True,timeout=100)
    i=cv2.imread(out); print(who,i.shape); cv2.imwrite(os.path.join(B,k+"-view.jpg"),cv2.resize(i,(2048,1365),interpolation=cv2.INTER_AREA),[1,92])
if __name__=="__main__":
    for w in sys.argv[1:]: makeface(w)
