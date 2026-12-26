import cv2,numpy as np
from PIL import Image
S={"front":("references/locked-face-v4-X-age12.png",605),"tq-l":("jobs/v5-tq-l/01.png",570),"tq-r":("jobs/v4-tq-r/01.png",630),"side-l":("references/x-side-l.png",None),"brow":("jobs/v5-brow-0/01.png",607),"cold":("jobs/v4-cold/01.png",592)}
S.update({k:(f"jobs/v4-{k}/01.png",606) for k in("sly","annoyed","thinking","surprised","worried")})
W=Image.new("RGB",(6*340,2*300))
for i,(k,(p,y)) in enumerate(S.items()):
    a=np.asarray(Image.open(p).convert("RGB")).astype(np.float32); b=np.asarray(Image.open(f"jobs/p1-{k}/01.png").convert("RGB")).astype(np.float32); yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]
    line=y if y else 605+(327-xx)*.74
    m=np.clip((yy-line)/24+.5,0,1)[...,None]; o=(a*(1-m)+b*m+.5).astype(np.uint8); Image.fromarray(o).save(f"references/off-{k}.png")
    d=np.abs(o.astype(int)-a.astype(int)).max(2); top=d[:400].max() if y else d[:340].max(); print(k,"largest change in head area",top)
    W.paste(Image.fromarray(o).crop((130,440,810,1024)).resize((340,292),Image.LANCZOS),((i%6)*340,(i//6)*300))
W.save("sheets/_join.jpg",quality=93)
