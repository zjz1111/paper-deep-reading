"""Prepare local paper evidence without executing paper content."""
import argparse, hashlib, json, re, tarfile, shutil, urllib.request
from pathlib import Path, PurePosixPath


def unpack(f, root):
    total = 0
    root.mkdir()
    with tarfile.open(f, "r:*") as tf:
        for i, m in enumerate(tf):
            if m.isdir():
                continue
            p = PurePosixPath(m.name)
            total += m.size
            if (
                not m.isfile()
                or p.is_absolute()
                or ".." in p.parts
                or "\\" in m.name
                or ":" in m.name
                or total > 512 * 1024**2
                or i > 5000
                or not p.parts
            ):
                raise ValueError("Inspect archive entry: " + m.name)
            dest = root.joinpath(*p.parts)
            if any(
                re.fullmatch(r"(?i)(con|prn|aux|nul|com\d|lpt\d)(\..*)?", s)
                or s.endswith((" ", "."))
                for s in p.parts
            ):
                raise ValueError(m.name)
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open("xb") as dst:
                shutil.copyfileobj(tf.extractfile(m), dst)


def source(f, out):
    if f.suffix.lower() == ".tex":
        files = [f]
    else:
        unpack(f, out / "source")
        files = sorted((out / "source").rglob("*.tex"))
    if not files:
        raise ValueError("No .tex file found")
    with (out / "lines.txt").open("w", encoding="utf8") as w:
        for p in files:
            w.write("\n### " + str(p) + "\n")
            for n, s in enumerate(
                p.read_text(encoding="utf-8-sig", errors="replace").splitlines(), 1
            ):
                if s.strip():
                    w.write(f"{n:05}  {s}\n")


def extract_pdf(f, out, a):
    import pymupdf as pdf

    with pdf.open(f) as doc:
        if doc.needs_pass:
            raise ValueError("Supply an unlocked PDF.")
        for n in a.pages or range(1, len(doc) + 1):
            if not 1 <= n <= len(doc):
                raise ValueError(n)
            p = doc[n - 1]
            if p.rotation:
                p.remove_rotation()
            clip = p.rect if not a.clip else pdf.Rect(a.clip) & p.rect
            if clip.is_empty:
                raise ValueError("Empty clip")
            stem = out / f"p{n:03d}"
            p.get_pixmap(clip=clip, dpi=a.dpi, alpha=False).save(str(stem) + ".png")
            if a.figure:
                with pdf.open() as img:
                    img.new_page(width=clip.width, height=clip.height).show_pdf_page(
                        pdf.Rect(0, 0, clip.width, clip.height), doc, n - 1, clip=clip
                    )
                    img.save(str(stem) + ".pdf", garbage=4, deflate=True)
            blocks = []
            for b in p.get_text("dict", clip=clip, flags=0)["blocks"]:
                if "lines" not in b:
                    continue
                box = b["bbox"]
                col = (
                    "main"
                    if a.split is None
                    else "left"
                    if box[2] <= a.split
                    else "right"
                    if box[0] >= a.split
                    else "across"
                )
                lines = [
                    dict(
                        box=[round(x, 2) for x in l["bbox"]],
                        text="".join(s["text"] for s in l["spans"]),
                    )
                    for l in b["lines"]
                ]
                blocks.append(
                    dict(
                        id=f'p{n:03d}b{b["number"]:03d}',
                        column=col,
                        box=box,
                        lines=lines,
                    )
                )
            blocks.sort(key=lambda b: (b["column"], b["box"][1], b["box"][0]))
            chars = sum(len(l["text"].strip()) for b in blocks for l in b["lines"])
            obj = dict(
                page=n,
                clip=list(clip),
                chars=chars,
                visual_review=chars < 80,
                blocks=blocks,
            )
            stem.with_suffix(".json").write_text(
                json.dumps(obj, ensure_ascii=False, indent=1), encoding="utf8"
            )
            with stem.with_suffix(".txt").open("w", encoding="utf8") as w:
                for b in blocks:
                    w.write(
                        "\n"
                        + b["id"]
                        + " "
                        + b["column"]
                        + " "
                        + str([round(x) for x in b["box"]])
                        + "\n"
                    )
                    w.writelines(l["text"] + "\n" for l in b["lines"])
            print(n, chars, "inspect scan or figure" if chars < 80 else "", tuple(clip))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input", help="PDF, main.tex, tar archive, or arXiv:YYMM.NNNNNvN")
    ap.add_argument("out", type=Path, help="New evidence directory")
    ap.add_argument("--pages", nargs="+", type=int)
    ap.add_argument("--dpi", default=150, type=int)
    ap.add_argument(
        "--split",
        type=float,
        help="gutter x in points; across blocks need manual placement",
    )
    ap.add_argument("--clip", type=float, nargs=4, metavar=("X0", "Y0", "X1", "Y1"))
    ap.add_argument(
        "--figure", action="store_true", help="also save clipped PDF for inclusion"
    )
    a = ap.parse_args()
    out = a.out
    out.mkdir(parents=True, exist_ok=False)
    if re.fullmatch(r"arXiv:\d{4}\.\d{4,5}v[1-9]\d*", a.input):
        key = a.input[6:]
        f = out / (key + ".tar.gz")
        with urllib.request.urlopen(
            "https://arxiv.org/src/" + key, timeout=60
        ) as r, f.open("xb") as w:
            while chunk := r.read(1024**2):
                if w.tell() + len(chunk) > 200 * 1024**2:
                    raise ValueError("Large source bundle")
                w.write(chunk)
    else:
        f = Path(a.input)
    with f.open("rb") as r:
        sha = hashlib.sha256()
        while buf := r.read(1024**2):
            sha.update(buf)
    (out / "input.txt").write_text(
        a.input + "\n" + sha.hexdigest() + "\n", encoding="utf8"
    )
    if f.suffix.lower() == ".pdf":
        extract_pdf(f, out, a)
    else:
        source(f, out)


if __name__ == "__main__":
    main()
