from common import multi,W
from PIL import Image
im=Image.open(W/"jobs/v1-front-2/01.png").convert("RGB"); k=.356; b=im.resize((round(1024*k),round(1312*k)),Image.LANCZOS)
c=Image.new("RGB",(1024,1792),im.getpixel((60,300))); c.paste(b.crop((0,0,b.width,288)),((1024-b.width)//2,42)); c.save(W/"trial/body-canvas.png")
P=("Complete the first picture into a full-length studio photograph of this man, standing straight and facing the camera, head to boots fully in the frame with a little space below the boots, arms hanging relaxed at his sides, empty hands. Keep his head at the same size and place as in the first picture. The second picture shows his face close up: exactly the same man of forty, same face, same smooth shaved head, same almost-black dark blue eyes, same thick neck. "
"He is a giant, almost seven feet tall, about seven and a half heads tall, immensely broad and powerful like a heavyweight strongman: very wide shoulders, barrel chest, thick arms, thick strong legs, solid waist, and huge broad hands with thick fingers, clearly bigger than normal. Natural real anatomy, not a cartoon, not a posing bodybuilder. "
"He wears a perfectly tailored plain black single-breasted two-button designer suit, jacket buttoned with one button, cut roomy enough to hide things under it, a plain white shirt, a plain black tie, straight black trousers and plain black leather ankle boots with rubber soles. A plain steel wristwatch with a black dial on his left wrist. No visible weapons, no badge, no pocket square, no earpiece, no sunglasses, no text, no logo. "
"Smooth plain mid-grey studio background, soft even light, realistic photograph, sharp focus, natural fabric texture.")
for t in(1,2,3): multi(f"b1-front-{t}",P,["trial/body-canvas.png","jobs/v1-front-2/01.png"],89100+t)
