"""Machine-specific paths. Stored in studio.local.json, which Git ignores."""
import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from urllib.parse import urlsplit
from . import core

PATH = core.ROOT / "studio.local.json"
DEFAULTS = {"comfyui_url": "http://127.0.0.1:8188", "comfyui_root": None, "blender": None, "books_dir": None,
            "extra_model_dirs": []}  # base folders from ComfyUI's extra_model_paths.yaml


def loopback(url):
    parts = urlsplit(url)
    if (parts.scheme != "http" or parts.hostname not in ("127.0.0.1", "localhost", "::1")
            or parts.username or parts.path not in ("", "/") or parts.query):
        raise ValueError("ComfyUI must be a local http://127.0.0.1:<port> address")
    return url.rstrip("/")


def load(path=PATH):
    path = Path(path)
    values = json.loads(path.read_text(encoding="utf-8-sig")) if path.is_file() else {}
    unknown = set(values) - set(DEFAULTS)
    if unknown:
        raise ValueError("Unknown setting: " + ", ".join(sorted(unknown)))
    result = {**DEFAULTS, **values}
    result["comfyui_url"] = loopback(result["comfyui_url"])
    return result


def find_blender(settings):
    """Configured path, then PATH, then the newest installed version."""
    if settings["blender"]:
        if not Path(settings["blender"]).is_file():
            raise ValueError("Configured Blender not found: " + settings["blender"])
        return settings["blender"]
    found = shutil.which("blender")
    if found:
        return found
    base = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Blender Foundation"
    installed = [(tuple(map(int, m.group(1).split("."))), p) for p in base.glob("Blender */blender.exe")
                 if (m := re.search(r"(\d+(?:\.\d+)+)", p.parent.name))]
    return str(max(installed)[1]) if installed else None


def gpu():
    exe = shutil.which("nvidia-smi")
    if not exe:
        return None
    out = subprocess.run([exe, "--query-gpu=name,memory.total,memory.used,driver_version",
                          "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=20)
    if out.returncode:
        return None
    name, total, used, driver = [v.strip() for v in out.stdout.splitlines()[0].split(",")]
    return {"name": name, "vram_mb": int(total), "vram_used_mb": int(used), "driver": driver}
