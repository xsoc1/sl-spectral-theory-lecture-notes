# Sturm–Liouville 谱理论与左定空间

**自伴实现、函数系完备性与多项式逼近**

BVE research / Sturm–Liouville theory

[最新版 PDF](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/latest/download/SL_Spectral_Theory_Lecture_Notes.pdf) · [历史版本](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases) · [在线阅读](https://xsoc1.github.io/math-notes/#course/SL谱理论/1)

讲义面向已学习泛函分析的读者，包含 20 章、2 篇选读专题。2026-12-23 校订本共 257 页，含 124 道习题及解答。点击题号即可在题目与解答之间往返。

## 内容

- 第 1–9 章：Sturm–Liouville 方程、振荡理论、Fourier 展开、自伴算子、Green 核、完备性、变分法与谱渐近。
- 第 10–20 章：左定空间、Krein 扩张、谱幂、多项式逼近、函数系完备性及稳定子空间。
- 选读专题：奇异端点与一般分数谱空间。
- 附录：习题参考解答；另附阅读指南与参考文献。

## 两条阅读路线

- **经典谱理论**：读第 1–9 章和[专题一](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S1%20奇异端点的选解?at=S1.6%20习题)。§S1.6 的两道题分别讨论 Bessel 方程的有限能量分支和 Legendre 零通量问题，解答见附录 A.S1。
- **左定空间与多项式逼近**：速览第 4–7 章后读第 10–20 章。[习题 13.5](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/正交多项式与Krein-Sobolev系?at=习题%2013.5)从 Krein 边界条件出发，不要求先读专题一。第 17 章以部分和检验（习题 17.5）收尾，之后可直接读第 18 章。选读专题二时，可在 [§S2.5](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S2%20一般左定理论与插值空间?at=S2.5%20习题) 练习乘法模型、插值取等、临界幂域和紧性，解答见附录 A.S2。

## 相关原始文献

[左定理论文献选录](literature/README.md)：奠基论文、算子域与经典正交多项式、Krein–Sobolev 研究、分数阶插值及已确认开放许可的原始 PDF。

## 编译

在仓库根目录运行（TeX Live 2026 / XeLaTeX）：

```bash
latexmk -xelatex SL_Spectral_Theory_Lecture_Notes.tex
python tools/pdf_text.py SL_Spectral_Theory_Lecture_Notes.pdf
```

第二条命令补全 PDF 内字体的 ToUnicode 映射，需要 Python 3、PyMuPDF、fontTools 和 TeX Live 的字符映射数据。详见脚本参数。编译完成后先检查正文、目录、交叉引用和 PDF，再提交。

## 版本发布

本仓库中的 LaTeX 文件和 PDF 随修订维护。每次正式发布：

1. 在本目录编辑源文件、编译和核对 PDF。
2. 提交源文件及对应 PDF，推送 main。
3. 在该提交上创建日期标签和 GitHub Release，并附上同名 PDF。

```bash
git add -- README.md SL_Spectral_Theory_Lecture_Notes.tex SL_Spectral_Theory_Lecture_Notes.pdf frontmatter chapters topics appendix backmatter styles figures tools
git commit -m "Revise lecture notes"
git push
gh release create YYYY-MM-DD SL_Spectral_Theory_Lecture_Notes.pdf --target main --title "YYYY-MM-DD edition" --notes "Summary of revisions"
```

个人主页使用上述最新版 PDF 链接，因此正式发布新版本后不需要修改主页或复制文件。
旧版本保留在 Releases 中。

本仓库保留讲义原署名及文献引用，不包含本地研究归档和编译中间产物。
