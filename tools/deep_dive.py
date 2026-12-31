#!/usr/bin/env python3
"""Deep-dive a SnowRunner pak mod: strings, truck XMLs, mesh/texture links.

Usage:
    python3 tools/deep_dive.py <modpack.zip> <report.md>

Answers, in particular:
  * display names of the trucks (from texts/strings_*.str)
  * which prebuild mesh each truck/addon/tuning/wheel XML uses (Mesh="")
  * which textures (pc.pak .pct files) each prebuild mesh mentions in its
    binary data (substring search of texture stems)
  * which local sounds each truck XML references (Sound="")
  * InstallSocket types of every addon, and socket types of every truck
"""
import io
import re
import sys
import zipfile
from collections import defaultdict


def fmt(n: int) -> str:
    for unit in ("B", "KiB", "MiB", "GiB"):
        if abs(n) < 1024 or unit == "GiB":
            return f"{n:,.0f} {unit}" if unit == "B" else f"{n:,.1f} {unit}"
        n /= 1024
    return f"{n:,.1f} GiB"


def decode(raw: bytes) -> str:
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return raw.decode("utf-16", errors="replace")
    # heuristic: lots of NUL bytes in even positions -> UTF-16LE without BOM
    sample = raw[:400]
    if len(sample) > 20 and sample[1::2].count(0) > len(sample) // 8:
        try:
            return raw.decode("utf-16le")
        except UnicodeDecodeError:
            pass
    for enc in ("utf-8", "cp1251", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def attrs(text, attr):
    return re.findall(rf'{attr}="([^"]+)"', text)


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    zip_path, out_path = sys.argv[1], sys.argv[2]
    lines = []

    with zipfile.ZipFile(zip_path) as outer:
        pak_data = {i.filename: outer.read(i) for i in outer.infolist() if not i.is_dir()}

    main_pak_name = "zil130g.pak" if "zil130g.pak" in pak_data else sorted(pak_data)[0]
    main_zf = zipfile.ZipFile(io.BytesIO(pak_data[main_pak_name]))
    main_files = {i.filename: main_zf.read(i) for i in main_zf.infolist() if not i.is_dir()}
    lines.append(f"# Deep dive: `{zip_path}`")
    lines.append("")
    lines.append(f"Main pak analysed: `{main_pak_name}` ({len(main_files)} files)")
    lines.append("")

    # ---------- strings ----------
    for name in ("texts/strings_russian.str", "texts/strings_english.str"):
        if name in main_files:
            lines.append(f"## FULL CONTENTS: `{name}`")
            lines.append("")
            lines.append("```")
            lines.append(decode(main_files[name]))
            lines.append("```")
            lines.append("")

    meshes = {}  # basename -> full path, for prebuild/meshes/*
    for fn, data in main_files.items():
        if fn.startswith("prebuild/meshes/"):
            meshes[fn.rsplit("/", 1)[-1]] = (fn, data)

    def resolve_mesh(attr_value):
        """Map a Mesh="..." attribute to a prebuild/meshes/* file."""
        cand = attr_value.replace("\\", "/")
        variants = [
            cand.replace("/", "_"),
            "trucks_" + cand.replace("/", "_"),
            cand.rsplit("/", 1)[-1],
            "trucks_" + cand.rsplit("/", 1)[-1],
        ]
        for v in variants:
            if v in meshes:
                return v
        # suffix match fallback
        tail = variants[0].split("_", 1)[-1] if "_" in variants[0] else variants[0]
        hits = [m for m in meshes if m.endswith(tail)]
        return hits[0] if len(hits) == 1 else None

    # ---------- texture -> mesh binary mentions ----------
    pc_names = [n for n in pak_data if n == "pc.pak"] or [n for n in pak_data if n != main_pak_name]
    texture_stems = {}  # stem -> pak path
    if pc_names:
        pc_zf = zipfile.ZipFile(io.BytesIO(pak_data[pc_names[0]]))
        for i in pc_zf.infolist():
            if i.is_dir():
                continue
            base = i.filename.rsplit("/", 1)[-1]
            stem = base.rsplit(".", 1)[0] if "." in base else base
            texture_stems[stem] = i.filename
    lines.append(f"## Mesh -> textures mentioned in mesh binary "
                 f"(platform pak: `{pc_names[0] if pc_names else '-'}`, {len(texture_stems)} textures)")
    lines.append("")
    # variant search: full stem, stem without __suffix, stem without leading "NNN_"
    variant_to_stems = defaultdict(set)
    for stem in texture_stems:
        variant_to_stems[stem].add(stem)
        if "__" in stem:
            variant_to_stems[stem.split("__", 1)[0]].add(stem)
        if "_" in stem:
            variant_to_stems[stem.split("_", 1)[1]].add(stem)
    mesh_textures = {}
    for base, (full, data) in sorted(meshes.items()):
        hits = set()
        for variant, stems in variant_to_stems.items():
            if variant.encode() in data:
                hits.update(stems)
        hits = sorted(hits)
        mesh_textures[base] = hits
        lines.append(f"- `{base}` ({fmt(len(data))}) -> {len(hits)} texture(s): "
                     + (", ".join(hits) if hits else "(none found)"))
    lines.append("")
    lines.append("### Printable strings in meshes containing 'zil131' or '131_zil'")
    lines.append("")
    for base, (full, data) in sorted(meshes.items()):
        strs = re.findall(rb"[ -~]{4,}", data)
        interesting = sorted({s.decode() for s in strs if b"zil131" in s.lower() or b"131_zil" in s.lower()})
        if interesting:
            lines.append(f"- `{base}`: " + ", ".join(f"`{s}`" for s in interesting[:20]))
    lines.append("")

    # sample of printable strings from one mesh, to learn the format
    lines.append("## Sample strings from mesh binaries (containing 'pct' or 'texture')")
    lines.append("")
    for base, (full, data) in sorted(meshes.items())[:12]:
        strs = re.findall(rb"[ -~]{5,}", data)
        interesting = [s.decode() for s in strs if b"pct" in s.lower() or b"texture" in s.lower()]
        if interesting:
            lines.append(f"- `{base}`:")
            for s in interesting[:15]:
                lines.append(f"  - `{s}`")
    lines.append("")

    # ---------- XML files ----------
    xml_files = {fn: decode(data) for fn, data in main_files.items() if fn.lower().endswith(".xml")}

    truck_files = sorted(fn for fn in xml_files if re.fullmatch(r"classes/trucks/[^/]+\.xml", fn))
    lines.append(f"## Truck definitions: {len(truck_files)}")
    lines.append("")
    for fn in truck_files:
        text = xml_files[fn]
        lines.append(f"### `{fn}`")
        lines.append("")
        for label, pat in (
            ("TruckImage", r'TruckImage="([^"]+)"'),
            ("TruckType", r'TruckType="([^"]+)"'),
            ("FuelCapacity", r'FuelCapacity="([^"]+)"'),
            ("DefaultWheelType", r'DefaultWheelType="([^"]+)"'),
            ("UiName", r'UiName="([^"]+)"'),
            ("UiDesc", r'UiDesc="([^"]+)"'),
        ):
            m = re.search(pat, text)
            if m:
                lines.append(f"- {label}: `{m.group(1)}`")
        mesh_attrs = list(dict.fromkeys(attrs(text, "Mesh")))
        lines.append(f"- Mesh attributes ({len(mesh_attrs)}):")
        for ma in mesh_attrs:
            lines.append(f"  - `{ma}` -> prebuild mesh `{resolve_mesh(ma)}`")
        local_sounds = sorted({s for s in attrs(text, "Sound") if not s.startswith("trucks/")})
        lines.append(f"- Local sounds: {', '.join('`'+s+'`' for s in local_sounds) or '(none)'}")
        sockets = re.findall(r"<(\w*Socket)\b[^>]*>", text)
        lines.append(f"- Socket tags ({len(sockets)}): {sorted(set(sockets))}")
        sock_types = sorted(set(re.findall(r"<\w*Socket\b[^>]*Type=\"([^\"]+)\"", text)))
        lines.append(f"- Socket Types: {', '.join('`'+s+'`' for s in sock_types) or '(none)'}")
        sock_names = sorted(set(re.findall(r"<Socket\b[^>]*Names=\"([^\"]+)\"", text)))
        lines.append(f"- Socket Names (addon sockets): {', '.join('`'+s+'`' for s in sock_names) or '(none)'}")
        lines.append(f"- All Type= values (incl addon/tuning refs): "
                     + ", ".join("`" + t + "`" for t in sorted(set(attrs(text, "Type")))))
        lines.append(f"- All File= values: "
                     + (", ".join("`" + t + "`" for t in sorted(set(attrs(text, "File"))))) or "(none)")
        trailer_lines = [ln.strip() for ln in text.splitlines() if "trailer" in ln.lower()]
        if trailer_lines:
            lines.append(f"- Trailer-related lines ({len(trailer_lines)}):")
            for ln in trailer_lines[:25]:
                lines.append(f"  - `{ln[:200]}`")
        lines.append("")

    lines.append("## FULL CONTENTS of truck definitions")
    lines.append("")
    for fn in truck_files:
        lines.append(f"### `{fn}`")
        lines.append("")
        lines.append("```xml")
        lines.append(xml_files[fn])
        lines.append("```")
        lines.append("")

    # ---------- all other XMLs: mesh + install socket table ----------
    lines.append("## Every XML: Mesh attributes and InstallSocket types")
    lines.append("")
    lines.append("| XML file | Mesh= -> prebuild | InstallSocket Type |")
    lines.append("|---|---|---|")
    for fn in sorted(xml_files):
        text = xml_files[fn]
        mesh_attrs = list(dict.fromkeys(attrs(text, "Mesh")))
        mesh_str = "; ".join(f"`{ma}` -> `{resolve_mesh(ma)}`" for ma in mesh_attrs) or "-"
        inst = re.findall(r"<InstallSocket\b[^>]*Type=\"([^\"]+)\"", text)
        inst_str = ", ".join(f"`{t}`" for t in inst) or "-"
        lines.append(f"| `{fn}` | {mesh_str} | {inst_str} |")
    lines.append("")

    # mesh -> textures, resolved per truck (summary using resolved truck meshes)
    lines.append("## Textures per truck (via its resolved meshes)")
    lines.append("")
    for fn in truck_files:
        text = xml_files[fn]
        tex = set()
        used_meshes = []
        for ma in dict.fromkeys(attrs(text, "Mesh")):
            r = resolve_mesh(ma)
            if r:
                used_meshes.append(r)
                tex.update(mesh_textures.get(r, []))
        lines.append(f"- `{fn}` meshes {used_meshes} -> textures ({len(tex)}): {sorted(tex)}")
    lines.append("")

    unresolved = sorted(
        {ma for text in xml_files.values() for ma in attrs(text, "Mesh") if resolve_mesh(ma) is None}
    )
    lines.append("## Unresolved Mesh= attributes")
    lines.append("")
    if unresolved:
        for ma in unresolved:
            lines.append(f"- `{ma}`")
    else:
        lines.append("- (none)")
    lines.append("")

    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
