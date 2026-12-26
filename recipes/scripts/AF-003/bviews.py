from common import multi
P=("Turn the man in the first picture so that he is {} The second picture shows exactly how his head and face look from this direction. He stands straight and relaxed, feet a little apart, arms hanging loosely at his sides, empty hands, head to boots fully in the frame, at the same size as in the first picture. "
"The same giant man with the same proportions: massive smooth shaved head, thick neck, very broad shoulders, deep barrel chest, solid waist, thick natural arms, huge broad hands. The same clothes: plain black two-button designer suit that drapes smoothly, white shirt with a little cuff showing, plain black tie, straight full-length black trousers, plain black leather boots. {} "
"No visible weapons, no logo, no text. The same smooth plain mid-grey studio background and soft light. Realistic sharp photograph, no grain.")
V={"tq":("turned about 35 degrees toward the left side of the picture, a three-quarter view, looking into the camera.","The steel wristwatch with a black dial is on his left wrist, at the right side of the picture; his other wrist has no watch.","references/locked-face-v1-C.png"),
"left":("in full side profile, his face and body pointing to the left side of the picture, so that his left side is seen.","The steel wristwatch with a black dial is on this near wrist.","references/side-left-v1.png"),
"right":("in full side profile, his face and body pointing to the right side of the picture, so that his right side is seen.","This near wrist has no watch, only the white shirt cuff.","references/side-right-v1.png"),
"back":("seen from directly behind, no face visible.","The jacket back is plain and smooth with a centre seam and two side vents. The steel wristwatch is on his left wrist at the left side of the picture.","jobs/v1-back-2/01.png")}
for i,(k,(a,b,h)) in enumerate(V.items()):
    for t in(1,2): multi(f"b3-{k}-{t}",P.format(a,b),["jobs/b2-front-1/01.png",h],89300+i*10+t)
