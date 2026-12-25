# Example · 示例出处

[Observation of a Förster Resonance in a Heated Rydberg Atom Ensemble](https://arxiv.org/abs/2611.34729v1) (2026), Supplement D, [p. 9](https://arxiv.org/pdf/2611.34729v1#page=9), Eqs. (8)–(11) and surrounding paragraphs.

Richard G. Wolfendale, Philipp L. Köhler, Karen Wadenpfuhl, Robert L. Mellor, Jake Hulse, Kevin J. Weatherill, Aaron Reinhard and C. Stuart Adams.

The source excerpt is licensed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). The excerpt, bilingual adaptation, sample PDF and screenshots in this directory are provided under CC BY 4.0. The repository’s MIT license covers the skill and code. Translation and commentary are the responsibility of this project.

The left panel of `preview.png` crops the original PDF. The right panel shows the same passage from the retypeset bilingual edition. The example joins material across two columns, restores line breaks and equations, adds a heading and Chinese translation, and includes a translator’s note on the qualification after Eq. (11). The note and the Chinese text were added for this edition.

左侧为原文截图，右侧为英中对照 PDF 的同一段。样张从 PDF 恢复跨栏段落和公式，保留原编号，另加中英文导读标题、中文译文及译者注。节选及改编采用 CC BY 4.0，技能代码采用 MIT 许可。

## Reproduce the comparison · 复现对比图

Download the linked v1 PDF as `2611.34729v1.pdf`. Run these commands in the repository root. The optional third command checks the input hash and renders the two PDF regions used in the README.

```sh
python scripts/ingest.py 2611.34729v1.pdf evidence --pages 9 --split 306
python scripts/build.py example/book.json --preview
python example/preview.py 2611.34729v1.pdf
```

The first command prepares page images and text blocks. The second uses the reviewed transcription and translation already stored in `book.json`. For a different paper, ask Codex to prepare new bilingual content and use its own page coordinates.
