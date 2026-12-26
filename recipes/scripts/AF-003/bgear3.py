from common import multi
from bgear import Z
D="Keep this small antique pocket pistol exactly as it is: the same two short barrels one above the other, the same hammer, trigger, worn steel and curved dark wooden grip, the same position and size. Remove the black elastic strap completely, and show clean plain steel and plain grey background where it was. Make the picture sharp and detailed. No revolving cylinder. Nothing else changes."
K="Fill this empty grey picture with one old-fashioned hand cosh, shown whole, lying flat: a short club made of two layers of smooth dark brown leather stitched together around the edge. The head is a smooth, plain, heavy rounded teardrop shape, filled out and weighty, with only a few very faint soft swellings under the smooth leather. It narrows to a slim flat grip with a thin leather wrist loop at the end. Smooth leather everywhere, no studs, no bumps, no metal, no holes."
for t in(1,2,3): multi(f"g3-derringer-{t}",D,["trial/derringer-crop.png"],89900+t)
for t in(1,2): multi(f"g3-cosh-{t}",K+Z,["trial/gear-canvas.png"],89910+t)
