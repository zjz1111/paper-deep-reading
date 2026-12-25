"""Compose reviewed bilingual JSON as native LaTeX. Only build locally authored, inspected input."""
import argparse, json, os, re, shutil, subprocess, sys
from pathlib import Path


def render(data):
    pages = []
    ids = []
    eq = []
    figures = []
    for page in data["pages"]:
        lines = [r"\pagetitle{%s}{%s}" % (page["title"], page.get("subtitle", ""))]
        for b in page["blocks"]:
            if "id" in b:
                ids.append(b["id"])
                lines.append("% " + str(b["id"]) + " " + b.get("source", ""))
            if "label" in b:
                lines.append(r"\tagline{%s}{%s}" % (b["label"], b.get("loc", "")))
            if "figure" in b:
                fig = b["figure"]
                if (
                    not re.fullmatch(r"[a-zA-Z0-9_./-]+", fig)
                    or ".." in fig
                    or fig.startswith("/")
                    or not Path(fig).is_file()
                ):
                    raise ValueError(fig)
                figures.append(fig)
                lines.append(r"\pictureblock{%s}{%s}" % (fig, b.get("width", 0.85)))
            if "en" in b or "zh" in b:
                if not b["en"].strip() or not b["zh"].strip():
                    raise ValueError(b)
                lines.append(r"\pair{%s}{%s}" % (b["en"], b["zh"]))
            if "eq" in b:
                eq.append(str(b["tag"]))
                lines.append(
                    "\\begin{equation}\n"
                    + b["eq"]
                    + r"\tag{"
                    + str(b["tag"])
                    + "}\n\\end{equation}"
                )
            if "note" in b:
                lines.append(r"\commentary{%s}{%s}" % (b.get("kind", "译者注"), b["note"]))
            if "tex" in b:
                lines.append(b["tex"])
        pages.append("\n".join(lines))
    if len(ids) != len(set(ids)) or len(eq) != len(set(eq)):
        raise ValueError("Duplicate block id or equation number")
    counts = dict(
        pages=len(pages),
        figures=len(figures),
        equations=len(eq),
        pairs=sum(p.count(r"\pair{") for p in pages),
    )
    for k, v in data.get("expect", {}).items():
        if counts[k] != v:
            raise ValueError((k, counts[k], v))
    print(counts)
    template = Path(__file__).resolve().parent.parent / "assets/layout.tex"
    return (
        template.read_text(encoding="utf8")
        .replace("@@ID@@", data["id"])
        .replace("@@HEAD@@", data["head"])
        .replace("@@PAGES@@", "\n\\clearpage\n".join(pages))
    )


def main():
    a = argparse.ArgumentParser()
    a.add_argument("json", type=Path)
    a.add_argument(
        "--fonts",
        type=Path,
        default=Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts",
    )
    a.add_argument(
        "--preview",
        action="store_true",
        help="save numbered page previews and contact sheets",
    )
    a.add_argument("--tex-only", action="store_true")
    a.add_argument("--offline", action="store_true")
    opt = a.parse_args()
    data = json.loads(opt.json.read_text(encoding="utf-8-sig"))
    os.chdir(opt.json.resolve().parent)
    src = render(data)
    Path("edition.tex").write_text(src, encoding="utf8")
    if opt.tex_only:
        return
    import pymupdf as pdf

    command = [
        "tectonic",
        "--keep-logs",
        "-Z",
        "search-path=" + str(opt.fonts.resolve()),
    ]
    if opt.offline:
        command.append("--only-cached")
    subprocess.run(command + ["edition.tex"], check=True)
    log = Path("edition.log").read_text(encoding="utf8", errors="replace")
    warnings = [
        s
        for s in log.splitlines()
        if re.search(
            r"Overfull|Missing character|undefined references|multiply defined", s
        )
    ]
    doc = pdf.open("edition.pdf")
    print("pages", len(doc), "issues", len(warnings))
    for i, p in enumerate(doc):
        spans = [
            s
            for b in p.get_text("dict", flags=0)["blocks"]
            for l in b["lines"]
            for s in l["spans"]
        ]
        print(
            i + 1,
            "bottom",
            round(max([s["bbox"][3] for s in spans if s["bbox"][1] < 766] + [0])),
            "images",
            len(p.get_image_info()),
        )
        if not p.get_text().strip():
            warnings.append("No text page " + str(i + 1))
        if abs(p.rect.width - 595) > 1 or abs(p.rect.height - 842) > 1:
            warnings.append("Page size " + str(i + 1))
        for s in spans:
            if (
                s["bbox"][0] < -1
                or s["bbox"][2] > p.rect.width + 1
                or s["bbox"][3] > p.rect.height + 1
            ):
                warnings.append("clipping " + str(i + 1))
    if opt.preview:
        root = Path("review")
        root.mkdir(exist_ok=True)
        for start in range(0, len(doc), 12):
            with pdf.open() as sheet:
                canvas = sheet.new_page(width=4 * 226, height=3 * 322)
                for i in range(start, min(start + 12, len(doc))):
                    doc[i].get_pixmap(dpi=108).save(str(root / f"p{i+1:03d}.png"))
                    x = (i % 4) * 226
                    y = ((i - start) // 4) * 322
                    canvas.show_pdf_page(pdf.Rect(x, y, x + 224, y + 305), doc, i)
                    canvas.insert_text((x + 100, y + 318), str(i + 1), fontsize=10)
                canvas.get_pixmap().save(str(root / f"sheet{1+start//12}.png"))
    if len(doc) != len(data["pages"]):
        warnings.append("Unexpected pagination")
    Path("qa.txt").write_text(
        "\n".join(warnings)
        if warnings
        else "Layout checks passed. Review page renders as well.",
        encoding="utf8",
    )
    if warnings:
        sys.exit("\n".join(warnings[:16]))
    doc.set_toc(
        [[1, p.get("bookmark", p["title"]), k + 1] for k, p in enumerate(data["pages"])]
    )
    doc.set_metadata(dict(title=data["title"], subject=data["id"]))
    doc.saveIncr()


if __name__ == "__main__":
    main()
