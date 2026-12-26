from PIL import Image
import numpy as np,os
os.makedirs("jobs/m2-heads",exist_ok=True)
for v in("front","left","back","right"):
    im=Image.open(f"jobs/m2-cut-{v}/01.png").convert("RGB"); a=np.asarray(im).max(1+1)>14; r=np.where(a.sum(1)>6)[0]; t,b=r[0],r[-1]; H=b-t
    chin=t+round(H*.152); cut=t+round(H*.176); c=np.where(a[t:chin].sum(0)>3)[0]; cx=(c[0]+c[-1])//2; side=round((cut-t)*1.1); y0=t-(side-(cut-t))//2
    A=np.asarray(im).copy(); A[cut:]=0; Image.fromarray(A).crop((cx-side//2,y0,cx-side//2+side,y0+side)).resize((1024,1024),Image.LANCZOS).save(f"jobs/m2-heads/{v}.png"); print(v,"height",H,"head px",cut-t)
