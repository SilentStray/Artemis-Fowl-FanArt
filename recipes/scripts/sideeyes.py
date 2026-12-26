import numpy as np
from PIL import Image
from skimage.color import rgb2lab,lab2rgb
s=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); out=[]
for n,p,cx,cy,rx,ry,box in(("body-left","jobs/v5-body-left/01.png",442.8,274,3.2,3.6,(380,170,560,350)),("body-right","jobs/v4-body-right/01.png",581,273,1.9,3.8,(460,170,640,350)),("side-l","jobs/v5-side-l/01.png",257.5,328,8,7.5,(150,200,450,500)),("side-r","jobs/v5-side-r/01.png",543.8,355.5,3.6,7.5,(350,220,650,520))):
    im=Image.open(p).convert("RGB"); o=np.asarray(im); k=rgb2lab(o/255.); L=k.copy(); yy,xx=np.mgrid[:o.shape[0],:o.shape[1]]
    m=(1-s(.85,1.12,np.hypot((xx-cx)/rx,(yy-cy)/ry)))*s(7,20,k[...,0])*(1-.8*s(64,80,k[...,0])); L[...,0]+=m*np.clip(38-k[...,0],0,9); L[...,1]=k[...,1]*(1-m)+m*.5; L[...,2]=k[...,2]*(1-m)-m*22
    u=o.copy(); q=m>.01; u[q]=(np.clip(lab2rgb(L),0,1)*255+.5).astype(np.uint8)[q]; Image.fromarray(u).save(f"references/x-{n}.png"); print(n,"pixels changed",int((u!=o).any(2).sum())); out.append(Image.fromarray(u).crop(box).resize((540,540),Image.LANCZOS))
S=Image.new("RGB",(2160,540))
for i,c in enumerate(out): S.paste(c,(i*540,0))
S.save("sheets/_eyes6.jpg",quality=94)
