#!/usr/bin/env python3
"""Analyse a SnowRunner modpack .zip and write a Markdown report.

Usage:
    python3 tools/analyze_modpack.py <modpack.zip> <report.md>

The report contains: top-level grouping (file counts and compressed /
uncompressed sizes), extension statistics, largest files, every path that
mentions "zil", truck/class definition files, nested archives, and the
contents of shallow/small text configs (mod.xml and friends).
"""
import sys
import zipfile
from collections import Counter, defaultdict


def fmt(n: int) -> str:
    for unit in ("B", "KiB", "MiB", "GiB"):
        if abs(n) < 1024 or unit == "GiB":
            return f"{n:,.0f} {unit}" if unit == "B" else f"{n:,.1f} {unit}"
        n /= 1024
    return f"{n:,.1f} GiB"


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    zip_path, out_path = sys.argv[1], sys.argv[2]

    with zipfile.ZipFile(zip_path) as zf:
        infos = [i for i in zf.infolist() if not i.is_dir()]
        total_c = sum(i.compress_size for i in infos)
        total_u = sum(i.file_size for i in infos)

        lines = []
        lines.append(f"# Modpack analysis: `{zip_path}`")
        lines.append("")
        lines.append(f"- Files: **{len(infos)}**")
        lines.append(f"- Compressed size inside zip: **{fmt(total_c)}**")
        lines.append(f"- Uncompressed size: **{fmt(total_u)}**")
        lines.append("")

        # ---- grouping by first and second path component ----
        def group_stats(depth):
            groups = defaultdict(lambda: [0, 0, 0])  # count, comp, uncomp
            for i in infos:
                parts = i.filename.split("/")
                key = "/".join(parts[:depth]) if len(parts) > 1 else "(root)"
                g = groups[key]
                g[0] += 1
                g[1] += i.compress_size
                g[2] += i.file_size
            return sorted(groups.items(), key=lambda kv: -kv[1][2])

        for depth, title in ((1, "Top-level folders"), (2, "Second-level folders")):
            lines.append(f"## {title}")
            lines.append("")
            lines.append("| Path | Files | Compressed | Uncompressed | Share |")
            lines.append("|---|---:|---:|---:|---:|")
            for key, (cnt, comp, uncomp) in group_stats(depth):
                share = (100.0 * uncomp / total_u) if total_u else 0.0
                lines.append(
                    f"| `{key}` | {cnt} | {fmt(comp)} | {fmt(uncomp)} | {share:.1f}% |"
                )
            lines.append("")

        # ---- extensions ----
        exts = Counter()
        ext_size = Counter()
        for i in infos:
            ext = i.filename.rsplit(".", 1)[-1].lower() if "." in i.filename.rsplit("/", 1)[-1] else "(none)"
            exts[ext] += 1
            ext_size[ext] += i.file_size
        lines.append("## Extensions (by uncompressed size)")
        lines.append("")
        lines.append("| Ext | Files | Uncompressed |")
        lines.append("|---|---:|---:|")
        for ext, size in ext_size.most_common(40):
            lines.append(f"| `.{ext}` | {exts[ext]} | {fmt(size)} |")
        lines.append("")

        # ---- largest files ----
        lines.append("## Largest 60 files (uncompressed)")
        lines.append("")
        lines.append("| Size | Compressed | Path |")
        lines.append("|---:|---:|---|")
        for i in sorted(infos, key=lambda x: -x.file_size)[:60]:
            lines.append(f"| {fmt(i.file_size)} | {fmt(i.compress_size)} | `{i.filename}` |")
        lines.append("")

        # ---- nested archives ----
        nested = [i for i in infos if i.filename.lower().endswith((".zip", ".pak", ".jar", ".7z"))]
        lines.append(f"## Nested archives (.zip/.pak/.jar/.7z): {len(nested)}")
        lines.append("")
        for i in sorted(nested, key=lambda x: -x.file_size):
            lines.append(f"- `{i.filename}` — {fmt(i.file_size)} (compressed {fmt(i.compress_size)})")
        lines.append("")

        # ---- anything mentioning zil ----
        zil = [i for i in infos if "zil" in i.filename.lower()]
        lines.append(f"## Paths mentioning 'zil': {len(zil)} files, {fmt(sum(i.file_size for i in zil))} uncompressed")
        lines.append("")
        zil_groups = group_stats(0)  # placeholder to keep linters quiet
        by_top = defaultdict(lambda: [0, 0])
        for i in zil:
            top = i.filename.split("/")[0]
            by_top[top][0] += 1
            by_top[top][1] += i.file_size
        for key, (cnt, size) in sorted(by_top.items(), key=lambda kv: -kv[1][1]):
            lines.append(f"- `{key}` — {cnt} files, {fmt(size)}")
        lines.append("")
        lines.append("<details><summary>All zil paths</summary>")
        lines.append("")
        for i in zil:
            lines.append(f"- `{i.filename}` ({fmt(i.file_size)})")
        lines.append("")
        lines.append("</details>")
        lines.append("")

        # ---- truck / class definition candidates ----
        cand = [
            i for i in infos
            if i.filename.lower().endswith(".xml")
            and any(k in i.filename.lower() for k in ("truck", "classes/", "class"))
        ]
        lines.append(f"## Truck/class XML candidates: {len(cand)}")
        lines.append("")
        for i in cand:
            lines.append(f"- `{i.filename}` ({fmt(i.file_size)})")
        lines.append("")

        # ---- shallow / interesting text files ----
        lines.append("## Small text configs (contents)")
        lines.append("")
        interesting = []
        for i in infos:
            low = i.filename.lower()
            parts = low.split("/")
            ext = low.rsplit(".", 1)[-1] if "." in parts[-1] else ""
            if ext not in ("xml", "json", "txt", "cfg", "ini"):
                continue
            if i.file_size > 512 * 1024:
                continue
            shallow = len(parts) <= 4
            named = any(k in parts[-1] for k in ("mod", "config", "list", "registry", "manifest"))
            if shallow or named:
                interesting.append(i)
        lines.append(f"({len(interesting)} files shown, each truncated to 3000 chars)")
        lines.append("")
        for i in interesting[:120]:
            lines.append(f"### `{i.filename}` ({fmt(i.file_size)})")
            lines.append("")
            lines.append("```")
            try:
                text = zf.read(i).decode("utf-8", errors="replace")
            except Exception as exc:  # noqa: BLE001
                text = f"<could not read: {exc}>"
            lines.append(text[:3000])
            lines.append("```")
            lines.append("")

        # ---- full listing ----
        lines.append("## Full file listing")
        lines.append("")
        lines.append("<details><summary>All files</summary>")
        lines.append("")
        for i in sorted(infos, key=lambda x: x.filename):
            lines.append(f"- `{i.filename}` ({fmt(i.file_size)})")
        lines.append("")
        lines.append("</details>")
        lines.append("")

    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
    print(f"Wrote {out_path} ({len(infos)} files analysed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
