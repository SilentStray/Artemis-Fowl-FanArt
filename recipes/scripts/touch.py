import cv2,numpy as np,os
src=cv2.imread("references/master-face-C/01.png"); h,w=src.shape[:2]; os.makedirs("touch",exist_ok=True)
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
def slim(im,px):
    g=lambda cx,cy,sx,sy:np.exp(-((xx-cx)**2/(2*sx**2)+(yy-cy)**2/(2*sy**2)))
    dx=-px*g(278,560,42,62)+px*g(556,560,42,62)   # sample from outside so each cheek edge moves inward
    return cv2.remap(im,xx+dx,yy,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE)
def pale(im,s):
    lab=cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB); L,a,b=cv2.split(lab)
    skin=((a>3)&(b>4)&(L>22)).astype(np.uint8); region=np.zeros((h,w),np.uint8); cv2.ellipse(region,(417,440),(240,260),0,0,360,1,-1); skin&=region
    n,lb,st,_=cv2.connectedComponentsWithStats(skin); skin=(lb==1+np.argmax(st[1:,4])).astype(np.uint8)
    m=cv2.GaussianBlur(cv2.morphologyEx(skin,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)).astype(np.float32),(0,0),5)
    lips=np.zeros((h,w),np.float32); cv2.ellipse(lips,(412,566),(66,26),0,0,360,1,-1); eyes=np.zeros((h,w),np.float32)
    for cx in(330,498): cv2.ellipse(eyes,(cx,402),(40,17),0,0,360,1,-1)
    m*=1-cv2.GaussianBlur(np.maximum(lips*.6,eyes),(0,0),5)
    L2=L+m*s*7*(1-L/100)*1.6; a2=a*(1-m*s*.30); b2=b*(1-m*s*.38)
    return np.clip(cv2.cvtColor(cv2.merge([L2,a2,b2]),cv2.COLOR_LAB2BGR)*255,0,255).astype(np.uint8)
for n,px,s in(("soft",7,.8),("medium",12,1.15)): cv2.imwrite(f"touch/C-{n}.png",pale(slim(src,px),s))
