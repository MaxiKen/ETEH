"""Rebuild a pack zip from the ETEH_Bootcamp_Pack folder.

    python3 _build/rev/make_pack_zip.py 6        # writes ETEH_Bootcamp_Pack_v6.zip at the repo root

Layout (kept identical between rebuilds so the zip only changes when a file changes):
  * every folder gets its own "dir/" entry; entries are sorted by name
  * fixed timestamp 2026-11-27 12:00:00, Unix permissions 755 (folders) / 644 (files), deflate level 9
  * Office lock files (~$...), .DS_Store, Thumbs.db and *.tmp are left out
The older zips (v1 - v5) are never touched.
"""
import os
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PACK = "ETEH_Bootcamp_Pack"
STAMP = (2026, 11, 27, 12, 0, 0)
DIR_ATTR = 0o40755 << 16          # as in v1 - v6: Unix mode only, no MS-DOS directory bit
FILE_ATTR = 0o644 << 16


def skip(name):
    return name.startswith("~$") or name in (".DS_Store", "Thumbs.db") or name.endswith(".tmp")


def entries():
    out = []
    for r, dirs, files in os.walk(ROOT / PACK):
        rel = Path(r).relative_to(ROOT).as_posix()
        out.append((rel + "/", None))
        out += [(f"{rel}/{f}", Path(r) / f) for f in files if not skip(f)]
    return sorted(out)


def main(version):
    target = ROOT / f"ETEH_Bootcamp_Pack_v{version}.zip"
    tmp = target.with_suffix(".zip.part")
    n_dir = n_file = 0
    with zipfile.ZipFile(tmp, "w") as z:
        for name, path in entries():
            info = zipfile.ZipInfo(name, STAMP)
            info.create_system = 3
            if path is None:
                info.external_attr, info.compress_type = DIR_ATTR, zipfile.ZIP_STORED
                z.writestr(info, b"")
                n_dir += 1
            else:
                info.external_attr, info.compress_type = FILE_ATTR, zipfile.ZIP_DEFLATED
                z.writestr(info, path.read_bytes(), compresslevel=9)
                n_file += 1
    tmp.replace(target)
    print(f"{target.name}: {n_file} files + {n_dir} folders = {n_file + n_dir} entries, "
          f"{target.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 6)
