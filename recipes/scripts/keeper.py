import sys
sys.path.insert(0, r"REPO")
from studio import config, core, graphs, jobs
S=config.load(); W=core.ASSETS/"_smoke/keeper3d"
D=("Full body from head to boots, invented adult lighthouse keeper, woman aged 45, short curly grey-brown hair, broad freckled face, slightly crooked nose, "
"hazel eyes, navy wool crew-neck jumper, mustard yellow waterproof trousers, brown leather boots, standing upright, arms held slightly out from the sides")
A={"front":graphs.VIEWS["front"],"left":graphs.VIEWS["side"],"back":graphs.VIEWS["back"],"right":"strict right profile view, facing the right edge of the frame"}
for n,v in A.items():
    p=f"{v}. {D}. {graphs.STYLE}. {graphs.NEUTRAL}."
    r=jobs.run(graphs.krea2(p,11,832,1216),W/("view-"+n),S,"keeper "+n); print(n,r["status"],r["seconds"],flush=True)
