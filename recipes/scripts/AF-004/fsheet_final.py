import json,hashlib,os
from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=1: ImageFont.truetype("C:/Windows/Fonts/"+("arialbd.ttf" if b else "arial.ttf"),s); H=lambda p:hashlib.sha256(open(p,"rb").read()).hexdigest()
A=[("Front","references/front-v1.png"),("Three-quarter, right (locked face)","references/locked-face-v3.png"),("Three-quarter, left","references/three-quarter-mirrored-v1.png"),("Left","references/side-left-v1.png"),("Right","references/side-right-v1.png"),("Back","jobs/v3-back-1/01.png")]
B=[("Smug","smug"),("Suspicious","suspicious"),("Sulking","pout"),("Surprised","surprised"),("Worried","worried"),("Annoyed","annoyed"),("Thinking","thinking")]; B=[(t,f"jobs/x3-{k}/01.png") for t,k in B]
S=Image.new("RGB",(3400,1650),(38,43,41)); d=ImageDraw.Draw(S); d.text((60,45),"Foaly, book 1",fill=(240,240,236),font=F(72)); d.text((60,135),"Face and expressions  ·  curled horns, tinfoil hat, golden eyes",fill=(180,186,182),font=F(38,0))
def row(items,y,g=20):
    w=(3280-g*(len(items)-1))//len(items); h=round(w*1.23)
    for i,(t,p) in enumerate(items):
        im=Image.open(p).convert("RGB"); W,h0=im.size; im=im.resize((w,h),Image.LANCZOS,box=(0,0,W,W*h/w)); x=60+i*(w+g); S.paste(im,(x,y)); d.text((x+w/2,y+h+34),t,fill=(230,230,226),font=F(29),anchor="mm")
    return y+h
y=row(A,230); row(B,y+110); o="sheets/foaly-debut-face-sheet-v1-final.png"; assert not os.path.exists(o); S.save(o); S.resize((1900,922),Image.LANCZOS).save("trial/_facef.jpg",quality=93)
json.dump({"sheet":o,"sha256":H(o),"status":"approved, D-047","locked_face":"D-045","sources":{t:{"file":p,"sha256":H(p)} for t,p in A+B},"note":"Far eyebrow and lashes removed from the side view and hair put over a skin patch in the front view by ffix.py. Right view is the left view mirrored; the left three-quarter view is the locked face mirrored."},open("sheets/foaly-debut-face-sheet-v1-final.json","w"),indent=2)
