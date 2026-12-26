"""Root D-097: r10-b-2 (command) and r10-c-1 (field), one edit each: belly a touch rounder, trousers a looser cut. Acorns, badge and exact face follow in code."""
from nk import *; K=Kit(work("AF-006"),"AF-006")
C=" His middle curves out a little more, a small round belly above the belt, as on a strong, solid older officer who has put on a little weight; the suit follows it smoothly. The trouser legs of the suit are cut a little looser and straighter, thicker cloth with a few natural folds at the hips, knees and above the ankle straps, keeping the same net pattern, black side panels, copper coil lines and knee pads."
E=" Everything else stays exactly the same: face, ears, short grey hair, cigar with thin green smoke, collar, shoulders, arms, hands, wristwatch, belt, boots, pose, light, colours and background. Realistic photograph, sharp fine detail, no lettering."
for t in(1,2):
    K.qwen(f"r11-b-{t}","Edit this photograph."+C+" The open officer's coat stays as it is, with a clean dull gold edge all along both lapels and three gold stripes on each sleeve."+E,97800+t,["jobs/r10-b-2/01.png"],896,1536)
    K.qwen(f"r11-c-{t}","Edit this photograph."+C+" He keeps holding the olive green helmet under his arm."+E,97810+t,["jobs/r10-c-1/01.png"],896,1536)
