"""LEP badge A (approved for Holly) on Root's right upper arm."""
import os,sys,cv2,numpy as np
R=os.getcwd(); os.chdir("local-assets/AF-002/debut/concepts-1"); sys.path.insert(0,"trial"); import hbadge as h; im,A=h.badge(*h.D["A"]); os.chdir(R); W="local-assets/AF-006/debut/concepts-1/"
def go(k,q):
    p=W+f"sheet/{k}.png"; I=cv2.imread(p); q=np.float32(q)*2; h.put(I,im,A,q,k=4,gain=.8); cv2.imwrite(p,I); c=q.mean(0).astype(int); return cv2.resize(I[c[1]-220:c[1]+220,max(0,c[0]-220):c[0]+220],(600,600))
a=go("rs-body-right-4",[(311,284),(369,284),(369,354),(311,354)]); b=go("rs-body-front-4",[(281,307),(299,303),(284,356),(268,358)])
cv2.imwrite(W+"rsa.jpg",np.hstack([a,b]))
