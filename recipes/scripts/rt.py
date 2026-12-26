import sys
sys.path.insert(0, r"REPO")
from studio import config, core, graphs, jobs
S=config.load(); W=core.ASSETS/"_smoke"
ref=[jobs.stage_image(W/"roundtrip/views3/three-quarter-color.png",S["comfyui_root"])]
r=jobs.run(graphs.krea2("Turn this grey block model into a finished weathered bronze robot statue. Keep exactly the same camera angle, silhouette, proportions and position in the frame. Plain light grey background",5,640,960,references=ref,reference_strength=1.0),W/"roundtrip/generated",S,"blender round trip"); print(r["status"],r["seconds"])
