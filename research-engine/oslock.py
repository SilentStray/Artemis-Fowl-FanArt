"""Interprocess lock held by the operating system, so a crashed holder can never leave it behind."""
import contextlib
import os
import time
from pathlib import Path

OFFSET = 1 << 20  # Lock a byte past the content, so the file itself stays readable on Windows.


def _try(f):
    try:
        if os.name == "nt":
            import msvcrt
            f.seek(OFFSET)
            msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except OSError:
        return False


def _release(f):
    if os.name == "nt":
        import msvcrt
        f.seek(OFFSET)
        msvcrt.locking(f.fileno(), msvcrt.LK_UNLCK, 1)
    else:
        import fcntl
        fcntl.flock(f, fcntl.LOCK_UN)


@contextlib.contextmanager
def held(path, timeout=10.0):
    """Yield the open lock file, or raise TimeoutError. The file is kept; deleting it would reopen the race."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a+b") as f:
        deadline = time.monotonic() + timeout
        while not _try(f):
            if time.monotonic() >= deadline:
                raise TimeoutError("Locked by another process: " + path.name)
            time.sleep(0.02)
        try:
            yield f
        finally:
            _release(f)
