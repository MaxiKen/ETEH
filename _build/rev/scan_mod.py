"""List every text occurrence of a module number (default 1.7 and 1.8) in the pack files, with context.

    python3 _build/rev/scan_mod.py [--summary] [file ...]
"""
import html
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAT = re.compile(r"(?<![\d.,₦$])1\.[78](?![\d%])")


def texts(p):
    """Yield (part, text) for a pack file."""
    suf = p.suffix.lower()
    if suf in (".xlsx", ".pptx", ".docx"):
        z = zipfile.ZipFile(p)
        for n in z.namelist():
            if n.endswith(".xml") or n.endswith(".rels"):
                x = z.read(n).decode("utf-8", "replace")
                yield n, html.unescape(x)
    elif suf in (".md", ".txt", ".csv", ".json", ".html", ".sql"):
        yield "", p.read_text("utf-8", "replace")
    elif suf == ".pdf":
        try:
            import fitz
            d = fitz.open(p)
            for i, pg in enumerate(d):
                yield f"page{i + 1}", pg.get_text()
        except Exception as e:  # noqa: BLE001
            yield "ERR", str(e)


def main(args):
    summ = "--summary" in args
    files = [Path(a).resolve() for a in args if not a.startswith("--")] or sorted((ROOT / "ETEH_Bootcamp_Pack").rglob("*"))
    tot = Counter()
    for p in files:
        if not p.is_file():
            continue
        for part, t in texts(p):
            hits = [m for m in PAT.finditer(t)]
            if not hits:
                continue
            tot[(str(p.relative_to(ROOT)), part)] += len(hits)
            if not summ:
                for m in hits[:400]:
                    s = t[max(0, m.start() - 50):m.end() + 40].replace("\n", " ")
                    print(f"{p.name}:{part}: …{s}…")
    for k, v in sorted(tot.items()):
        print(v, k[0], k[1])


if __name__ == "__main__":
    main(sys.argv[1:])
