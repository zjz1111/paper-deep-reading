# Paper Deep Reading · 论文精读

**用 Codex 精读英文论文。左栏原文，右栏译文，公式只排一次，难点就地解释。**

Turn a PDF or arXiv paper into a side-by-side English–Chinese reading edition with Codex. Keep the figures, follow the math, and check each paragraph against the original.

[**查看样张 · Open PDF**](example/edition.pdf)　·　[排版源文件 · Source](example/book.json)　·　[安装 · Install](#install)　·　[MIT](LICENSE)

[![Actual LaTeX output with English and Chinese paragraphs, a numbered equation, two resonance curves and a reading note / 英中逐段对照、编号公式、共振曲线和译者注](example/preview.png)](example/edition.pdf)

*为什么半高线在 0.6？这张截图来自仓库里的可复编样张。*<br>
*Why is half height at 0.6? The green note in this compiled example shows the calculation.*

## 从一篇论文开始 · Try it

在 Codex 中附上论文，或给出带版本号的 arXiv 编号。<br>
Attach a PDF or give Codex a versioned arXiv ID.

> $paper-deep-reading 把这篇论文排成英中逐段对照 PDF，保留图表和公式编号。请在旁注里标出哪些参数是实测的，哪些是拟合的。

> $paper-deep-reading Make a bilingual English–Chinese edition of this paper. Keep the figures and equation numbers. In the notes, distinguish measured values from fitted parameters.

| 输入与输出 | What you get |
| --- | --- |
| 有作者源码时复用原图和公式，仅有 PDF 时按页核对双栏顺序和数学符号。 | Reuse the authors’ TeX or reconstruct the reading order and equations from the PDF. |
| 原文、译文逐段对齐，研究问题写进独立的注解框。 | Compare each paragraph with its translation. Research notes stay visibly separate. |
| 导出带书签的可搜索 PDF、可编辑 LaTeX 和逐页预览。 | Get a searchable PDF with bookmarks, editable LaTeX and page previews. |

## Install

```sh
git clone https://github.com/zjz1111/paper-deep-reading.git "$HOME/.codex/skills/paper-deep-reading"
cd "$HOME/.codex/skills/paper-deep-reading"
python -m pip install -r requirements.txt
```

需要 Python 3.10+ 和 [Tectonic](https://tectonic-typesetting.github.io/)，安装后在 Codex 新会话调用。<br>
Use Python 3.10+ and [Tectonic](https://tectonic-typesetting.github.io/) on your PATH. Start a new Codex session after installation.

**本地试排 · Rebuild the sample**

```sh
python scripts/build.py example/book.json --preview
```

默认字体为 Windows 的 `STSONG.TTF` 和 `simhei.ttf`。其他系统请在 [模板](assets/layout.tex) 中替换字体文件名，并用 `--fonts` 指向字体目录。<br>
The template defaults to Windows fonts. For other systems, set your CJK filenames in the [template](assets/layout.tex) and pass their directory with `--fonts`.

脚本负责提取、排版和检查。Codex 负责翻译和注解。扫描件和复杂公式请对照原页复核。只编译已审阅的输入。<br>
The scripts extract, typeset and check pages. Codex translates and annotates. Verify scans and complex math against the source. Build only reviewed inputs.

---

如果它帮你读懂了一篇论文，欢迎点个 **Star**。<br>
If this helped you work through a paper, a **Star** helps other readers find it.
