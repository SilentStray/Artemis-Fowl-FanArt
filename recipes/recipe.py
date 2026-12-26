"""Remake our pictures from their saved recipes and check them against the originals.

  py -3 recipes/recipe.py list [text]       recipes, optionally only names containing text
  py -3 recipes/recipe.py check             are the model files here, and are they the same files?
  py -3 recipes/recipe.py show AF-002/s3-wry prompt, seed, models and every step it depends on
  py -3 recipes/recipe.py make AF-002/s3-wry make it, with any earlier steps, and compare
  py -3 recipes/recipe.py make AF-002       make every recipe of one character
  py -3 recipes/recipe.py assemble AF-002   then cut, paste and lay out the approved pictures
"""
import argparse
import hashlib
import json
import shutil
import struct
import subprocess
import sys
import zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
HERE = Path(__file__).resolve().parent
KIT = HERE / "kit"
OUT = ROOT / "local-assets/recipe-kit/remade"
WORK = ROOT / "local-assets/recipe-kit/work"


def load():
    """Recipes keyed like "AF-002/x2-P1"."""
    return {f"{p.stem}/{name}": r for p in sorted(HERE.glob("AF-*.json"))
            for name, r in json.loads(p.read_text(encoding="utf-8")).items()}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(1 << 22):
            h.update(block)
    return h.hexdigest()


def pixels(path):
    """Hash of the picture itself. The file hash also covers text that ComfyUI stores in the PNG."""
    data = Path(path).read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"{path} is not a PNG")
    h, packed, at = hashlib.sha256(), b"", 8
    while at < len(data):
        size, kind = struct.unpack(">I4s", data[at:at + 8])
        body = data[at + 8:at + 8 + size]
        if kind == b"IHDR":
            h.update(body)
        elif kind == b"IDAT":
            packed += body
        at += size + 12
    h.update(zlib.decompress(packed))
    return h.hexdigest()


def makers(recipes):
    return {o["sha256"]: (name, n) for name, r in recipes.items() for n, o in enumerate(r["outputs"])}


def steps(name, recipes, made_by, done=None):
    """Earlier recipes first, then this one."""
    done = [] if done is None else done
    for i in recipes[name]["inputs"]:
        if i in made_by and made_by[i][0] not in done:
            steps(made_by[i][0], recipes, made_by, done)
    if name not in done:
        done.append(name)
    return done


def kit_file(digest):
    path = next((p for p in (KIT / (digest[:24] + end) for end in (".png", ".jpg")) if p.is_file()), None)
    if path is None:
        raise SystemExit(f"Missing starting picture {digest[:24]}. It should be in {KIT}")
    if sha256(path) != digest:
        raise SystemExit(f"{path.name} in the recipe kit is not the picture we used")
    return path


def check(settings, jobs):
    def look(m):
        found = jobs.find_models(m["file"], settings)
        return m, found, any(sha256(p) == m["sha256"] for p in found)

    ok = True
    models = json.loads((HERE / "models.json").read_text(encoding="utf-8"))
    with ThreadPoolExecutor(3) as pool:  # reading many GB; three at a time keeps the computer usable
        results = list(pool.map(look, models))
    for m, found, good in results:
        ok &= good
        print("OK      " if good else "DIFFERS " if found else "MISSING ", m["file"], "" if good else m["source"])
    return ok


def make(name, recipes, settings, jobs):
    made_by, results, same = makers(recipes), {}, True
    for step in steps(name, recipes, made_by):
        r = recipes[step]
        graph = json.loads(json.dumps(r["workflow"]))
        staged = {}
        for digest in r["inputs"]:
            source = results[made_by[digest][0]][made_by[digest][1]] if digest in made_by else kit_file(digest)
            staged[digest[:24]] = jobs.stage_image(source, settings["comfyui_root"])
        for node in graph.values():
            if node["class_type"].startswith("LoadImage"):
                node["inputs"]["image"] = staged[Path(node["inputs"]["image"]).stem]
        folder = OUT / step
        if not (folder / "job.json").is_file():
            jobs.run(graph, folder, settings, "remake " + step)
        record = json.loads((folder / "job.json").read_text(encoding="utf-8"))
        if record["status"] != "completed":
            raise SystemExit(f"{step} did not finish; see {folder}")
        results[step] = [folder / o["path"] for o in record["outputs"]]
        match = [pixels(p) for p in results[step]] == [o["pixels"] for o in r["outputs"]]
        same &= match
        print("IDENTICAL" if match else "DIFFERENT", step, folder, flush=True)
    return same


def assemble(character, made=OUT, work=WORK):
    """Run a character's cut-and-paste scripts in order, in a new folder, and look for the approved pictures."""
    plan = json.loads((HERE / "layout.json").read_text(encoding="utf-8")).get(character)
    if not plan:
        raise SystemExit(f"No assembly plan for {character}; see recipes/README.md")
    folder = Path(work) / character
    if folder.exists():
        raise SystemExit(f"{folder} already exists. Move it away first; nothing is overwritten.")
    for name in [n.split("/")[1] for n in load() if n.startswith(character + "/")]:
        if not (Path(made) / character / name).is_dir():
            raise SystemExit(f"{name} has not been made yet: recipe.py make {character}")
        shutil.copytree(Path(made) / character / name, folder / "jobs" / name)
    for target, source in plan["files"].items():
        (folder / target).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / source, folder / target)
    for extra in ("trial", "sheets", "concepts", "references/freckled"):
        (folder / extra).mkdir(parents=True, exist_ok=True)
    for script in (HERE / "scripts" / character).glob("*.py"):
        shutil.copyfile(script, folder / "trial" / script.name)
    ok = True
    for step in plan["scripts"]:
        name, *options = step
        done = subprocess.run([sys.executable, "-X", "utf8", f"trial/{name}", *options], cwd=folder, capture_output=True, text=True)
        ok &= done.returncode == 0
        print("ran   " if done.returncode == 0 else "FAILED", name, *options, *done.stderr.strip().splitlines()[-1:] if done.returncode else "", flush=True)
    ours = {pixels(p): p for d in ("trial", "references", "sheets", "jobs") for p in sorted((folder / d).rglob("*.png"))
            if p.relative_to(folder).as_posix() not in plan["files"]}
    for approved in plan["approved"]:
        same = ours.get(pixels(ROOT / approved))
        supplied = approved in plan["files"].values()  # finished by hand; scripts start from the picture itself
        ok &= bool(same) or supplied
        print("IDENTICAL" if same else "SUPPLIED " if supplied else "DIFFERENT", approved, same.relative_to(folder).as_posix() if same else "")
    return ok


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=("list", "check", "show", "make", "assemble"))
    p.add_argument("name", nargs="?", default="")
    a = p.parse_args(argv)
    recipes = load()
    if a.command == "list":
        print(*(n for n in recipes if a.name in n), sep="\n")
        return 0
    if a.command == "assemble":
        return 0 if assemble(a.name) else 1
    chosen = [a.name] if a.name in recipes else [n for n in recipes if n.startswith(a.name + "/")]
    if a.command != "check" and (not chosen or a.command == "show" and a.name not in recipes):
        p.error("unknown recipe; use list")
    if a.command == "show":
        made_by = makers(recipes)
        print("Steps:", " -> ".join(steps(a.name, recipes, made_by)))
        print("Starting pictures from the kit:", [i[:24] for s in steps(a.name, recipes, made_by)
                                                 for i in recipes[s]["inputs"] if i not in made_by] or "none")
        print(json.dumps(recipes[a.name], indent=2, ensure_ascii=False))
        return 0
    from studio import config, jobs
    settings = config.load()
    if not settings["comfyui_root"]:
        raise SystemExit("Set comfyui_root in studio.local.json first (see recipes/README.md)")
    if a.command == "check":
        return 0 if check(settings, jobs) else 1
    return 0 if all([make(n, recipes, settings, jobs) for n in chosen]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
