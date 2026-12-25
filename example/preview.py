"""Render actual PDF regions from Wolfendale et al. v1 and the bilingual edition."""
import argparse
import hashlib
from pathlib import Path

import pymupdf as pdf

HERE = Path(__file__).resolve().parent
V1 = "8930249ef6173aff6a58d1371b08e667616707d21a4bdc01fc6417ce0e3b1d1e"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path, help="arXiv:2611.34729v1 PDF")
    args = parser.parse_args()
    if hashlib.sha256(args.original.read_bytes()).hexdigest() != V1:
        raise SystemExit("Check the PDF version and crop coordinates first.")
    ink = (0.10, 0.19, 0.27)
    teal = (0, 0.41, 0.38)
    muted = (0.30, 0.39, 0.46)
    with pdf.open(args.original) as src, pdf.open(HERE / "edition.pdf") as dst, pdf.open() as board:
        page = board.new_page(width=820, height=342)
        page.draw_rect((0, 0, 293, 342), color=None, fill=(0.957, 0.967, 0.978))
        page.draw_rect((293, 0, 820, 342), color=None, fill=(0.92, 0.967, 0.957))
        for x, title, color in [(14, "INPUT   /   PDF", ink), (307, "OUTPUT   /   EN + 中文", teal)]:
            page.insert_text((x, 25), title.split("中文")[0], fontsize=12, fontname="hebo", color=color)
            if "中文" in title:
                page.insert_text((x+105, 25), "中文", fontname="china-s", fontsize=12, color=color)
        page.insert_text((697, 25), "PAPER DEEP READING", fontsize=9, color=teal, fontname="hebo")
        for box, doc, n, clip in [
            ((14, 37, 279, 312), src, 8, (49, 419, 304, 658)),
            ((307, 37, 806, 312), dst, 0, (51, 122, 545, 388)),
        ]:
            page.draw_rect(box, color=None, fill=(1, 1, 1))
            page.show_pdf_page(pdf.Rect(box), doc, n, clip=pdf.Rect(clip))
        page.insert_text((14, 331), "Wolfendale et al.  /  arXiv:2611.34729v1  /  p. 9", fontsize=9, color=muted)
        page.insert_text((307, 331), "Eqs. (8) and (9)   /   Translated and retypeset   /   CC BY 4.0", fontsize=9, color=teal)
        page.get_pixmap(dpi=180).save(str(HERE / "preview.png"))
        dst[0].get_pixmap(dpi=168).save(str(HERE / "page.png"))


if __name__ == "__main__":
    main()
