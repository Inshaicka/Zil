#!/usr/bin/env python3
"""Build a PC-only, ZIL-131-only version of the zil130g modpack.

Usage:
    python3 tools/build_zil131_only.py <original.zip> <out.zip> <report.md>

The original zip contains zil130g.pak (classes/meshes/texts) plus
pc/xbox_one/playstation_4 platform paks (textures + sounds).  The truck
that the father wants -- the one in the shop called "Z-4327" (class
`z4327`, sounds/textures/addons from the 131 family) -- is kept together
with everything it references: its wheels, its frame addons, the
trailers on its ZilTrailer socket, customization presets, and the PC
textures/sounds its meshes and XML use.  Everything else (the other
four trucks, console paks, unused meshes/textures/sounds) is dropped.

Console paks are not included in the output at all.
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


# ---------------------------------------------------------------------------
# What to keep from zil130g.pak (XML classes).  Meshes are resolved from
# these XMLs; ui/textures and texts are handled explicitly below.
KEEP_XML = {
    "classes/trucks/z4327.xml",
    "classes/customization_presets/customization_preset.xml",
    "classes/engines/e_zil130.xml",
    "classes/gearboxes/gearboxes_zil130.xml",
    "classes/suspensions/s_zil4327.xml",
    "classes/winches/winches_130_trucks.xml",
    "classes/trucks/z130_tuning/zil130_diff_lock_default.xml",
    "classes/trucks/addons/z130_snorkel.xml",
    "classes/trucks/addons/zil130_bak.xml",
    "classes/trucks/addons/zil130_balonu.xml",
    "classes/trucks/addons/zil130_bort_short.xml",
    "classes/trucks/addons/zil130_bort_short_bydka.xml",
    "classes/trucks/addons/zil130_exhaust.xml",
    "classes/trucks/addons/zil130_zapaska2.xml",
    "classes/trucks/addons/zil131_kung.xml",
    "classes/trucks/addons/zil131_tank.xml",
    "classes/trucks/addons/zil131_zapaska.xml",
    "classes/trucks/z_stuff/stuff_bobblehead_joker4.xml",
    "classes/trucks/z_stuff/stuff_dog4.xml",
    "classes/trucks/z_stuff/stuff_hula_girl4.xml",
    "classes/trucks/z_stuff/stuff_masha4.xml",
    "classes/trucks/trailers/pricep_zil130.xml",
    "classes/trucks/trailers/pricep_zil130_cist.xml",
    "classes/wheels/wheels_zil4327.xml",
    "classes/wheels/wheels_zil4327a.xml",
    "classes/wheels/wheels_zil4327b.xml",
    "classes/wheels/wheels_zil4327c.xml",
    "classes/wheels/zil_wheel_pr.xml",
}

KEEP_UI = {"ui/textures/Z4327.png", "ui/textures/shopImgZ4327.png"}
KEEP_TEXTS = {"texts/strings_russian.str", "texts/strings_english.str"}

# Truck sections to strip from customization_preset.xml
DROP_PRESET_TRUCKS = (b"z130g", b"z4502", b"z130_am", b"z130g_am")

# Meshes that must end up in the output (sanity check after resolution)
EXPECTED_MESHES = {
    "trucks_z4327",
    "wheels_zil4327_tire", "wheels_zil4327_rim",
    "wheels_zil4327_tire2", "wheels_zil4327_rim2",
    "wheels_zil4327_tire3", "wheels_zil4327_rim3",
    "wheels_zil4327_tire4", "wheels_zil4327_rim4",
    "wheels_zil_wheel_pr",
    "trucks_zil_addons_zil130_exhaust",
    "trucks_zil_addons_zil130_bak",
    "trucks_zil_addons_zil130_balonu",
    "trucks_zil_addons_zil130_bort_short",
    "trucks_zil_addons_zil130_bort_short_bydka",
    "trucks_zil_addons_zil130_zapaska2",
    "trucks_zil_addons_zil131_kung",
    "trucks_zil_addons_zil131_tank",
    "trucks_zil_addons_zil131_zapaska",
    "trucks_trailers_pricep_zil130",
    "trucks_trailers_pricep_zil130_cist",
}

# Tokens that must NOT appear in kept XMLs (dropped trucks/classes).
FORBIDDEN_TOKENS = [
    'classes/trucks/z130g.xml', 'Sound="zil_idle"', 'wheels_zil130"',
    'Type="s_zil130"', 'shopImgZ130', 'shopImgZ4502',
]


def resolve_mesh(attr_value, meshes):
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
    tail = variants[0].split("_", 1)[-1] if "_" in variants[0] else variants[0]
    hits = [m for m in meshes if m.endswith(tail)]
    return hits[0] if len(hits) == 1 else None


def texture_candidates(ref):
    ref = ref.replace("\\", "/").lstrip("/")
    base = ref.rsplit("/", 1)[-1]
    stem = base.rsplit(".", 1)[0] if "." in base else base
    cands = {stem}
    path_noext = ref.rsplit(".", 1)[0] if "." in base else ref
    cands.add(path_noext.replace("/", "_"))
    parts = path_noext.split("/")
    if len(parts) > 1:
        cands.add("_".join(parts[-2:]))
        cands.add("_".join(parts[1:]))
    return cands


def extract_texture_refs(data):
    refs = set()
    for s in re.findall(rb"[ -~]{4,}", data):
        txt = s.decode("ascii", errors="ignore")
        for m in re.findall(r'(?:AlbedoMap|NormalMap|Texture|Albedo|Normal)="([^"]+)"', txt):
            refs.add(m)
        for m in re.findall(r"([\w./\\-]+\.(?:dds|pct|tga|png))", txt, re.I):
            refs.add(m)
    return refs


def main() -> int:
    if len(sys.argv) != 4:
        print(__doc__)
        return 2
    src_zip, out_zip, report_path = sys.argv[1], sys.argv[2], sys.argv[3]
    lines = []
    problems = []

    with zipfile.ZipFile(src_zip) as outer:
        pak_names = [i.filename for i in outer.infolist() if not i.is_dir()]
        pak_data = {n: outer.read(n) for n in pak_names}
    lines.append("# Build report: ZIL-131-only PC modpack")
    lines.append("")
    lines.append(f"Source zip entries: {pak_names}")
    lines.append("")

    main_zf = zipfile.ZipFile(io.BytesIO(pak_data["zil130g.pak"]))
    main_files = {i.filename: main_zf.read(i) for i in main_zf.infolist() if not i.is_dir()}
    meshes = {}  # basename -> full path
    for fn in main_files:
        if fn.startswith("prebuild/meshes/"):
            meshes[fn.rsplit("/", 1)[-1]] = fn

    # --- decide kept XMLs -------------------------------------------------
    missing = sorted(KEEP_XML - set(main_files))
    if missing:
        problems.append(f"Expected XMLs missing in source: {missing}")
    keep_xml = sorted(KEEP_XML & set(main_files))

    def decode(raw: bytes) -> str:
        return raw.decode("utf-8", errors="replace")

    # --- resolve meshes from kept XMLs ------------------------------------
    kept_mesh_bases = set()
    unresolved_mesh_refs = defaultdict(list)
    for fn in keep_xml:
        text = decode(main_files[fn])
        for ma in dict.fromkeys(re.findall(r'Mesh="([^"]+)"', text)):
            r = resolve_mesh(ma, meshes)
            if r:
                kept_mesh_bases.add(r)
            else:
                unresolved_mesh_refs[fn].append(ma)
    missing_meshes = sorted(EXPECTED_MESHES - kept_mesh_bases)
    if missing_meshes:
        problems.append(f"Expected meshes not resolved from kept XMLs: {missing_meshes}")
    extra_meshes = sorted(kept_mesh_bases - EXPECTED_MESHES)
    kept_mesh_paths = sorted(meshes[b] for b in kept_mesh_bases)

    # --- customization presets: keep only z4327 ---------------------------
    preset_name = "classes/customization_presets/customization_preset.xml"
    preset = main_files[preset_name]
    for truck in DROP_PRESET_TRUCKS:
        pat = rb'<Truck Name="' + truck + rb'">.*?</Truck>\r?\n?'
        preset, n = re.subn(pat, b"", preset, flags=re.S)
        lines.append(f"Preset: removed Truck `{truck.decode()}` sections: {n}")
    if b'Name="z4327"' not in preset:
        problems.append("customization_preset.xml: z4327 section missing after edit!")
    for truck in DROP_PRESET_TRUCKS:
        if b'Name="' + truck + b'"' in preset:
            problems.append(f"customization_preset.xml: `{truck.decode()}` still present after edit!")
    lines.append("")

    # --- final zil130g.pak file set ---------------------------------------
    new_main = {}
    for fn in keep_xml:
        new_main[fn] = preset if fn == preset_name else main_files[fn]
    for fn in kept_mesh_paths:
        new_main[fn] = main_files[fn]
    for fn in sorted(KEEP_UI | KEEP_TEXTS):
        if fn in main_files:
            new_main[fn] = main_files[fn]
        else:
            problems.append(f"Expected kept file missing: {fn}")

    # --- forbidden token scan ---------------------------------------------
    lines.append("## Forbidden-token scan of kept XMLs")
    lines.append("")
    hits = []
    for fn in keep_xml:
        text = decode(new_main[fn])
        for tok in FORBIDDEN_TOKENS:
            if tok in text:
                hits.append((fn, tok))
    if hits:
        for fn, tok in hits:
            problems.append(f"Kept XML {fn} still references `{tok}`")
            lines.append(f"- ! `{fn}` contains `{tok}`")
    else:
        lines.append("- Clean (no references to dropped trucks/wheels/suspensions).")
    lines.append("")

    # --- sounds: referenced by kept XMLs ----------------------------------
    pc_zf = zipfile.ZipFile(io.BytesIO(pak_data["pc.pak"]))
    pc_files = {i.filename: pc_zf.read(i) for i in pc_zf.infolist() if not i.is_dir()}
    pc_by_norm = {}
    for fn in pc_files:
        pc_by_norm[fn.replace("\\", "/").lower()] = fn

    sound_refs = set()
    for fn in keep_xml:
        text = decode(new_main[fn])
        for s in re.findall(r'Sound="([^"]+)"', text):
            if not s.startswith("trucks/"):  # base-game sounds
                sound_refs.add(s)
    keep_sounds = set()
    unresolved_sounds = []
    for s in sorted(sound_refs):
        cand = "sounds/" + s.replace("\\", "/") + ".wav"
        hit = pc_by_norm.get(cand.lower())
        if hit:
            keep_sounds.add(hit)
        else:
            unresolved_sounds.append(s)
    if unresolved_sounds:
        problems.append(f"Local sounds referenced but not found in pc.pak: {unresolved_sounds}")

    # --- textures: referenced by kept meshes / XMLs -----------------------
    tex_paths = {fn: fn.rsplit("/", 1)[-1].rsplit(".", 1)[0] for fn in pc_files
                 if fn.lower().endswith(".pct")}
    stems = set(tex_paths.values())
    groups = defaultdict(set)  # prefix before "__" -> stems
    for stem in stems:
        groups[stem.split("__", 1)[0] if "__" in stem else stem].add(stem)

    keep_stems = set()
    ref_log = []
    def consider_refs(refs, source):
        matched = set()
        for ref in refs:
            for c in texture_candidates(ref):
                if c in stems:
                    matched.add(c)
        if matched:
            ref_log.append((source, sorted(matched)))
        keep_stems.update(matched)

    for fn in kept_mesh_paths:
        data = new_main[fn]
        # exact full-stem substring (conservative: keeps on any mention)
        exact_hits = []
        for stem in stems:
            if stem.encode() in data:
                keep_stems.add(stem)
                exact_hits.append(stem)
        if exact_hits:
            ref_log.append((fn + " [exact stem substrings]", sorted(exact_hits)))
        consider_refs(extract_texture_refs(data), fn)
    for fn in keep_xml:
        text = decode(new_main[fn])
        refs = set(re.findall(r'(?:AlbedoMap|NormalMap|Texture)="([^"]+)"', text))
        consider_refs(refs, fn)
    # sibling variants (diffuse/normal/specular sets share the "__" prefix)
    expanded = set(keep_stems)
    for stem in list(keep_stems):
        expanded.update(groups[stem.split("__", 1)[0] if "__" in stem else stem])
    keep_stems = {s for s in expanded if s in stems}
    keep_tex_paths = sorted(fn for fn, st in tex_paths.items() if st in keep_stems)

    # --- build new paks -----------------------------------------------------
    def build_pak(files):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
            for name in sorted(files):
                zf.writestr(name, files[name])
        return buf.getvalue()

    new_main_pak = build_pak(new_main)
    new_pc_files = {fn: pc_files[fn] for fn in sorted(keep_sounds) + keep_tex_paths}
    new_pc_pak = build_pak(new_pc_files)

    with zipfile.ZipFile(out_zip, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        zf.writestr("zil130g.pak", new_main_pak)
        zf.writestr("pc.pak", new_pc_pak)

    # --- verify built paks --------------------------------------------------
    for pak_name, blob, expect in (("zil130g.pak", new_main_pak, set(new_main)),
                                   ("pc.pak", new_pc_pak, set(new_pc_files))):
        zf = zipfile.ZipFile(io.BytesIO(blob))
        bad = zf.testzip()
        got = {i.filename for i in zf.infolist() if not i.is_dir()}
        if bad:
            problems.append(f"{pak_name}: testzip failed at {bad}")
        if got != expect:
            problems.append(f"{pak_name}: built file set mismatch. extra={sorted(got-expect)} missing={sorted(expect-got)}")

    # --- report -------------------------------------------------------------
    def pak_stats(zf):
        infos = [i for i in zf.infolist() if not i.is_dir()]
        return len(infos), sum(i.compress_size for i in infos), sum(i.file_size for i in infos)

    zf_old_main = zipfile.ZipFile(io.BytesIO(pak_data["zil130g.pak"]))
    zf_new_main = zipfile.ZipFile(io.BytesIO(new_main_pak))
    zf_new_pc = zipfile.ZipFile(io.BytesIO(new_pc_pak))
    import os
    lines.append("## Resulting sizes")
    lines.append("")
    lines.append("| Pak | Files before | Files after | Size before | Size after |")
    lines.append("|---|---:|---:|---:|---:|")
    for label, before_blob, after_zf in (
        ("zil130g.pak", pak_data["zil130g.pak"], zf_new_main),
        ("pc.pak", pak_data["pc.pak"], zf_new_pc),
    ):
        zf_before = zipfile.ZipFile(io.BytesIO(before_blob))
        nb, cb, _ = pak_stats(zf_before)
        na, ca, _ = pak_stats(after_zf)
        lines.append(f"| `{label}` | {nb} | {na} | {fmt(cb)} | {fmt(ca)} |")
    lines.append(f"| xbox_one.pak / playstation_4.pak | "
                 f"{fmt(len(pak_data.get('xbox_one.pak', b'')))} / {fmt(len(pak_data.get('playstation_4.pak', b'')))} | 0 | - | 0 (dropped) |")
    lines.append("")
    lines.append(f"Outer zip: `{out_zip}` = **{fmt(os.path.getsize(out_zip))}** "
                 f"(source was {fmt(os.path.getsize(src_zip))})")
    lines.append("")
    lines.append("## Kept ZIL-131 (z4327) content in zil130g.pak")
    lines.append("")
    for fn in sorted(new_main):
        lines.append(f"- `{fn}` ({fmt(len(new_main[fn]))})")
    lines.append("")
    lines.append("## Unresolved Mesh= references (assumed base-game meshes)")
    lines.append("")
    if unresolved_mesh_refs:
        for fn, refs in sorted(unresolved_mesh_refs.items()):
            for r in refs:
                lines.append(f"- `{fn}` -> `{r}`")
    else:
        lines.append("- (none)")
    lines.append("")
    lines.append(f"## Kept sounds ({len(keep_sounds)})")
    lines.append("")
    for fn in sorted(keep_sounds):
        lines.append(f"- `{fn.replace(chr(92), '/')}` ({fmt(len(pc_files[fn]))})")
    lines.append("")
    dropped_sounds = sorted(fn for fn in pc_files if fn.lower().startswith("sounds/") and fn not in keep_sounds)
    lines.append(f"Dropped sounds ({len(dropped_sounds)}):")
    lines.append("")
    for fn in dropped_sounds:
        lines.append(f"- `{fn.replace(chr(92), '/')}` ({fmt(len(pc_files[fn]))})")
    lines.append("")
    lines.append(f"## Kept textures ({len(keep_tex_paths)} of {len(tex_paths)})")
    lines.append("")
    for fn in keep_tex_paths:
        lines.append(f"- `{fn}` ({fmt(len(pc_files[fn]))})")
    lines.append("")
    lines.append(f"## Dropped textures ({len(tex_paths) - len(keep_tex_paths)})")
    lines.append("")
    for fn in sorted(set(tex_paths) - set(keep_tex_paths)):
        lines.append(f"- `{fn}` ({fmt(len(pc_files[fn]))})")
    lines.append("")
    lines.append("## Texture references found per kept mesh/XML")
    lines.append("")
    for src, matched in ref_log:
        lines.append(f"- `{src}` -> {', '.join(matched)}")
    lines.append("")
    lines.append("## Problems")
    lines.append("")
    if problems:
        for p in problems:
            lines.append(f"- ! {p}")
    else:
        lines.append("- None. All internal checks passed.")
    lines.append("")

    with open(report_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"Wrote {out_zip} ({fmt(os.path.getsize(out_zip))}) and {report_path}")
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print(" -", p)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
