import sys
from PIL import Image,ImageDraw,ImageFont
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); items=[a.split("=",1) for a in sys.argv[4:]]
font=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",30); T=[]
for lab,p in items:
    im=Image.open(p).convert("RGB"); im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    t=Image.new("RGB",(w,im.height+42),"white"); t.paste(im,(0,42)); ImageDraw.Draw(t).text((10,4),lab,fill="black",font=font); T.append(t)
h=max(t.height for t in T); rows=-(-len(T)//cols); S=Image.new("RGB",(cols*w,rows*h),"white")
for i,t in enumerate(T): S.paste(t,(i%cols*w,i//cols*h))
S.save(out,quality=93)
