from common import multi
F="references/locked-face-v1-C.png"
SAME=(" He is exactly the same man of forty: the same massive head and wide strong jaw, high cheekbones, the same narrow nose with a slim bridge, the same full lips, the same straight dark eyebrows, the same narrow almost-black dark blue eyes, the same ears, the same light tan skin, the same smooth cleanly shaved head with no hair, clean-shaven, the same thick neck and very broad shoulders, the same black suit, white shirt and plain black tie."
" Calm, watchful, stony expression, lips closed. Same head size and framing, same soft lighting, the same smooth plain mid-grey studio background. Clean sharp realistic photograph, natural skin texture, no grain.")
P=" A strict ninety-degree profile as in an identification photograph: only the near eye, the near eyebrow and the near ear can be seen, nothing of the far eye, far lashes or far eyebrow. Straight ahead gaze, level chin. In outline his nose is narrow, straight and of ordinary length."
V={"front":"Turn the man so that he faces the camera exactly straight on, his face symmetrical in the picture, both ears visible and lying close to his head, looking into the camera.",
"tq-r":"Turn the man so that his head and body point about 35 degrees to the right side of the picture, a mirror-direction three-quarter view, looking into the camera, one ear visible on the left side of the picture.",
"side-l":"Turn the man into an exact side profile, his face pointing to the left side of the picture."+P,
"side-r":"Turn the man into an exact side profile, his face pointing to the right side of the picture."+P,
"back":"Show the man from directly behind: only the back of his smooth shaved head, the backs of both ears, his thick neck, the white shirt collar and the back of the black suit jacket are visible, no face."}
X={"determined":"calm, steely determination, a steady direct gaze, eyebrows level and very slightly lowered, forehead smooth, jaw firmly set, lips closed",
"smile":"the faintest dry smile with closed lips, only one corner of the mouth lifted very slightly, eyes a little warmer; he is a man who seldom smiles",
"suspicious":"quiet suspicion, eyes narrowed a little, one eyebrow very slightly raised, lips closed",
"surprised":"restrained surprise, both eyebrows raised a little, eyes slightly wider, lips just parted",
"worried":"held-back worry, the inner ends of the eyebrows raised slightly, a faint crease between them, mouth tense and closed",
"angry":"cold controlled anger, eyebrows lowered hard, eyes hard and narrowed, jaw clenched, lips pressed together, mouth closed",
"alert":"alert and scanning, face calm, both eyes looking away to the left side of the picture, lips closed"}
KEEP=" The change is small and controlled. Change nothing else: the same head position, face shape, narrow nose, full lips, ear, skin colour, smooth shaved head, almost-black eyes, suit, framing, lighting and plain grey background. Clean sharp realistic photograph, natural skin texture, no grain."
for i,(k,v) in enumerate(V.items()):
    for t in(1,2): multi(f"v1-{k}-{t}",v+SAME,[F],88500+10*i+t)
for i,(k,v) in enumerate(X.items()): multi(f"x1-{k}","Change only the facial expression of the man in the picture: "+v+"."+KEEP,[F],88600+i)
