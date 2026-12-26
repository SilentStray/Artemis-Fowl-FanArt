import os,sys
sys.path.insert(0,os.path.join(os.environ["TEMP"],"af")); from importlib import import_module
T=import_module("try"); F="references/candidate-face-book-colours.png"
E="Change only the facial expression of the boy in the picture: {}. He is the same twelve-year-old boy with exactly the same face shape, full natural cheeks, pale skin, deep blue eyes, black hair, white shirt, dark tie and charcoal suit. Keep the same framing, the same soft lighting and the same plain grey background. Photograph, natural skin texture."
X={"sly":"a small, sly, knowing smile with closed lips, eyes calm and amused","brow":"one eyebrow raised in doubt, the other level, mouth neutral and closed, not smiling","annoyed":"annoyed, brows drawn together in a slight frown, lips pressed","thinking":"lost in thought, brow smooth and relaxed, eyes looking away to one side and slightly down, lips closed","surprised":"surprised, both eyebrows raised, eyes wide, lips slightly parted","worried":"worried, inner ends of the eyebrows raised, mouth tense","cold":"a cold, confident stare straight at the camera, brow completely smooth, eyelids slightly lowered, mouth level and closed"}
V={"tq-l":("three-quarter","turned about 45 degrees so his face points to the left side of the picture"),"tq-r":(None,"turned about 45 degrees so his face points to the right side of the picture"),"side-l":("left","in full side profile, his face pointing to the left side of the picture"),"side-r":("right","in full side profile, his face pointing to the right side of the picture"),"back":("back","seen from directly behind, only the back of his head visible")}
H="Make a head and shoulders photograph of the boy in the first picture, {}, with a calm neutral expression.{} He is the same twelve-year-old boy with exactly the same face, full natural cheeks, pale skin, deep blue eyes, short black hair, white shirt, dark tie and charcoal suit. Same size and framing as the first picture, same soft lighting, plain grey background. Natural skin texture."
from PIL import Image
for i,(k,e) in enumerate(X.items()): T.q21("s1-"+k,E.format(e),[F],20261201+i)
for i,(k,(r,d)) in enumerate(V.items()):
    src=[F]
    if r:
        im=Image.open(T.W/f"references/approved-{r}.png").convert("RGB"); c=im.crop((250,60,770,700)).resize((832,1024),Image.LANCZOS); c.save(T.T/f"head-{r}.png"); src.append(f"trial/head-{r}.png")
    T.q21("s1-"+k,H.format(d," The second picture shows his hair and head from this direction." if r else ""),src,20261221+i)
