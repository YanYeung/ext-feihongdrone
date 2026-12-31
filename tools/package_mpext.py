#!/usr/bin/env python3
"""同步 config.json 的 asset.python.files 列表并打包根目录 feihongdrone.mpext（纯标准库）。"""
import hashlib
import json
import os
import sys
import zipfile

sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY_DIR = os.path.join(ROOT, "python")
EXCLUDE_NAMES = {".DS_Store", "Thumbs.db", "libraries.zip"}


def list_source_files():
    files = []
    for base, dirs, names in os.walk(PY_DIR):
        dirs[:] = sorted(d for d in dirs if d != "__pycache__")
        for name in sorted(names):
            if name in EXCLUDE_NAMES or name.endswith((".pyc", ".pyo")):
                continue
            full = os.path.join(base, name)
            files.append(os.path.relpath(full, PY_DIR).replace(os.sep, "/"))
    return sorted(files)


def main():
    cfg_path = os.path.join(ROOT, "config.json")
    with open(cfg_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)
    files = list_source_files()
    cfg["asset"]["python"]["files"] = files
    with open(cfg_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")

    out_path = os.path.join(ROOT, "feihongdrone.mpext")
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.write(cfg_path, arcname="config.json")
        for rel in files:
            zf.write(os.path.join(PY_DIR, rel), arcname="python/" + rel)

    raw = open(out_path, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    print("mpext: %s" % out_path)
    print("files (asset.python.files): %d, zip entries: %d" % (len(files), len(files) + 1))
    print("size: %d bytes" % len(raw))
    print("sha256: %s" % sha)


if __name__ == "__main__":
    main()
