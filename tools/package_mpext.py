#!/usr/bin/env python3
"""按 Mind+ V1 原生导出格式同步 libraries.zip、asset.python.files 与根目录 .mpext。"""
import hashlib
import io
import json
import os
import sys
import zipfile

sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY_DIR = os.path.join(ROOT, "python")
LIB_DIR = os.path.join(PY_DIR, "libraries")
FIXED_TIME = (2026, 1, 1, 0, 0, 0)
RESOURCE_DIRS = ("_images", "_locales", "_menus")


def zip_write(zf, arcname, data, compress_type=zipfile.ZIP_DEFLATED):
    info = zipfile.ZipInfo(arcname, date_time=FIXED_TIME)
    info.compress_type = compress_type
    zf.writestr(info, data)


def build_libraries_zip():
    """把 python/libraries 下的 .py 源码与 requirements.txt 打成 libraries.zip（不含 .pyc）。"""
    inner_names = sorted(
        n for n in os.listdir(LIB_DIR)
        if os.path.isfile(os.path.join(LIB_DIR, n))
        and (n.endswith(".py") or n == "requirements.txt")
    )
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        for name in inner_names:
            with open(os.path.join(LIB_DIR, name), "rb") as f:
                zip_write(zf, name, f.read())
    out = os.path.join(LIB_DIR, "libraries.zip")
    with open(out, "wb") as f:
        f.write(buf.getvalue())
    return inner_names


def main():
    cfg_path = os.path.join(ROOT, "config.json")
    with open(cfg_path, "r", encoding="utf-8") as f:
        cfg = json.load(f)

    inner_names = build_libraries_zip()
    files = []
    for d in RESOURCE_DIRS:
        base_dir = os.path.join(PY_DIR, d)
        if not os.path.isdir(base_dir):
            continue
        for base, dirs, names in os.walk(base_dir):
            dirs[:] = sorted(x for x in dirs if x != "__pycache__")
            for name in sorted(names):
                if name.endswith((".pyc", ".pyo")) or name in (".DS_Store", "Thumbs.db"):
                    continue
                rel = os.path.relpath(os.path.join(base, name), PY_DIR).replace(os.sep, "/")
                files.append(rel)
    files.append("libraries/libraries.zip")
    files.sort()
    cfg["asset"]["python"]["files"] = files
    with open(cfg_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n")

    # V1 网络 git 加载要求文件名格式：<author小写>-<id>-thirdex-V<version>.mpext
    prefix = "%s-%s-thirdex-V" % (cfg["author"].lower(), cfg["id"])
    out_name = "%s%s.mpext" % (prefix, cfg["version"])
    for old in os.listdir(ROOT):
        if old.endswith(".mpext") and (old.startswith(prefix) or old == "feihongdrone.mpext") and old != out_name:
            os.remove(os.path.join(ROOT, old))

    out_path = os.path.join(ROOT, out_name)
    with zipfile.ZipFile(out_path, "w") as zf:
        with open(cfg_path, "rb") as f:
            zip_write(zf, "config.json", f.read())
        dir_entries = ["python/"]
        subdirs = sorted({rel.split("/")[0] for rel in files if "/" in rel})
        for sub in subdirs:
            dir_entries.append("python/%s/" % sub)
        for entry in dir_entries:
            zip_write(zf, entry, b"", compress_type=zipfile.ZIP_STORED)
        zip_files = ["python/main.ts"] + ["python/" + rel for rel in files]
        for arc in zip_files:
            with open(os.path.join(ROOT, arc.replace("/", os.sep)), "rb") as f:
                zip_write(zf, arc, f.read())

    raw = open(out_path, "rb").read()
    print("mpext: %s" % out_name)
    print("files (asset.python.files): %s" % files)
    print("libraries.zip inner: %s" % inner_names)
    print("size: %d bytes, sha256: %s" % (len(raw), hashlib.sha256(raw).hexdigest()))


if __name__ == "__main__":
    main()
