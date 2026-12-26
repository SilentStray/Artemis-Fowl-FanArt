import os,cv2,numpy as np
from PIL import Image
S={"front":"references/locked-face-v4-X-age12.png","tq-l":"jobs/v5-tq-l/01.png","tq-r":"jobs/v4-tq-r/01.png","side-l":"references/x-side-l.png","brow":"jobs/v5-brow-0/01.png"}
S.update({k:f"jobs/v4-{k}/01.png" for k in("sly","annoyed","thinking","surprised","worried","cold")})
W=Image.new("RGB",(6*330,4*406))
for i,(k,p) in enumerate(S.items()):
    a=cv2.imread(p); b=cv2.imread(f"jobs/p1-{k}/01.png"); h=int(a.shape[0]*.5); ga,gb=[cv2.cvtColor(x,6).astype(np.float32)[:h] for x in(a,b)]
    (dx,dy),r=cv2.phaseCorrelate(ga,gb); print(k,a.shape,b.shape,"shift %.2f %.2f"%(dx,dy),"head diff %.2f"%np.abs(ga-gb).mean())
    c=i%6; y=(i//6)*812
    for j,x in enumerate((a,b)): W.paste(Image.fromarray(x[...,::-1]).resize((330,406),Image.LANCZOS),(c*330,y+j*406))
W.save("sheets/_suit.jpg",quality=92)
