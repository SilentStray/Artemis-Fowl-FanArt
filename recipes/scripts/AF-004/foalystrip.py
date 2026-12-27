"""Foaly's five body views (new face, D-132) on one backdrop at one scale: 130 cm from the front hooves to the top of his head, under the horns."""
import sys; sys.path.insert(0,".")
import cv2,strip
W="../AF-004/debut/concepts-1/jobs/up2-body-"; V={"front":(609,1347,145,1896),"tq":(562,1644,148,1939),"side":(345,1760,136,1942),"tqb":(494,1606,152,1890),"back":(740,1297,158,1912)}
Q=iter(V.values())
def fig(i): a,b,t,z=next(Q); return [a,t,b-a,z-t]
strip.fig=fig; S=strip.strip([cv2.imread(W+v+"/01.png") for v in V],130,"foaly-strip.png",gap=110); S=cv2.copyMakeBorder(S,0,0,130,420,cv2.BORDER_REPLICATE); cv2.imwrite("build/foaly-strip.png",S); cv2.imwrite("build/foaly-chk.jpg",cv2.resize(S,None,fx=.28,fy=.28,interpolation=cv2.INTER_AREA))
