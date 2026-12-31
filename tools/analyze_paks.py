#!/usr/bin/env python3
"""Analyse the .pak files inside a SnowRunner modpack zip.

Usage:
    python3 tools/analyze_paks.py <modpack.zip> <report.md>

SnowRunner .pak files are (usually) ZIP archives under a .pak name, so we
try ZipFile first and fall back to reporting magic bytes + printable
path-like strings.  For each pak we report folder groupings, extensions,
largest files, every 'zil' path, truck-class XML candidates, the contents
of small text files, and a full listing.  Finally we compare the file
sets of the different paks (common / unique to each).
"""
import io
import re
import sys
import zipfile
from collections import Counter, defaultdict


MODE = "full"


def fmt(n: int) -> str:
    for unit in ("B", "KiB", "MiB", "GiB"):
        if abs(n) < 1024 or unit == "GiB":
            return f"{n:,.0f} {unit}" if unit == "B" else f"{n:,.1f} {unit}"
        n /= 1024
    return f"{n:,.1f} GiB"


def group_table(lines, infos, depth, title, limit=250):
    groups = defaultdict(lambda: [0, 0, 0])
    for i in infos:
        parts = i.filename.split("/")
        key = "/".join(parts[:depth]) if len(parts) > 1 else "(root)"
        g = groups[key]
        g[0] += 1
        g[1] += i.compress_size
        g[2] += i.file_size
    total_u = sum(v[2] for v in groups.values()) or 1
    lines.append(f"### {title}")
    lines.append("")
    lines.append("| Path | Files | Compressed | Uncompressed | Share |")
    lines.append("|---|---:|---:|---:|---:|")
    for key, (cnt, comp, uncomp) in sorted(groups.items(), key=lambda kv: -kv[1][2])[:limit]:
        lines.append(f"| `{key}` | {cnt} | {fmt(comp)} | {fmt(uncomp)} | {100.0*uncomp/total_u:.1f}% |")
    lines.append("")


def analyse_pak(name, data, lines, text_budget):
    lines.append(f"## Pak: `{name}` ({fmt(len(data))})")
    lines.append("")
    magic = data[:32]
    lines.append(f"- Magic (first 32 bytes): `{magic.hex()}`  ascii: `{magic!r}`")
    lines.append("")

    try:
        zf = zipfile.ZipFile(io.BytesIO(data))
        infos = [i for i in zf.infolist() if not i.is_dir()]
        bad = zf.testzip()
        lines.append(f"- Parses as ZIP: **yes**, {len(infos)} files, testzip -> {bad!r}")
        lines.append("")
    except Exception as exc:  # noqa: BLE001
        lines.append(f"- Parses as ZIP: **no** ({exc})")
        lines.append("")
        # Fallback: printable strings that look like paths
        strs = re.findall(rb"[ -~]{4,}", data)
        paths = [s.decode() for s in strs if b"/" in s and any(s.endswith(e) for e in (b".xml", b".dds", b".meshbin", b".bin", b".json"))]
        lines.append(f"- Path-like strings found: {len(paths)} (showing first 200)")
        lines.append("")
        lines.append("```")
        lines.extend(paths[:200])
        lines.append("```")
        lines.append("")
        return {}, None

    group_table(lines, infos, 1, "Top-level folders")
    group_table(lines, infos, 2, "Second-level folders")
    group_table(lines, infos, 3, "Third-level folders")

    # extensions
    exts = Counter(); ext_size = Counter()
    for i in infos:
        base = i.filename.rsplit("/", 1)[-1]
        ext = base.rsplit(".", 1)[-1].lower() if "." in base else "(none)"
        exts[ext] += 1; ext_size[ext] += i.file_size
    lines.append("### Extensions (by uncompressed size)")
    lines.append("")
    lines.append("| Ext | Files | Uncompressed |")
    lines.append("|---|---:|---:|")
    for ext, size in ext_size.most_common(40):
        lines.append(f"| `.{ext}` | {exts[ext]} | {fmt(size)} |")
    lines.append("")

    # distinct path components that look like truck ids (contain 'zil' or known makes)
    comps = Counter()
    for i in infos:
        for c in i.filename.split("/"):
            if "zil" in c.lower():
                comps[c] += 1
    lines.append("### Distinct path components containing 'zil'")
    lines.append("")
    if comps:
        for c, cnt in comps.most_common():
            size = sum(i.file_size for i in infos if c in i.filename.split("/"))
            lines.append(f"- `{c}` — used in {cnt} paths, {fmt(size)} uncompressed")
    else:
        lines.append("- (none)")
    lines.append("")

    # largest files
    lines.append("### Largest 40 files")
    lines.append("")
    lines.append("| Size | Compressed | Path |")
    lines.append("|---:|---:|---|")
    for i in sorted(infos, key=lambda x: -x.file_size)[:40]:
        lines.append(f"| {fmt(i.file_size)} | {fmt(i.compress_size)} | `{i.filename}` |")
    lines.append("")

    # truck/class XML candidates
    cand = [i for i in infos if i.filename.lower().endswith(".xml")
            and any(k in i.filename.lower() for k in ("truck", "classes/", "class"))]
    lines.append(f"### Truck/class XML candidates: {len(cand)}")
    lines.append("")
    for i in cand:
        lines.append(f"- `{i.filename}` ({fmt(i.file_size)})")
    lines.append("")

    if MODE == "summary":
        filemap = {i.filename: i.file_size for i in infos}
        return filemap, zf

    # small text contents (shared budget across paks)
    lines.append("### Small text files (contents, truncated)")
    lines.append("")
    shown = 0
    for i in sorted(infos, key=lambda x: x.filename):
        low = i.filename.lower()
        ext = low.rsplit(".", 1)[-1] if "." in low.rsplit("/", 1)[-1] else ""
        if ext not in ("xml", "json", "txt", "cfg", "ini"):
            continue
        if i.file_size > 300 * 1024:
            continue
        if text_budget[0] <= 0:
            lines.append("(report text budget exhausted)")
            break
        try:
            text = zf.read(i).decode("utf-8", errors="replace")
        except Exception as exc:  # noqa: BLE001
            text = f"<could not read: {exc}>"
        take = min(4000, text_budget[0])
        text_budget[0] -= take
        shown += 1
        lines.append(f"#### `{i.filename}` ({fmt(i.file_size)})")
        lines.append("")
        lines.append("```")
        lines.append(text[:take])
        lines.append("```")
        lines.append("")
    lines.append(f"(shown {shown} text files)")
    lines.append("")

    # full listing
    lines.append("### Full listing")
    lines.append("")
    lines.append("<details><summary>All files</summary>")
    lines.append("")
    for i in sorted(infos, key=lambda x: x.filename):
        lines.append(f"- `{i.filename}` ({fmt(i.file_size)})")
    lines.append("")
    lines.append("</details>")
    lines.append("")

    filemap = {i.filename: i.file_size for i in infos}
    return filemap, zf


def main() -> int:
    global MODE
    if len(sys.argv) not in (3, 4):
        print(__doc__)
        return 2
    if len(sys.argv) == 4:
        MODE = sys.argv[3]
    zip_path, out_path = sys.argv[1], sys.argv[2]
    lines = [f"# Pak analysis: `{zip_path}`", ""]
    pak_maps = {}

    with zipfile.ZipFile(zip_path) as outer:
        entries = [i for i in outer.infolist() if not i.is_dir()]
        lines.append(f"Outer zip entries: {[i.filename for i in entries]}")
        lines.append("")
        text_budget = [800_000]  # chars of text-file contents in the report
        for entry in entries:
            data = outer.read(entry)
            fmap, _ = analyse_pak(entry.filename, data, lines, text_budget)
            pak_maps[entry.filename] = fmap

    # ---- compare pak file sets ----
    lines.append("## Pak file-set comparison")
    lines.append("")
    names = list(pak_maps)
    if len(names) >= 2:
        common = set.intersection(*[set(m) for m in pak_maps.values()]) if all(pak_maps.values()) else set()
        lines.append(f"- Files common to ALL paks: {len(common)}")
        for n in names:
            uniq = set(pak_maps[n]) - set().union(*[set(pak_maps[o]) for o in names if o != n]) if pak_maps[n] else set()
            lines.append(f"- `{n}`: {len(pak_maps[n])} files, {len(uniq)} unique to this pak "
                         f"({fmt(sum(pak_maps[n][f] for f in uniq))} uncompressed)")
        # pairwise overlap for the main pairings
        for a in names:
            for b in names:
                if a < b and pak_maps[a] and pak_maps[b]:
                    inter = set(pak_maps[a]) & set(pak_maps[b])
                    lines.append(f"- Overlap `{a}` ∩ `{b}`: {len(inter)} files")
        lines.append("")
        if common:
            lines.append("<details><summary>Common files</summary>")
            lines.append("")
            for f in sorted(common):
                lines.append(f"- `{f}`")
            lines.append("")
            lines.append("</details>")
            lines.append("")

    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"Wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
