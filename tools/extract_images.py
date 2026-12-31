#!/usr/bin/env python3
"""Extract ui/textures/*.png from the main pak of a modpack zip.

Usage: python3 tools/extract_images.py <modpack.zip> <outdir>
"""
import io
import os
import sys
import zipfile


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    zip_path, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    with zipfile.ZipFile(zip_path) as outer:
        names = outer.namelist()
        main_pak = "zil130g.pak" if "zil130g.pak" in names else names[0]
        data = outer.read(main_pak)
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        for info in zf.infolist():
            if info.is_dir():
                continue
            if info.filename.startswith("ui/textures/") and info.filename.lower().endswith(".png"):
                out = os.path.join(outdir, os.path.basename(info.filename))
                with open(out, "wb") as fh:
                    fh.write(zf.read(info))
                print(f"wrote {out} ({info.file_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
