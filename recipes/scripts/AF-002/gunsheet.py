"""D-092: turnaround sheet of the thicker Neutrino 2000 (2.4 cm). Side views unchanged from design 6d."""
s=open("trial/turnsheet.py",encoding="utf-8").read(); a=s.index('S={"neutrino"'); b=s.index('if "neutrino"')
t="turn4-neutrino-"
S={"neutrino2":("Neutrino 2000",dict(back="turn1-neutrino-back",front="turn1-neutrino-front",left=t+"left-1",right=t+"right-1",top=t+"top-1",bottom=t+"bottom-1"),{"iso-back":"tv-neutrino-iso-back","iso-front":t+"iso-front-2","tq-back":t+"tq-back-1","tq-front":t+"tq-front-1"})}
s=s[:a]+"S="+repr(S)+"\n"+s[b:]
def r(x,y):
    global s; assert s.count(x)==1,(s.count(x),x); s=s.replace(x,y)
r('N2={"neutrino":','N2={"neutrino2":'); r('u=10 if it!="neutrino" else 5','u=5')
r('f"{u} cm, for the straight-on views"','f"{u} cm / {u/2.54:.1f} inches, for the straight-on views.   Length 13 cm / 5.1 inches, thickness 2.4 cm / 0.9 inches"')
s=s.replace("turn/sheet-{it}","turn/sheet2-{it}")
exec(compile(s,"turnsheet","exec"))
