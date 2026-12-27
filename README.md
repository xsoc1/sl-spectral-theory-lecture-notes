# Sturm–Liouville 谱理论与左定空间

**自伴实现、函数系完备性与多项式逼近**

BVE research / Sturm–Liouville theory

[最新版 PDF](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/latest/download/SL_Spectral_Theory_Lecture_Notes.pdf) · [历史版本](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases) · [在线阅读](https://xsoc1.github.io/math-notes/#course/SL谱理论/1)

讲义面向已学习泛函分析的读者，包含 20 章、2 篇选读专题。[第一版增订本 v1.1.0](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/tag/2026-12-27-v1.1.0)（2026-12-27）共 277 页，含 127 道习题及解答。点击题号即可在题目与解答之间往返。

## 内容

- 第 1–9 章：Sturm–Liouville 方程、振荡理论、Fourier 展开、自伴算子、Green 核、完备性、变分法与谱渐近。
- 第 10–20 章：左定空间、Krein 扩张、谱幂、多项式逼近、函数系完备性及稳定子空间。
- 选读专题：奇异端点与一般分数谱空间。
- 附录：习题参考解答；另附阅读指南与参考文献。

## 两条阅读路线

- **经典谱理论**：读第 1–9 章和[专题一](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S1%20奇异端点的选解?at=S1.6%20习题)。§S1.6 的两道题分别讨论 Bessel 方程的有限能量分支和 Legendre 零通量问题，解答见附录 A.S1。
- **左定空间与多项式逼近**：速览第 4–7 章后读第 10–20 章。[习题 13.5](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/正交多项式与Krein-Sobolev系?at=习题%2013.5)从 Krein 边界条件出发，不要求先读专题一。第 17 章以部分和检验（习题 17.5）收尾，之后可直接读第 18 章。选读专题二时，可在 [§S2.5](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S2%20一般左定理论与插值空间?at=S2.5%20习题) 练习乘法模型、插值取等、临界幂域和紧性，解答见附录 A.S2。

## 两种逼近算法，两个试探空间

[积分基的直接截断与正交投影](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/边界相容多项式与稳定基?at=%5Eintegrated-sharp-projections)使用同一个空间。在第二左定空间中，截断误差除以最佳误差的上确界是 $1+c^2/(8M^4)+o(M^{-4})$。若允许改选整个空间，则是另一个问题：[§20.3.1](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Esharp-width-ratio) 证明，在高出 $\delta>0$ 阶的单位球上，按目标阶选取的相容多项式空间 $W_M(s)$ 的最坏误差与同维最优宽度之比趋于 $(\pi/2)^\delta$。固定有限个连续线性约束时，按约束后的实际维数比较，极限不变。

第 18 章还给出[完整初段中删去一个固定成员的距离常数](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/边界相容多项式与稳定基?at=%5Efixed-deletion-limit)，并证明：在第二左定空间中，若每个向量所用的原成员数有统一上界，且序列满足统一 Gram 上界，那么用平方可和系数合成的函数在[开单位圆盘内解析](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/边界相容多项式与稳定基?at=%5Ethm-no-bounded-support)，保证半径 1 最佳。

## 从一道题读到三个定量结果

第 9 章在 §9.8.1–9.8.2 用单端交错与[右端相位](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值渐近与Weyl公式?at=%5Eseparated-oscillation)把振荡定理推到一般实分离条件。§9.8.3 的移动端点问题可选读。第 14 章把矩递推与[两个端点残差的直接修正](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/第二第三左定空间中的完备性?at=%5Edirect-density)并列，说明同一条稠密性结论如何分别由正交障碍与显式构造得到。

初读第 20 章可先读到 §20.6.4。§20.6.5 与 §20.7 分别讨论下表后两个问题，可按兴趣选读。

| 问题 | 结论和阅读入口 |
| --- | --- |
| 把约一半自由度用于左半区间的零点约束会怎样？ | [定理 19.3](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Eleft-grid)：在左半区间等距布点，第二层最坏误差不趋于零。圆盘估计可选读。 |
| 隔项保留后，整个球与单个缺项的误差阶相同吗？ | [命题 20.2](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Ealternate-ball)：光滑度增量 $\delta=5/2$ 是临界值，误差为 $N^{-5/4}\sqrt{\log N}$ 阶。 |
| 保持每个初段的稳定换基能省多少项？ | [定理 20.7](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Ethm-section-support)给出平方根阶余项，[定理 20.8](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Esupport-sharpness)在一组固定基的无穷子列上达到这一量级。 |

[书末的三个定量问题](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/项目文档映射表?at=三个定量结论及其边界)衔接 BVE 未刊研究文稿 A13–A15，分别讨论隔项误差的首项、逐步保持初段的换基项数和左半区间采样的临界密度。另见 [A13 论文研究稿第二稿](https://github.com/Zhongshan-Big-Jun/Sturm-Liouville-theory-research/releases/tag/a13-draft-2)。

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
