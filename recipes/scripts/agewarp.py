import cv2,numpy as np
A=cv2.imread("references/candidate-face-book-colours.png"); h,w=A.shape[:2]; yy,xx=np.mgrid[:h,:w].astype(np.float32); s=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
for n,ln,nr,ey in(("w1",15,.03,.05),("w2",25,.05,.085)):
    Y=yy-ln*s(400,690,yy)*(1-s(700,850,yy)); r=np.abs(xx-412); g=np.exp(-((yy-560)/95)**2)*(1-s(165,260,r)); X=412+(xx-412)*(1+nr*g)
    for cx,cy in((331,397),(492,396)):
        q=np.hypot(xx-cx,(yy-cy)*1.25); k=ey*(1-s(30,62,q)); X+=(xx-cx)*k; Y+=(yy-cy)*k
    cv2.imwrite(f"trial/age-{n}.png",cv2.remap(A,X,Y,cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT))
