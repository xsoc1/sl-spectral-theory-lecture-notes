# 左定谱理论文献选录（Left-Definite Spectral Theory）

本目录收录与讲义第 10–17 章、专题二和多项式逼近研究直接相关的代表性原始文献，兼顾术语的历史来源和经典 Sturm–Liouville 问题的另一类左定理论。

**建议阅读顺序：** Littlejohn–Wellman (2002) → Fischbacher 等 (2025) → Frymark–Liaw (2021) → Krein–Sobolev I、II (2025)。需要了解算子域时，再读第二节的 Legendre、Jacobi 与边界条件论文。

**全文收录规范：** 仅将明确允许再分发的 CC BY 4.0 版本原样保存于 `papers/`；其他条目提供期刊、DOI 或作者公开稿链接。能免费在线阅读不等于可以将 PDF 再发布到公开仓库。第三方论文保留其原作者、来源与许可，不适用本讲义的任何另行许可。PDF 与来源的版本及校验值见 [文件清单](PDF-MANIFEST.md)。

## 1. 历史脉络与抽象左定理论

| 文献 | 主要内容与阅读价值 | 原文 |
|---|---|---|
| F. W. Schäfke, A. Schneider (1965), *S-hermitesche Rand-Eigenwertprobleme. I*. Math. Ann. 162, 9–26. | 术语的早期来源；研究广义自伴边值问题。不要与 2002 年正自伴算子幂域理论混同。 | [Springer](https://link.springer.com/article/10.1007/BF01361930) |
| W. N. Everitt (1980), *Legendre polynomials and singular differential operators*. LNM 827, 83–106. | Legendre 奇异微分算子与第一左定空间的历史背景。 | [Springer](https://link.springer.com/chapter/10.1007/BFb0091375) |
| **L. L. Littlejohn, R. Wellman (2002), *A General Left-Definite Theory for Certain Self-Adjoint Operators with Applications to Differential Equations*. J. Differential Equations 181(2), 280–339.** | **现代抽象左定理论奠基论文。** 从具有严格正下界的自伴算子建立连续参数的 Hilbert 空间及相应算子；研究定义域、谱与 Laguerre 例子。与讲义第 10–11 章直接对应。 | [期刊原文（Open Archive）](https://doi.org/10.1006/jdeq.2001.4078) |
| L. L. Littlejohn, R. Wellman (2013), *On the Spectra of Left-Definite Operators*. Complex Anal. Oper. Theory 7, 437–455. | 以等距同构和算子的等价关系重新建立谱不变性；与第 11 章对应。 | [作者公开修订稿（2011-07-05）](https://cpb-us-w2.wpmucdn.com/sites.baylor.edu/dist/6/47/files/2015/01/Spectra-of-Left-Definite-Operators-Revised-1d0ns42.pdf) |
| D. Frymark, C. Liaw (2021), *Perspectives on General Left-Definite Theory*. Operator Theory: Advances and Applications 285, 69–89. | 比较左定理论、Birman–Krein–Vishik 自伴扩张理论与奇异扰动，适合作为第 12、17 章延伸阅读。 | [DOI](https://doi.org/10.1007/978-3-030-75425-9_6) · [arXiv v1](https://arxiv.org/abs/2012.01014v1) · [仓库 PDF](papers/Frymark-Liaw-2020-Perspectives-arXiv-2012.01014v1.pdf) |
| **C. Fischbacher, F. Gesztesy, P. Hagelstein, L. L. Littlejohn (2025), *Abstract Left-Definite Theory: A Model Operator Approach, Examples, Fractional Sobolev Spaces, and Interpolation Theory*. J. Differential Equations 428, 422–482.** | 利用谱定理的乘法模型构建抽象理论，讨论分数幂域、调和振子及插值。讲义已引用 arXiv v1，重点读定理 1.1、1.3、第 2、4 节及附录 A、B。 | [期刊](https://doi.org/10.1016/j.jde.2025.02.013) · [arXiv v1](https://arxiv.org/abs/2408.01514v1) · [仓库 PDF](papers/Fischbacher-Gesztesy-Hagelstein-Littlejohn-2024-arXiv-2408.01514v1.pdf) |

## 2. 经典微分算子、定义域和分数阶尺度

| 文献 | 主要内容与阅读价值 | 原文 |
|---|---|---|
| W. N. Everitt, L. L. Littlejohn, R. Wellman (2002), *Legendre polynomials, Legendre–Stirling numbers, and the left-definite spectral analysis of the Legendre differential expression*. J. Comput. Appl. Math. 148(1), 213–238. | 给出 Legendre 算子的整数阶左定空间、内积和算子域；对照讲义第 13、18 章。 | [期刊](https://doi.org/10.1016/S0377-0427(02)00582-4) |
| W. N. Everitt, K. H. Kwon, L. L. Littlejohn, R. Wellman, G. J. Yoon (2007), *Jacobi–Stirling numbers, Jacobi polynomials, and the left-definite analysis of the classical Jacobi differential expression*. J. Comput. Appl. Math. 208(1), 29–56. | 将 Legendre 型具体构造推广到 Jacobi 多项式，并刻画整数阶算子域。 | [期刊](https://doi.org/10.1016/j.cam.2006.10.045) |
| L. L. Littlejohn, A. Zettl (2007), *Left-definite variations of the classical Fourier expansion theorem*. Electron. Trans. Numer. Anal. 27, 124–139. | 将周期 Fourier 展开推广到各整数阶左定空间，明确相关幂域；与第 4、10–11 章联系紧密。 | [期刊全文（镜像）](https://www.maths.tcd.ie/EMIS/journals/ETNA/vol.27.2007/pp124-139.dir/pp124-139.pdf) |
| M. Fleeman, D. Frymark, C. Liaw (2019), *Boundary conditions associated with the general left-definite theory for differential operators*. J. Approx. Theory 239, 1–28. | 将具完备正交特征系的微分算子所产生的左定定义域用边界条件刻画；对应第 5、11、16 章的域与边界约束。 | [DOI](https://doi.org/10.1016/j.jat.2018.10.005) · [arXiv v1](https://arxiv.org/abs/1706.01539v1) |
| D. Frymark, C. Liaw (2020), *Properties and decompositions of domains for powers of the Jacobi differential operator*. J. Math. Anal. Appl. 489(1), 124155. | 端点渐近、亏空间与 GKN 边界条件；给出 Jacobi 算子幂的左定域。 | [DOI](https://doi.org/10.1016/j.jmaa.2020.124155) · [arXiv v2](https://arxiv.org/abs/1901.06271v2) |
| S. N. Chandler-Wilde, D. P. Hewett, A. Moiola (2015), *Interpolation of Hilbert and Sobolev Spaces: Quantitative Estimates and Counterexamples*. Mathematika 61, 414–443. | 区分 Hilbert 插值尺度的等范数结果和 Sobolev 尺度中的等价范数问题。讲义采用 arXiv v3（第 2.1 节、定理 3.1），另有后续 v4。 | [DOI](https://doi.org/10.1112/S0025579314000278) · [arXiv v3](https://arxiv.org/abs/1404.3599v3) · [v4](https://arxiv.org/abs/1404.3599v4) |

## 3. Krein–Sobolev 与讲义的多项式稠密性问题

| 文献 | 主要内容与阅读价值 | 原文 |
|---|---|---|
| L. L. Littlejohn, A. Quintero-Roba (2025), *Krein-Sobolev Orthogonal Polynomials*. OPSFA-16 proceedings, CRM Series in Mathematical Physics, 107–123. | 由移位 Krein Laplacian 的第一左定内积构造 Krein–Sobolev 多项式，研究完备性与零点；第 12–13 章背景。 | [Springer](https://doi.org/10.1007/978-3-031-90135-5_7) |
| **A. Jones, L. Littlejohn, A. Quintero Roba (2025), *Krein–Sobolev Orthogonal Polynomials II*. Axioms 14(2), 115.** | 给出该多项式族的明确表示；第 6 节提出第二左定空间中多项式的稠密性问题，与讲义第 14–16 章的研究直接相关。 | [期刊全文](https://doi.org/10.3390/axioms14020115) · [仓库 PDF](papers/Jones-Littlejohn-QuinteroRoba-2025-Krein-Sobolev-II.pdf) |

进一步的研究材料见 [Sturm–Liouville theory research](https://github.com/Zhongshan-Big-Jun/Sturm-Liouville-theory-research)，其中未刊手稿与已发表文献应分别标注。讲义所引用的逐条来源仍以 [书末文献](../backmatter/references.tex) 为准。

## 4. 左定 Sturm–Liouville 边值问题的另一条路线

| 文献 | 主要内容与阅读价值 | 原文 |
|---|---|---|
| Q. Kong, H. Wu, A. Zettl (2001), *Left-Definite Sturm–Liouville Problems*. J. Differential Equations 177(1), 1–26. | 正则左定边值问题的特征值存在性、特征值不等式及参数依赖。与算子幂域所定义的抽象左定尺度属于相关但不同的问题。 | [期刊（Open Archive）](https://doi.org/10.1006/jdeq.2001.3997) |
| Q. Kong, H. Wu, A. Zettl (2004), *Singular left-definite Sturm–Liouville problems*. J. Differential Equations 206(1), 1–29. | 将左定边值问题拓展到奇异端点与不定权情形，供专题一后选读。 | [期刊](https://www.sciencedirect.com/science/article/pii/S0022039604003298) |

核对日期：2026-12-23。此目录是选读索引，而非穷尽左定理论的全部文献。
