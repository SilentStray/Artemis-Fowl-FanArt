import sys; sys.path.insert(0,r"REPO")
import time
from studio import cli,config,core,graphs,jobs
S=config.load(); W=core.ASSETS/"_smoke"/("recovery-"+time.strftime("%H%M%S"))
try: jobs.run(graphs.krea2(cli.SMOKE_PROMPT,5,768,768,prefix="artemis_studio/smoke"),W,S,"recovery test",timeout=1)
except RuntimeError as e: print("run:",e)
r=core.read_json(W/"job.json"); print("saved:",r["status"],"provenance",r["provenance_complete"])
r=jobs.resume(W,S,timeout=120); print("resume:",r["status"],r["outputs"])
