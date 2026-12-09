#!/usr/bin/env python3
"""Rebuild the SnappyMail TOS 7 packages deterministically.

Renders the 4 package files from src/snappymail/ for both
platforms and packs them as reproducible .tar.gz archives
(fixed timestamps/owners) under dist/<platform>/.
"""
import gzip
import hashlib
import io
import json
import tarfile
from pathlib import Path

KEY = "snappymail"
APP_ID = "snappymail-fe2131art"
VERSION = "3.3.0"
HOST_PORT = 18167
PUBLISHER = "fe2131-art"
HELP_URL = "https://github.com/the-djmaze/snappymail"
OFFICIAL_URL = "https://snappymail.eu/"
PLATFORMS = ("x86_64", "aarch64")
ROOT = Path(__file__).resolve().parent


def config_ini(platform):
    cfg = {
        "id": APP_ID,
        "icon": f"/images/icons/{APP_ID}.svg",
        "publisher": PUBLISHER,
        "path": "http://${ip}:%d" % HOST_PORT,
        "exec": True,
        "open_path": True,
        "resize": True,
        "maxmin": True,
        "width": 0,
        "height": 0,
        "help": HELP_URL,
        "version": VERSION,
        "beta": False,
        "low_version": "TOS7.0",
        "category": ["Utilities"],
        "depend": ["DockerEngine"],
        "relation": ["docker", "DockerEngine"],
        "platform": platform,
        "official": OFFICIAL_URL,
        "application_type": "docker",
        "system_id": "",
        "package": "",
        "compose_project": APP_ID,
        "user": APP_ID,
        "allow_open_in_mobile": False,
    }
    return json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"


def render_files(platform):
    src = ROOT / "src" / KEY
    lang = (src / f"{KEY}.lang").read_text(encoding="utf-8")
    lang = lang.replace("__PUBLISHER__", PUBLISHER)
    if PUBLISHER not in lang:
        raise ValueError("lang file has no __PUBLISHER__ token")
    compose = (src / "docker-compose.yml").read_text(encoding="utf-8")
    compose = compose.replace("__APP_ID__", APP_ID)
    if APP_ID not in compose:
        raise ValueError("compose file has no __APP_ID__ token")
    icon = (src / f"{KEY}.svg").read_text(encoding="utf-8")
    return {
        "config.ini": config_ini(platform),
        f"{APP_ID}.lang": lang,
        f"{APP_ID}.svg": icon,
        "docker-compose.yml": compose,
    }


def write_tar(tar_path, files):
    with open(tar_path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw,
                           mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for name in sorted(files):
                    data = files[name].encode("utf-8")
                    info = tarfile.TarInfo(name)
                    info.size = len(data)
                    info.mtime = 0
                    info.uid = info.gid = 0
                    info.uname = info.gname = ""
                    info.mode = 0o644
                    tar.addfile(info, io.BytesIO(data))


def main():
    for platform in PLATFORMS:
        files = render_files(platform)
        out_dir = ROOT / "dist" / platform
        out_dir.mkdir(parents=True, exist_ok=True)
        tar_path = out_dir / f"{APP_ID}.tar.gz"
        write_tar(tar_path, files)
        digest = hashlib.sha256(tar_path.read_bytes()).hexdigest()
        print(f"{platform}: {tar_path} sha256={digest}")


if __name__ == "__main__":
    main()
