from PIL import Image,ImageDraw,ImageFont
F=lambda s,b=1: ImageFont.truetype("C:/Windows/Fonts/"+("arialbd.ttf" if b else "arial.ttf"),s)
A=[("Front","references/locked-face-v4-X-age12.png"),("Three-quarter, left","jobs/v5-tq-l/01.png"),("Three-quarter, right","jobs/v4-tq-r/01.png"),("Left","references/x-side-l.png"),("Right","references/x-side-r.png"),("Back","jobs/s2-back/01.png")]
B=[("Sly smirk","sly"),("Raised eyebrow",None),("Annoyed","annoyed"),("Thinking","thinking"),("Surprised","surprised"),("Worried","worried"),("Cold stare","cold")]
W,H=3400,1650; S=Image.new("RGB",(W,H),(38,43,41)); d=ImageDraw.Draw(S); d.text((60,45),"Artemis Fowl II, age 12",fill=(240,240,236),font=F(72)); d.text((60,135),"Face and expressions  ·  deep blue eyes, black hair  ·  draft for approval",fill=(180,186,182),font=F(38,0))
def row(items,y,g=20):
    w=(W-120-g*(len(items)-1))//len(items); h=round(w*1.23)
    for i,(t,p) in enumerate(items):
        im=Image.open(p).convert("RGB"); x=60+i*(w+g); S.paste(im.resize((w,h),Image.LANCZOS),(x,y)); d.text((x+w/2,y+h+34),t,fill=(230,230,226),font=F(34),anchor="mm")
    return y+h
y=row(A,230); print("second row ends",row([(t,"jobs/v5-brow-0/01.png" if k is None else f"jobs/v4-{k}/01.png") for t,k in B],y+110)); S.save("sheets/artemis-12-face-sheet-v1.png"); S.resize((1700,825),Image.LANCZOS).save("sheets/_face2.jpg",quality=93)
