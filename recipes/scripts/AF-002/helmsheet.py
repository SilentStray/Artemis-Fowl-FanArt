"""D-093 helmet: turnaround sheet at Holly's own size. Her head with hair is about 12 cm on the 91.44 cm body sheet, so the helmet is 15.5 cm tall (our choice). Front and side scaled by height, back/top/underneath by width."""
s=open("trial/turnsheet.py",encoding="utf-8").read(); a=s.index('S={"neutrino"'); b=s.index('if "neutrino"')
S={"helmet":("LEPrecon helmet",dict(front="tv-helmet-front",back="ht1-back-1",left="ht1-left-1",right="ht1-left-1|m",top="ht2-top-1",bottom="ht2-bottom-1"),{"iso-front":"ht2-iso-front-1","iso-back":"ht2-iso-back-1","tq-front":"ht2-tq-front-1","tq-back":"ht2-tq-back-2"})}
s=s[:a]+"import cv2 as _c\nHT=15.5; WD=13.0\nM['helmet']={'front':{'size_cm':[WD,HT]},'left':{'size_cm':[14.2,HT]},'right':{'size_cm':[14.2,HT]},**{k:{'size_cm':[WD,1]} for k in('back','top','bottom')}}\nS="+repr(S)+"\n"+s[b:]
def r(x,y):
    global s; assert s.count(x)==1,(s.count(x),x); s=s.replace(x,y)
r('T0=np.array([40.,-2.0,13.9])','T0=np.array([36.2,-2.8,13.0])')  # the approved front view's own green, so that view stays as it is
r('u=10 if it!="neutrino" else 5','u=5')
r('H=[]\n','H=[]; print({k:(round(c.shape[1]*cm,1),round(c.shape[0]*cm,1)) for k,(c,cm) in C.items()})\n')
r('f"{u} cm, for the straight-on views"','f"{u} cm / {u/2.54:.1f} inches, for the straight-on views.   Height {HT} cm / {HT/2.54:.1f} inches, width with ear pieces {WD:.0f} cm / {WD/2.54:.1f} inches"')
s=s.replace("turn/sheet-{it}","turn/sheet2-{it}")
exec(compile(s,"turnsheet","exec"))
