"""Automatic updates from GitHub Releases, and backup / restore of your data.

The desktop app (PostPartita.exe on Windows) checks the latest release of REPO. When it is
newer, the page shows a banner; one click downloads the installer, runs it silently and
closes the app: the installer then reopens the new version. Your data folder is not touched.
"""

from __future__ import annotations

import io
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import urllib.request
import zipfile
from typing import Callable, Optional

from . import __version__, store

# GitHub repository that publishes the releases ("owner/name").
REPO = "lorenzopioli01/postpartita"
CHECK_EVERY = 6 * 3600

_info: dict = {}
_checked = 0.0
_job = {"state": "idle", "progress": 0, "error": None}
_lock = threading.Lock()
on_exit: Optional[Callable[[], None]] = None   # set by the desktop app: closes the window


def repo() -> str:
    return os.environ.get("POSTPARTITA_UPDATE_REPO") or store.load_config().get("update_repo") or REPO


def _ver(tag: str) -> tuple:
    return tuple(int(x) for x in re.findall(r"\d+", tag or "")[:3]) or (0,)


def can_install() -> bool:
    """Only the installed Windows app can replace itself."""
    return sys.platform == "win32" and getattr(sys, "frozen", False)


def check(force: bool = False) -> dict:
    global _info, _checked
    if not force and _info and time.time() - _checked < CHECK_EVERY:
        return {**_info, "job": dict(_job)}
    info = {"current": __version__, "available": False, "can_install": can_install()}
    if "OWNER/" in repo():
        info["error"] = "aggiornamenti non ancora configurati"
    else:
        try:
            req = urllib.request.Request(f"https://api.github.com/repos/{repo()}/releases/latest",
                                         headers={"Accept": "application/vnd.github+json",
                                                  "User-Agent": f"PostPartita/{__version__}"})
            with urllib.request.urlopen(req, timeout=6) as r:
                rel = json.loads(r.read().decode())
            asset = next((a for a in rel.get("assets", [])
                          if re.search(r"Setup.*\.exe$", a.get("name", ""), re.I)), None)
            info.update({
                "latest": rel.get("tag_name", "").lstrip("v"),
                "notes": (rel.get("body") or "").strip()[:1500],
                "page": rel.get("html_url"),
                "asset": asset and asset.get("browser_download_url"),
                "size": asset and asset.get("size"),
            })
            info["available"] = _ver(info["latest"]) > _ver(__version__)
        except Exception as e:  # offline, rate limited...: just say nothing is available
            info["error"] = str(e)[:200]
    _info, _checked = info, time.time()
    return {**info, "job": dict(_job)}


def _installer_path() -> str:
    return os.path.join(tempfile.gettempdir(), "PostPartita-Setup-update.exe")


def cleanup() -> None:
    """Delete the installer downloaded by the last update (about 80 MB): once the app
    starts again, the update is done and the file is no longer needed."""
    try:
        if os.path.isfile(_installer_path()):
            os.remove(_installer_path())
    except OSError:
        pass   # still in use or not ours to delete: try again next time


def _download_and_run(url: str, size: Optional[int]) -> None:
    try:
        _job.update(state="download", progress=0, error=None)
        path = _installer_path()
        req = urllib.request.Request(url, headers={"User-Agent": f"PostPartita/{__version__}"})
        with urllib.request.urlopen(req, timeout=30) as r, open(path, "wb") as f:
            total = size or int(r.headers.get("Content-Length") or 0)
            done = 0
            while True:
                chunk = r.read(1 << 16)
                if not chunk:
                    break
                f.write(chunk)
                done += len(chunk)
                if total:
                    _job["progress"] = int(done * 100 / total)
        if size and os.path.getsize(path) != size:
            raise RuntimeError("download incompleto, riprova")
        _job.update(state="install", progress=100)
        flags = getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0)
        subprocess.Popen([path, "/SILENT", "/SUPPRESSMSGBOXES", "/NORESTART", "/CLOSEAPPLICATIONS"],
                         creationflags=flags, close_fds=True)
        time.sleep(1.5)
        if on_exit:
            on_exit()       # the installer replaces the files and reopens PostPartita
    except Exception as e:
        _job.update(state="error", error=str(e)[:200])


def install() -> dict:
    with _lock:
        if _job["state"] in ("download", "install"):
            return dict(_job)
        info = check()
        if not info.get("available") or not info.get("asset"):
            return {"state": "error", "error": "nessun aggiornamento da installare"}
        if not can_install():
            return {"state": "error", "error": "da qui non posso aggiornarmi: scarica la nuova versione dalla pagina del progetto"}
        threading.Thread(target=_download_and_run, args=(info["asset"], info.get("size")), daemon=True).start()
        _job.update(state="download", progress=0, error=None)
        return dict(_job)


# ---------------------------------------------------------------- backup / restore

_SAFE = re.compile(r"^(?:[a-z_]+\.json|analyses/[A-Za-z0-9._:-]+\.json)$")


def backup_bytes() -> bytes:
    """A zip with all your PostPartita data (settings, games, analyses, progress)."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _dirs, files in os.walk(store.HOME):
            for name in files:
                full = os.path.join(root, name)
                rel = os.path.relpath(full, store.HOME).replace(os.sep, "/")
                if _SAFE.match(rel):
                    z.write(full, rel)
        z.writestr("postpartita-backup.json", json.dumps({"version": __version__, "created": int(time.time())}))
    return buf.getvalue()


def restore_bytes(data: bytes) -> dict:
    """Replace your data with a backup. The current data is saved first, just in case."""
    try:
        z = zipfile.ZipFile(io.BytesIO(data))
    except zipfile.BadZipFile:
        raise ValueError("questo file non è un backup di PostPartita")
    names = z.namelist()
    if "postpartita-backup.json" not in names:
        raise ValueError("questo file non è un backup di PostPartita")
    files = [n for n in names if _SAFE.match(n)]
    os.makedirs(store.HOME, exist_ok=True)
    safety = os.path.join(store.HOME, f"prima-del-ripristino-{time.strftime('%Y%m%d-%H%M%S')}.zip")
    with open(safety, "wb") as f:
        f.write(backup_bytes())
    for n in files:
        target = os.path.join(store.HOME, *n.split("/"))
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "wb") as f:
            f.write(z.read(n))
    games = sum(1 for n in files if n.startswith("analyses/"))
    return {"files": len(files), "analyses": games, "safety_copy": safety}
