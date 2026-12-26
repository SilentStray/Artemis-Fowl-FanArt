"""Synthetic invented adult. Measures nothing automatically: outputs are for visual review."""
import json, sys, time
sys.path.insert(0, r"REPO")
from studio import config, core, graphs, jobs
S = config.load(); OUT = core.ASSETS / "_smoke"
D = ("Invented adult lighthouse keeper, woman aged 45, short curly grey-brown hair, broad freckled face, slightly crooked nose, "
     "hazel eyes, navy wool jumper, mustard yellow waterproof trousers, brown leather boots")
def go(name, graph):
    t = time.time(); r = jobs.run(graph, OUT / name, S, name); print(name, r["status"], r["seconds"], [bool(m["sha256"]) for m in r["models"]], flush=True)
    return OUT / name / "01.png"
kw = dict(width=640, height=960)
go("run-002", graphs.krea2("A plain glazed ceramic teapot on a light grey seamless background", 1, 768, 768))
front = go("id-front", graphs.krea2(graphs.view_prompt(D, "front"), 11, **kw))
ref = [jobs.stage_image(front, S["comfyui_root"])]
for v in ("side", "back"):
    go(f"id-{v}-text", graphs.krea2(graphs.view_prompt(D, v), 11, **kw))
    go(f"id-{v}-ref1", graphs.krea2(graphs.view_prompt(D, v), 11, references=ref, **kw))
    go(f"id-{v}-ref0", graphs.krea2(graphs.view_prompt(D, v), 11, references=ref, reference_strength=0, **kw))
