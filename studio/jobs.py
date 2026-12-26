"""Run a reviewed ComfyUI graph to completion and record what produced each output."""
import hashlib
import importlib.util
import json
import os
import re
import shutil
import time
import uuid
from pathlib import Path
from urllib.error import HTTPError
from . import core, gpu

_spec = importlib.util.spec_from_file_location("comfy_client", core.ROOT / "production/comfyui/run.py")
comfy = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(comfy)
WEIGHTS = (".safetensors", ".ckpt", ".pt", ".pth", ".gguf", ".bin")
TESTED_COMFYUI = (0, 43)  # accepts our job ID; an older server might choose its own, and a lost reply would orphan the job


class JobFailed(RuntimeError):
    """ComfyUI itself reported that this job cannot produce its outputs."""


def model_hash(path, cache_path):
    """SHA-256, cached because weights are many GB. The key also changes when a file is swapped."""
    stat = path.stat()
    key = f"{path}|{stat.st_size}|{stat.st_mtime_ns}|{stat.st_ctime_ns}|{stat.st_ino}"
    cache = core.read_json(cache_path) if cache_path.is_file() else {}
    if key not in cache:
        cache[key] = core.sha256(path)
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(json.dumps(cache, indent=1), encoding="utf-8")
    return cache[key]


def find_models(name, settings):
    """Every file ComfyUI could mean by this name, in its own models folder and any extra ones."""
    parts = Path(name.replace("\\", "/")).parts
    bases = [Path(settings["comfyui_root"]) / "models"] if settings["comfyui_root"] else []
    bases += map(Path, settings.get("extra_model_dirs") or [])
    return [p for base in bases for p in base.glob("*/" + "/".join(parts)) if p.is_file()]


def models_used(graph, settings, cache_path):
    names = sorted({v for n in graph.values() for v in n["inputs"].values()
                    if isinstance(v, str) and v.lower().endswith(WEIGHTS)})
    result = []
    for name in names:
        matches = find_models(name, settings)
        result.append({"name": name, "sha256": model_hash(matches[0], cache_path) if len(matches) == 1 else None,
                       "note": None if len(matches) == 1 else f"{len(matches)} matching files; not hashed"})
    return result


def inputs_used(graph, settings):
    """Hash the images this graph loads. A staged image must still be the one its name promises."""
    result = []
    for name in sorted({str(n["inputs"].get("image")) for n in graph.values() if n["class_type"].startswith("LoadImage")}):
        path = Path(settings["comfyui_root"], "input", name) if settings["comfyui_root"] else None
        digest = core.sha256(path) if path and path.is_file() else None
        if digest and name.startswith("artemis_studio/") and not digest.startswith(Path(name).stem):
            raise ValueError(f"Reference {name} changed after it was approved; stage it again")
        result.append({"name": name, "sha256": digest})
    return result


def stage_image(path, comfy_root):
    """Copy a reference into ComfyUI's input folder under its hash, so nothing is overwritten."""
    if not comfy_root:
        raise ValueError("Set comfyui_root in studio.local.json to use reference images")
    path = Path(path)
    digest = core.sha256(path)
    name = "artemis_studio/" + digest[:24] + path.suffix.lower()
    target = Path(comfy_root) / "input" / name
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        partial = target.with_name(f"{target.name}.{uuid.uuid4().hex}.part")
        shutil.copyfile(path, partial)
        os.replace(partial, target)
    if core.sha256(target) != digest:
        raise ValueError(f"Staged reference {name} does not match its name; move it away and retry")
    return name


def save_record(path, record):
    """Replace job.json atomically, so an interruption cannot leave half a record."""
    partial = path.with_suffix(".part")
    partial.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(partial, path)


def collect(entry, output_dir):
    """Fetch this job's files. Safe to repeat: a file already collected must be identical."""
    if entry["status"].get("status_str") != "success":
        errors = [m[1].get("exception_message") for m in entry["status"].get("messages", [])
                  if m[0] == "execution_error"]
        raise JobFailed("ComfyUI job failed: " + "; ".join(map(str, errors)))
    files = [(node, i) for node, o in entry["outputs"].items() for kind in ("images", "3d")
             for i in o.get(kind, []) if i.get("type") == "output"]
    if not files:
        raise JobFailed("ComfyUI finished without saved files")
    outputs = []
    for number, (node, image) in enumerate(files, 1):
        target = output_dir / f"{number:02d}{Path(image['filename']).suffix.lower()}"
        data = comfy.view(image)
        if not target.exists():
            partial = target.with_name(target.name + ".part")
            partial.write_bytes(data)
            os.replace(partial, target)
        elif target.read_bytes() != data:
            raise ValueError(f"{target.name} already exists with different content; it was left alone")
        outputs.append({"path": target.name, "node": node, "sha256": core.sha256(target)})
    return outputs


def finish(record, output_dir, settings, graph, action):
    """Run action, which returns the outputs, and record truthfully how it ended.

    "failed" means ComfyUI said so. Anything else, such as a timeout, a lost connection or Ctrl+C,
    is "unknown": the job may still finish, and resume() can collect it.
    """
    try:
        record["outputs"] = action()
        try:
            unchanged = inputs_used(graph, settings) == record.get("inputs")
        except ValueError:
            unchanged = False
        if not unchanged:  # an image was replaced while the job ran, so its hash proves nothing
            record["provenance_complete"] = False
        record.update(status="completed", error=None)
    except JobFailed as e:
        record.update(status="failed", error=str(e))
        raise
    except BaseException as e:
        record.update(status="unknown", error=str(e) or type(e).__name__)
        raise
    finally:
        record["seconds"] = round(time.time() - record["submitted_at"], 1)
        save_record(output_dir / "job.json", record)
    return record


def run(graph, output_dir, settings, label, timeout=1800, poll=2.0, lock=gpu.LOCK, cache_path=None):
    """Submit once, wait, copy outputs and write job.json. Raises if ComfyUI is busy or the job fails."""
    classes = comfy.validate(graph)
    output_dir = Path(output_dir)
    if (output_dir / "job.json").exists() or (output_dir / "workflow.json").exists():
        raise ValueError("Job folder already used; choose a new one")
    raw = json.dumps(graph, sort_keys=True).encode("utf-8")
    with gpu.exclusive(label, lock):
        comfy.set_base(settings["comfyui_url"])  # only once the lock is ours; a running job uses it too
        known = comfy.request("/object_info")
        missing = sorted(set(classes) - set(known))
        if missing:
            raise ValueError("Missing node classes: " + ", ".join(missing))
        system = comfy.request("/system_stats")["system"]
        version = re.match(r"(\d+)\.(\d+)", str(system.get("comfyui_version")))
        if not version or tuple(map(int, version.groups())) < TESTED_COMFYUI:
            raise ValueError("ComfyUI %d.%d or newer is required" % TESTED_COMFYUI)
        models = models_used(graph, settings, cache_path or core.ASSETS / ".hash-cache.json")
        comfy.require_idle()
        inputs = inputs_used(graph, settings)
        record = {"status": "submitting", "label": label, "prompt_id": str(uuid.uuid4()),
                  "server": settings["comfyui_url"],
                  "submitted_at": round(time.time(), 1), "workflow_sha256": hashlib.sha256(raw).hexdigest(),
                  "seeds": sorted({v for n in graph.values() for k, v in n["inputs"].items()
                                   if k in ("seed", "noise_seed") and type(v) is int}),
                  "models": models, "inputs": inputs,
                  "provenance_complete": all(x["sha256"] for x in models + inputs),
                  "node_modules": sorted({known[c].get("python_module", "unknown") for c in classes}),
                  "comfyui_version": system.get("comfyui_version"), "pytorch_version": system.get("pytorch_version"),
                  "outputs": [], "review": "unreviewed_candidate"}
        # The ID is ours and is on disk before ComfyUI sees the job, so no crash or lost reply can orphan it.
        core.write_new(output_dir / "workflow.json", graph)
        save_record(output_dir / "job.json", record)

        def action():
            try:
                answer = comfy.request("/prompt", {"prompt": graph, "prompt_id": record["prompt_id"]})
            except HTTPError as e:
                if 400 <= e.code < 500:
                    raise JobFailed(f"ComfyUI refused the workflow (HTTP {e.code})") from None
                raise
            if not answer.get("prompt_id"):
                raise ValueError("Server did not return a prompt ID")
            record.update(status="queued", prompt_id=answer["prompt_id"])
            save_record(output_dir / "job.json", record)
            return collect(comfy.wait(record["prompt_id"], timeout, poll), output_dir)
        return finish(record, output_dir, settings, graph, action)


def resume(output_dir, settings, timeout=1800, poll=2.0, lock=gpu.LOCK):
    """Collect a job whose outcome was never recorded. Never resubmits anything."""
    output_dir = Path(output_dir)

    def settled():
        record = core.read_json(output_dir / "job.json")
        if record["status"] == "failed":
            raise ValueError("ComfyUI reported this job as failed: " + str(record.get("error")))
        return record, record["status"] == "completed"
    record, done = settled()
    if done:
        return record
    with gpu.exclusive("resume " + record["label"], lock):  # refuses while the original run is still alive
        record, done = settled()  # another resume may have finished while we waited
        if done:
            return record
        comfy.set_base(record.get("server") or settings["comfyui_url"])  # ask the server that took the job
        graph = core.read_json(output_dir / "workflow.json")
        record.setdefault("submitted_at", time.time())
        prompt_id = record["prompt_id"]

        def action():
            queue = comfy.request("/queue")
            waiting = any(prompt_id in item for item in queue["queue_running"] + queue["queue_pending"])
            if not waiting and prompt_id not in comfy.request("/history/" + prompt_id):
                raise RuntimeError("ComfyUI has no record of this job: it was never accepted, or ComfyUI restarted")
            return collect(comfy.wait(prompt_id, timeout, poll), output_dir)
        return finish(record, output_dir, settings, graph, action)
