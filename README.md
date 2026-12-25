# Paper Deep Reading · 论文精读

**用 Codex 精读英文论文。左栏原文，右栏译文，公式只排一次，难点就地解释。**

Turn a research paper into a side-by-side English–Chinese reading edition with Codex. Keep the figures, follow the math, and check each paragraph against the original.

[**查看样张 · Open PDF**](example/edition.pdf)　·　[排版源文件 · Source](example/book.json)　·　[安装 · Install](#install)　·　[MIT](LICENSE)

[![同一段论文，左侧是原始 PDF，右侧是英中逐段对照。Original PDF and bilingual output for equations 8 and 9.](example/preview.png)](example/edition.pdf)

*左侧是[原论文第 9 页](https://arxiv.org/pdf/2611.34729v1#page=9)的节选，右侧是[同一段的英中对照版](example/page.png)。*<br>
*The original PDF is on the left. The same passage appears in English and Chinese on the right.*

## 从一篇论文开始 · Try it

**有标题就能开始检索。** 也可以给 DOI、链接、arXiv 编号、PDF 或 TeX 源码。Codex 核对论文和版本。找不到可访问的全文时，再补充 PDF 即可。<br>
A title is enough to start a search. A DOI, URL, arXiv ID, PDF or TeX source also works. Codex checks the version and may ask for a PDF if the full text is unavailable.

> $paper-deep-reading 把这篇论文排成英中逐段对照 PDF，保留图表和公式编号。请在旁注里标出哪些参数是实测的，哪些是拟合的。

> $paper-deep-reading Make a bilingual English–Chinese edition of this paper. Keep the figures and equation numbers. In the notes, distinguish measured values from fitted parameters.

| 输入与输出 | What you get |
| --- | --- |
| 有同版 arXiv 或作者源码时复用原图和公式。只有 PDF 时，按页恢复阅读顺序，核对数学符号。 | Reuse matching TeX and figures, or reconstruct reading order and check equations against the PDF. |
| 原文和译文逐段对齐，作者注、脚注和图注也有对照。仅在必要时另加中文译者注。 | Check each translation against the original, including author notes, footnotes and captions. Separate Chinese translator’s notes appear only where needed. |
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

[MIT · Skill](LICENSE) · [CC BY 4.0 · Example](https://creativecommons.org/licenses/by/4.0/). Sample excerpt from R. G. Wolfendale et al., [*Observation of a Förster Resonance in a Heated Rydberg Atom Ensemble*](https://arxiv.org/abs/2611.34729v1), p. 9. Cropped, translated, retypeset and annotated. [Credits](example/NOTICE.md)

---

如果它帮你读懂了一篇论文，欢迎点个 **Star**。<br>
If this helped you work through a paper, a **Star** helps other readers find it.
