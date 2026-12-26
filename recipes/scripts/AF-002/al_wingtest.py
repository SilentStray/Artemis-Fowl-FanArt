"""D-098 method test. turn5 failed: with the whole new picture as reference the model copied its angle. a: old view alone, changes in words. b: old view plus close-ups of the new parts only."""
from nk import *; from PIL import Image; K=Kit(work("AF-002"),"AF-002")
DF={"tx":"The dark frame arms holding the wings become sturdy olive green metal arms with cut-out slots and steel bolts. The wing rims become slim worn steel rims in one smooth unbroken oval curve, wings of aged cream cloth with fine stitched seams. The engine housing becomes a rugged dull olive green cast cover with cooling slots and small bolts, with dark steel pipes around it. The fuel tank becomes dark red-brown with two riveted steel bands. The straps stay brown leather with steel buckles.","ref":"trial/parts-df2.png"}
HB={"tx":"The body shell becomes cream with fine engraved panel lines, set in an angular matte black frame edged with thin bronze lines. The wing arms become matte black jointed arms with bronze edge lines and small bronze bolts. The leading edge of each wing is plain matte black and bronze all along. The clear wings keep their golden veins.","ref":"trial/parts-hb2.png"}
def view(nm,j,D,m,seed):
    p=f"jobs/{j}/01.png"; w,h=Image.open(K.W/p).size
    K.qwen(nm,"Edit the first picture. Keep the camera angle, the outline, size and position of every part, and the plain grey background exactly as they are. Only change materials and details: "+D["tx"]+(" The second picture shows close-ups of these new parts for their look only." if m=="b" else "")+" All surfaces unmarked. Realistic product photograph, soft even studio light, sharp fine detail.",seed,[p]+([D["ref"]] if m=="b" else []),w,h)
if __name__=="__main__":
    for i,(k,j,D) in enumerate((("df2-left","turn2-dragonfly-left",DF),("df2-front","turn1-dragonfly-front",DF),("hb2-left","turn1-hummingbird-left",HB),("hb2-tq-front","turn2-hummingbird-tq-front",HB))):
        for m in"ab": view(f"turn6-{k}-{m}",j,D,m,98700+i)
