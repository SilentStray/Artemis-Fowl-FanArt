"""Local-only ComfyUI API-format validation and explicit queue submission."""
import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, build_opener, ProxyHandler, HTTPRedirectHandler
from urllib.error import URLError

BASE = "http://127.0.0.1:8188"
MAX = 16 * 1024 * 1024
MAX_OUTPUT = 512 * 1024 * 1024
ROUTES = {"/object_info", "/prompt", "/queue", "/system_stats"}

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

OPENER = build_opener(ProxyHandler({}), NoRedirect())

def set_base(url):
    global BASE
    if urlsplit(url).scheme != "http" or urlsplit(url).hostname not in ("127.0.0.1", "localhost", "::1"):
        raise ValueError("ComfyUI must be local")
    BASE = url.rstrip("/")

def request(route, payload=None):
    if not (route in ROUTES or re.fullmatch(r"/history/[A-Za-z0-9_-]{1,128}", route)):
        raise ValueError("Unsupported route")
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = Request(BASE + route, data=data, headers={"Content-Type": "application/json"})
    with OPENER.open(req, timeout=30) as resp:
        raw = resp.read(MAX + 1)
    if len(raw) > MAX:
        raise ValueError("Response too large")
    return json.loads(raw)

def require_idle():
    queue = request("/queue")
    running, pending = len(queue["queue_running"]), len(queue["queue_pending"])
    if running or pending:
        raise RuntimeError(f"ComfyUI is busy ({running} running, {pending} pending); not queuing")

def wait(prompt_id, timeout, poll=2.0):
    """Wait for this job only. On timeout it is left alone, never interrupted or resubmitted."""
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        entry = request("/history/" + prompt_id).get(prompt_id)
        if entry:
            return entry
        time.sleep(poll)
    raise RuntimeError(f"Timed out waiting for {prompt_id}; it may still be running in ComfyUI")

def view(image):
    query = urlencode({k: image.get(k, "") for k in ("filename", "subfolder", "type")})
    with OPENER.open(Request(BASE + "/view?" + query), timeout=60) as resp:
        raw = resp.read(MAX_OUTPUT + 1)
    if len(raw) > MAX_OUTPUT:
        raise ValueError("Output too large")
    return raw

def validate(graph):
    if not isinstance(graph, dict) or not graph or len(graph) > 2000:
        raise ValueError("Expected nonempty ComfyUI API-format node map")
    for node_id, node in graph.items():
        if not isinstance(node_id, str) or not isinstance(node, dict):
            raise ValueError("Invalid API node")
        if not isinstance(node.get("class_type"), str) or not node["class_type"] or not isinstance(node.get("inputs"), dict):
            raise ValueError("Expected class_type and inputs; export API format, not UI format")
    return sorted({n["class_type"] for n in graph.values()})

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("workflow", nargs="?", type=Path)
    p.add_argument("--submit", action="store_true")
    p.add_argument("--receipt", type=Path)
    p.add_argument("--history")
    a = p.parse_args(argv)
    try:
        if a.history:
            if a.workflow or a.submit or a.receipt:
                raise ValueError("History is a standalone read-only operation")
            result = request("/history/" + a.history)
        else:
            if not a.workflow:
                raise ValueError("Workflow path required")
            raw = a.workflow.read_bytes()
            if len(raw) > MAX:
                raise ValueError("Workflow too large")
            graph = json.loads(raw)
            classes = validate(graph)
            result = {"workflow_sha256": hashlib.sha256(raw).hexdigest(), "node_classes": classes, "status": "shape_validated"}
            if a.submit:
                if not a.receipt:
                    raise ValueError("Explicit local receipt path required to submit")
                if a.receipt.exists():
                    raise ValueError("Receipt already exists; choose a new job path")
                a.receipt.parent.mkdir(parents=True, exist_ok=True)
                known = request("/object_info")
                missing = sorted(set(classes) - set(known))
                if missing:
                    raise ValueError("Missing node classes: " + ", ".join(missing))
                require_idle()
                queued = request("/prompt", {"prompt": graph})
                if not queued.get("prompt_id"):
                    raise ValueError("Server did not return a prompt ID")
                result.update(status="queued_not_completed", prompt_id=queued["prompt_id"])
                # Print ID even if receipt write fails; never resubmit automatically.
                print(json.dumps(result, indent=2), flush=True)
                with a.receipt.open("x", encoding="utf-8") as f:
                    json.dump(result, f, indent=2)
                return 0
            if a.receipt:
                raise ValueError("Receipt requires --submit")
        print(json.dumps(result, indent=2))
        return 0
    except (OSError, ValueError, URLError, TypeError, RuntimeError, KeyError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
