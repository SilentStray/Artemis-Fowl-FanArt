"""One exclusive studio GPU job at a time, across every checkout and agent of this Windows user.

The operating system holds the lock, so it disappears with a crashed process and there is no stale
lock to clear. It cannot see other GPU programs or jobs queued directly in ComfyUI; jobs.run checks
ComfyUI's queue as well, but someone could still queue a job there moments later.
"""
import contextlib
import json
import os
import sys
import time
from pathlib import Path
from . import core

sys.path.insert(0, str(core.ROOT / "research-engine"))
import oslock

LOCK = Path.home() / ".artemis-studio" / "gpu.lock"


def holder(lock=LOCK):
    """Who holds the lock, or None."""
    if not lock.is_file():
        return None
    try:
        with oslock.held(lock, timeout=0):
            return None
    except TimeoutError:
        try:
            return json.loads(lock.read_text(encoding="utf-8"))
        except ValueError:
            return {"pid": None, "label": "just starting"}


@contextlib.contextmanager
def exclusive(label, lock=LOCK):
    holding = oslock.held(lock, timeout=0.2)
    try:
        f = holding.__enter__()
    except TimeoutError:
        raise RuntimeError("GPU is reserved: " + json.dumps(holder(lock))) from None
    try:
        f.truncate(0)
        f.write(json.dumps({"pid": os.getpid(), "label": label,
                            "since": time.strftime("%Y-%m-%dT%H:%M:%S%z")}).encode("utf-8"))
        f.flush()
        yield
    finally:
        holding.__exit__(None, None, None)
