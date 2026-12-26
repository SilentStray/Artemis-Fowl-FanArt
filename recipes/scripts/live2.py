import sys,time; sys.path.insert(0,r"REPO")
from studio import config,core,graphs,jobs
S=config.load(); src=sorted((core.ASSETS/"_smoke").glob("recovery-*/01.png"))[-1]
r=jobs.run(graphs.cutout(jobs.stage_image(src,S["comfyui_root"]),512),core.ASSETS/"_smoke"/("inputs-"+time.strftime("%H%M%S")),S,"input provenance test",timeout=100)
print(r["status"],"inputs match source:",r["inputs"][0]["sha256"]==core.sha256(src),"complete:",r["provenance_complete"],"outputs:",len(r["outputs"]))
