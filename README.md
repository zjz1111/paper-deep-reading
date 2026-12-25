# Paper Deep Reading · 论文英中精读

**译文拿不准？原句就在旁边。** 用 Codex 把英文论文排成可搜索的英中对照 PDF，逐段核对术语、条件和结论。

Read the original beside each translation. This Codex skill keeps the figures, equation numbers and author notes in a searchable English–Chinese PDF.

[原文第 9 页 · Input](https://arxiv.org/pdf/2611.34729v1#page=9)　→　[精读样张 · Output](example/edition.pdf)　·　[放大看整页 · Full page](example/page.png)　·　[安装 · Install](#install)

[![同一段论文，左侧是原始 PDF，右侧是英中逐段对照。Original PDF and bilingual output for equations 8 and 9.](example/preview.png)](example/edition.pdf)

**这次的输入 · Example prompt**

> `$paper-deep-reading` 只用附件 PDF，精读第 9 页式（8）至（11）及相关段落。逐段英中对照，保留公式编号。
>
> `$paper-deep-reading` Use only the attached PDF. Pair each paragraph around Eqs. (8)–(11) on page 9 with its Chinese translation. Keep the equation numbers.

原文从左栏末尾接到右栏顶部。试着对照式（8）下的 *probability* 和 *density*，看看译文是否保留了两者的区别。<br>
The passage continues from the bottom of the left column to the top of the right. Check the distinction between *probability* and *density* just below Eq. (8).

## 从标题开始 · Start with a title

> `$paper-deep-reading` 帮我精读《Observation of a Förster Resonance in a Heated Rydberg Atom Ensemble》，重点看作者如何计算离子数密度。
>
> `$paper-deep-reading` Find this paper by title and prepare a bilingual edition. Focus on how the authors calculate ion density.

**有标题就能开始检索。** 也可以给 DOI、链接、arXiv 编号、PDF 或 TeX 源码。Codex 核对论文和版本。找不到可访问的全文时，再补充 PDF 即可。<br>
A title is enough to start a search. A DOI, URL, arXiv ID, PDF or TeX source also works. Codex checks the version and may ask for a PDF if the full text is unavailable.

| 输入 · Input | 处理方式 · How it works |
| --- | --- |
| **同版源码 · Matching TeX** | 优先复用 arXiv 或作者提供的公式与原图，按 PDF 核对编号。<br>Reuse the authors’ equations and figures. Verify numbering against the PDF. |
| **只有 PDF · PDF only** | 按页恢复分栏和跨页顺序，放大核对公式、上下标和图注。<br>Reconstruct reading order across columns and pages. Check math and captions against page images. |

作者注、脚注和图注随原文逐段翻译。**译者注只在确有必要时出现**，用中文绿色框单独标出。整篇可以没有译者注。<br>
Author notes, footnotes and captions are bilingual. Green boxes contain Chinese translator’s notes only where essential. A paper may need none.

## Install

```sh
git clone https://github.com/zjz1111/paper-deep-reading.git "$HOME/.codex/skills/paper-deep-reading"
cd "$HOME/.codex/skills/paper-deep-reading"
python -m pip install -r requirements.txt
```

需要 Python 3.10+ 和 [Tectonic](https://tectonic-typesetting.github.io/)。在 Codex 新会话中输入 `$paper-deep-reading`。<br>
Use Python 3.10+ and Tectonic on your PATH. Invoke `$paper-deep-reading` in a new Codex session.

<details>
<summary>复编样张与字体设置 · Rebuild the sample and configure fonts</summary>

```sh
python scripts/build.py example/book.json --preview
```

Codex 负责检索、翻译与核对。上面的命令从[已校订的英中内容](example/book.json)生成可编辑 LaTeX、PDF 和页面预览。只编译审阅过的输入。<br>
Codex handles lookup, translation and review. The command builds editable LaTeX, a PDF and previews from the reviewed bilingual text. Build only trusted inputs.

默认使用 Windows 的 `STSONG.TTF` 和 `simhei.ttf`。其他系统请在[模板](assets/layout.tex)中替换为本机中文字体文件名，用 `--fonts` 指定目录。<br>
For other systems, replace the Windows font filenames in the [template](assets/layout.tex) with your CJK fonts and pass their directory with `--fonts`.

</details>

[MIT · Skill](LICENSE) · [CC BY 4.0 · Example](https://creativecommons.org/licenses/by/4.0/). Sample excerpt from R. G. Wolfendale et al., [*Observation of a Förster Resonance in a Heated Rydberg Atom Ensemble*](https://arxiv.org/abs/2611.34729v1), p. 9. Cropped, translated, retypeset and annotated. [Credits](example/NOTICE.md)

如果它帮你读准了一篇论文，欢迎点个 **Star**。<br>
If this helped you read a paper more closely, a **Star** helps others find it.
