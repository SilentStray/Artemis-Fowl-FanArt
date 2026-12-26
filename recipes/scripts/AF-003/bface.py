import json,hashlib,os
from PIL import Image,ImageDraw,ImageFont
os.makedirs("sheets",exist_ok=True)
F=lambda s,b=1: ImageFont.truetype("C:/Windows/Fonts/"+("arialbd.ttf" if b else "arial.ttf"),s); H=lambda p:hashlib.sha256(open(p,"rb").read()).hexdigest()
L="references/locked-face-v1-C.png"
A=[("Front","jobs/v1-front-2/01.png"),("Three-quarter, left (locked face)",L),("Three-quarter, right","jobs/v1-tq-r-1/01.png"),("Left","references/side-left-v1.png"),("Right","references/side-right-v1.png"),("Back","jobs/v1-back-2/01.png")]
B=[("Stern","jobs/x1-determined/01.png"),("Faint smile","jobs/x1-smile/01.png"),("Suspicious","jobs/x1-suspicious/01.png"),("Surprised","jobs/x2-surprised/01.png"),("Worried","jobs/x1-worried/01.png"),("Cold anger","jobs/x1-angry/01.png"),("On watch","jobs/x1-alert/01.png")]
S=Image.new("RGB",(3400,1650),(38,43,41)); d=ImageDraw.Draw(S); d.text((60,45),"Domovoi Butler, book 1",fill=(240,240,236),font=F(72)); d.text((60,135),"Face and expressions  ·  about forty, shaved head, eyes a blue that is almost black  ·  draft for approval",fill=(180,186,182),font=F(38,0))
def row(items,y,g=20):
    w=(3280-g*(len(items)-1))//len(items); h=round(w*1.23)
    for i,(t,p) in enumerate(items):
        im=Image.open(p).convert("RGB"); W,h0=im.size; im=im.resize((w,h),Image.LANCZOS,box=(0,0,W,W*h/w)); x=60+i*(w+g); S.paste(im,(x,y)); d.text((x+w/2,y+h+34),t,fill=(230,230,226),font=F(31),anchor="mm")
    return y+h
y=row(A,230); row(B,y+110); o="sheets/butler-debut-face-sheet-v1.png"; assert not os.path.exists(o); S.save(o); S.resize((1700,825),Image.LANCZOS).save("sheets/_face1.jpg",quality=93)
json.dump({"sheet":o,"sha256":H(o),"status":"draft, not approved","locked_face":"D-037","sources":{t:{"file":p,"sha256":H(p)} for t,p in A+B},"note":"Side view: far eyebrow and lashes removed from the outline by bprofile.py. Right view is the left view mirrored.","rejected":{"x1-surprised":"too open for him"}},open("sheets/butler-debut-face-sheet-v1.json","w"),indent=2)
