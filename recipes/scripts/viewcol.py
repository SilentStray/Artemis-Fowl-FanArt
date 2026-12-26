import numpy as np,hashlib
from PIL import Image
from skimage.color import rgb2lab,lab2rgb
E={"front":[(474,248,7.6,7.6,243),(537,246.5,7.4,7.4,242)],"three-quarter":[(429.5,246,5.5,6.5,241.5),(483.5,243,6.5,6.5,239.5)],"left":[(430.5,237.5,2.6,4,234.5)],"right":[(598,253,2.4,4.6,250)],"back":[]}
s=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); crops=[]
for n,L0 in E.items():
    im=Image.open(f"references/approved-{n}.png").convert("RGB"); o=np.asarray(im); L=rgb2lab(o/255.); k=L.copy(); h,w=L.shape[:2]; yy,xx=np.mgrid[:h,:w]; m=np.zeros((h,w))
    for cx,cy,rx,ry,lid in L0: m=np.maximum(m,(1-s(.88,1.1,np.hypot((xx-cx)/rx,(yy-cy)/ry)))*s(lid-1,lid+1,yy))
    m*=s(8,26,k[...,0])*(1-.85*s(66,80,k[...,0])); L[...,0]=k[...,0]*(1-.12*m); L[...,1]=k[...,1]*(1-m)+m*.5; L[...,2]=k[...,2]*(1-m)+m*(-16+.4*k[...,2])
    u=o.copy(); q=m>.01; u[q]=(np.clip(lab2rgb(L),0,1)*255+.5).astype(np.uint8)[q]; p=f"references/candidate-{n}-book-colours.png"; Image.fromarray(u).save(p); print(n,"pixels changed",int((u!=o).any(2).sum()),hashlib.sha256(open(p,"rb").read()).hexdigest()[:16])
    crops.append(Image.fromarray(u).crop((330,70,700,390)))
S=Image.new("RGB",(1850,960),"white")
for i,c in enumerate(crops[:4]): S.paste(c.resize((920,796),Image.LANCZOS).crop((0,300,920,776)),((i%2)*925,(i//2)*480))
S.save("sheets/_viewcheck.jpg",quality=94)
