# Sturm–Liouville 谱理论与左定空间

**从自伴边值问题到受约束的多项式逼近**

BVE research / Sturm–Liouville theory

[最新版 PDF](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/latest/download/SL_Spectral_Theory_Lecture_Notes.pdf) · [第二版 PDF 与可编译源码](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/tag/2026-12-29-v2.9.0) · [在线阅读](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/SL谱理论讲义总览) · [第二版 v2.8.0](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/tag/2026-12-29-v2.8.0) · [第二版 v2.7.0](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/tag/2026-12-29-v2.7.0) · [第二版 v2.6.0](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/tag/2026-12-28-v2.6.0) · [第二版 v2.5.0](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/tag/2026-12-28-v2.5.0) · [第二版 v2.4.0](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/tag/2026-12-28-v2.4.0) · [第二版 v2.3.0](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/tag/2026-12-27-v2.3.0) · [第二版 v2.2.0](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/tag/2026-12-27-v2.2.0) · [第二版 v2.1.0](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/tag/2026-12-27-v2.1.0) · [第二版 v2.0.0](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/tag/2026-12-27-v2.0.0) · [第一版增订本 v1.1.0](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases/tag/2026-12-27-v1.1.0)

**第二版 v2.9.0 定稿（2026-12-29）**。20 章、2 篇选读专题，333 页，131 道习题附解答。印刷版按术语索引中的正文页码定位，PDF 内可点击题号在题目和解答之间往返。适合已系统学过泛函分析的读者。一维 Sobolev 空间、无界算子与离散谱演算随问题引入。

## 从一根弦出发

用多项式逼近一根两端固定的弦，减去连接两个端值的直线，就能把弦重新固定。这条直线的斜率是导数的平均值。为什么这样做能[控制斜率误差](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/正则Sturm-Liouville问题?at=%5Eeq-string-energy)，却可能破坏位移的平方平均收敛？同一个计算还解释了[Krein 能量中的负边界项](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/边界条件与Krein模型?at=%5Ekrein-derivative-variance)。

- **经典正则谱理论**：读第 1–9 章，再读 §19.3.1 和 §19.3.4。从振型与零点出发，比较边界形式、能量型和 Green 核，用变分原理与 Weyl 公式研究谱。熟悉紧自伴谱定理可跳过 §7.1。沿[积分相位界](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值渐近与Weyl公式?at=%5Ephase-uniform)读到计数公式；若 $p=r=1$ 且实势只可积，接读[相位比较](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值渐近与Weyl公式?at=%5Ephase-comparison)与[可积势 Schrödinger 方程的 Weyl 公式](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值渐近与Weyl公式?at=%5Eintegrable-schrodinger)。从[可积系数下的正则分离问题](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值渐近与Weyl公式?at=%5Eintegrable-ivp)出发，可以先看[通量相位怎样确定谱序号](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值渐近与Weyl公式?at=%5Eflux-phase-branches)，再看[单端交错与振荡定理](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值渐近与Weyl公式?at=%5Eintegrable-oscillation)。[相邻振型的零点严格交错](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值渐近与Weyl公式?at=%5Eadjacent-nodes)；即使只有 $1/p,q,r$ 可积且 $p,r$ 几乎处处为正，仍能用同一个相位估计求出[Weyl 主项和零点分布](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值渐近与Weyl公式?at=%5Eflux-weyl)。允许奇异端点时，接读专题一的[极限点与极限圆判别](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S1%20奇异端点的选解?at=%5Eweyl-endpoints)、[极限圆周与边界角](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S1%20奇异端点的选解?at=%5Eweyl-circle)、[Legendre 零通量条件](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S1%20奇异端点的选解?at=%5Esec-legendre-zero-flux)和[圆膜基频](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S1%20奇异端点的选解?at=%5Emembrane-first)。
- **左定空间与多项式逼近**：速览第 4–7 章，从第 10 章读到 §20.5。进入第 19 章之前，回看[移位能量](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值的变分刻画与单调性?at=%5Ebelow-first)、[点值表示](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值的变分刻画与单调性?at=%5Egreen-evaluation)和[振荡定理](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值渐近与Weyl公式?at=%5Eseparated-oscillation)。第四、五部分以常系数的移位 Krein 模型为主例。用[最高阶导数的多项式逼近](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/自伴边界条件与Hilbert空间框架?at=%5Esobolev-polynomial-density)构造近似，再看边界条件要求修正哪些方向。比较[Legendre 的加权能量](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/右定算子与左定空间?at=%5Elegendre-scale)与 Krein 的耦合边界条件。第 14 章先看[两迹修正](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/第二第三左定空间中的完备性?at=%5Edirect-density)，再向低阶传递，得到 $0\le s\le3$ 的完备性。$3<s<7/2$ 还要用[四阶图核心与谱截断](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/分数阶门槛与高阶相容多项式?at=%5Esparse-window)。研究指定子族的正交障碍时，再连读 §14.5 与 §16.8–16.10。专题二用[连续谱](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S2%20一般左定理论与插值空间?at=%5Econtinuous-band)与[变号权弦](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S2%20一般左定理论与插值空间?at=%5Esign-weight)说明正权离散模型的适用范围，另见[乘法模型和插值](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S2%20一般左定理论与插值空间?at=%5Emodern-entry)。

**只量弦上几个点，怎样恢复整根弦？** 在正则 Dirichlet 问题的移位能量单位球上，按带权平方平均范数衡量误差。[定理 19.3](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Enodal-sampling) 证明，最优的 $M$ 个测点是下一振型的全部内部零点。在 $p=r=1,q=0$ 的均匀弦上，最优测点等距。零移位时，折线插值与前 $M$ 项正弦展开的最坏误差相同。改取 $\zeta=-\sigma<0$，[测点不变，折线却不再最优](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Eshifted-tent)：最小能量插值要在每段解 $-v''+\sigma v=0$。变系数弦的最佳测点不一定等距，见[习题 19.7](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=习题%2019.7)。若测点已经固定，增加一个点就能改善最坏误差吗？见[习题 19.8](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=习题%2019.8)。

**同一根弦，改用另一种范数衡量误差，测点还在原处吗？** [零读数引理](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Ezero-data-recovery)把所有恢复法中最小的最坏误差化为零读数截面的半径。两端固定、零势零移位时，按[一致范数](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Euniform-recovery)应等分 $\tau(x)=\int_a^x dt/p(t)$。在 $[0,1]$ 上取 $p=1$、$r=(1+x)^{-4}$，最佳单测点按 $L^2_r$ 选在 $1/3$，按一致范数选在 $1/2$。[图 19.2](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Efig-sampling-norms)比较两种选择的代价。

**把弦的两端耦合起来，又会怎样？** [两个读数全为零的位形](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Efig-paired-ends)有不同的端值差，必须同时估计两个外段。在移位 Krein 第一左定单位球上，以 $L^2$ 范数量误差，[定理 19.4](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Ekrein-sampling)给出最佳测点和精确误差。奇数个测点能达到同维谱宽度，偶数个不能。

两条路线也在 [§19.2.2](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Eregular-width) 会合。只增加密度时，下一阶[未移位特征值的符号](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值的变分刻画与单调性?at=%5Estrict-monotonicity)决定宽度的变化方向。若保持总质量不变，重新分配弦的密度，为什么只准用一个方向时的最优误差可能增大，允许用许多方向时却可能减小？[习题 19.6](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=习题%2019.6) 分别用特征值变分和等效弦长解释这两个现象。

**把多项式按次数正交化，什么时候能得到本征函数？** [命题 13.1](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/正交多项式与Krein-Sobolev系?at=%5Einvariant-flag) 将这个问题化为各个次数初段的不变性。从[第 4 章的 Legendre 本征方程](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征函数正交性与广义Fourier级数?at=%5Elegendre-polynomial-basis)出发，可以逐阶算出加权内积。反过来，给定 $u\in L^2(-1,1)$ 和正整数 $m$，只检查最高阶局部弱导数的加权平方可积性就能判定它是否属于第 $m$ 层，见[定理 11.3](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/右定算子与左定空间?at=%5Elegendre-weighted-scale)。

**在无穷远还要不要给边界条件？** 从[有限区间的 Green 核](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征值渐近与Weyl公式?at=%5Eintegrable-regular)出发，把右端点向外推。[Weyl 圆](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S1%20奇异端点的选解?at=%5Eweyl-alternative)若收缩到一点，平方可积性已选定解的方向；若留下一个圆盘，分离自伴实现还要[给一个实条件](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S1%20奇异端点的选解?at=%5Esingular-separated)。[半线弦的谱变换](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S1%20奇异端点的选解?at=%5Eweyl-halfline)和[谱带质量的计算](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S2%20一般左定理论与插值空间?at=%5Eprojection-measure)可以连续读。专题二的[谱带逼近命题](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S2%20一般左定理论与插值空间?at=%5Econtinuous-width)解释了[习题 7.1](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/完备性与Fourier收敛?at=习题%207.1) 中的现象：半线弦移位后，靠近谱底的每段谱带都含有任意多个正交方向。用[谱带的秩](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S2%20一般左定理论与插值空间?at=%5Eband-rank-width)可以统一计算宽度：在有限弦上，最优误差由下一根半轴决定；在半线弦上，增加任意有限多个方向也不能降低最坏误差。

## 边界条件留下什么限制

同一个微分表达式换一组边界条件，外力相同，响应怎样比较？[命题 12.2](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/边界条件与Krein模型?at=%5Ekrein-inverse-order)在区间上证明：最小 Laplace 算子的任一非负自伴扩张，施加相同正移位后，其逆的二次型介于 Friedrichs 与 Krein–von Neumann 两个实现之间。[先移位还是先取 Krein 扩张](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/S2%20一般左定理论与插值空间?at=%5Escale-extension-order)会改变零解空间。

[有限个线性约束](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/特征函数正交性与广义Fourier级数?at=%5Econstraint-combinations)能在闭包中留下几个独立条件？习题 4.8 中，三个条件只有一个方向保留下来。第 14 章用[一阶递推](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/第二第三左定空间中的完备性?at=%5Esec-moment-growth)统一处理第二、三层的正交障碍，第 16 章再比较[两个无界泛函的有界组合](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/约束与删项后的完备性?at=%5Emixed-obstacle)。在[四次坐标的例子](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/约束与删项后的完备性?at=%5Emissing-four-functional)里，Green 公式还把少掉的一条矩方程化成原点二阶导数。

- [§16.8.2](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/约束与删项后的完备性?at=%5Emoment-sources) 用同一对边界残差解释两套矩递推，再由只计入右端残差的例子辨认可连续延拓的组合。[§17.2.2](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/现代左定理论的阅读入口?at=%5Ecoordinate-moments) 把同一个表示问题用于坐标泛函，求出从有限初段中删去一项的距离。
- [引理 19.3](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Econstraint-angle) 用约束方向投影后的最短长度估计误差放大。取 $c>0$、$\delta>0$，在第 $s$ 层用原族前 $M$ 项逼近 $s+\delta$ 阶单位球的截面。目标和近似多项式都消去前 $r_M$ 个谱坐标时，[最坏误差](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Espectral-cuts)与 $(M+r_M)^{-\delta}$ 同阶；这里 $0\le s<7/2$，比较常数对所有非负整数 $r_M$ 统一。[例 19.2](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Egrid-zeros) 则展示零值约束如何缩小目标集：当 $M+2$ 个节点已迫使试探多项式为零时，均匀网格给出渐近最优的首项。
- [§20.4.3](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Ecritical-deletion) 求出从前 $M$ 个成员中删去 $p_4$ 后的最佳误差。它在第二层渐近于 $4\sqrt{\pi/M}$，在临界阶 $5/2$ 渐近于 $4\sqrt{\pi/\log M}$，在第三层则趋于正数。
- [定理 20.5](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Eone-loss) 改为在第二层逼近整个高阶单位球。删去 $p_4$ 不妨碍稠密性，但在第三层单位球上，误差从 $M^{-1}$ 阶变成 $M^{-1/2}$ 阶。若球的阶数为 $5/2$，[临界误差](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Etwo-logs)渐近于 $\sqrt{(\log M)/M}$。

## 换坐标、换算法、换空间

[§18.4.1](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/边界相容多项式与稳定基?at=%5Egram-comparison) 比较同一多项式空间的两组坐标。取 $c=1$、$M=40$，两族逐项归一化后，原稀疏族的 Gram 谱条件数约为 $9.92\times 10^{24}$，积分 Legendre 基的约为 $1.33$。用 Python 3.10 或更高版本运行 `python tools/gram_bounds.py` 即可复算。[程序](tools/gram_bounds.py)只用标准库，以有理数正定性检验夹住极端特征值。表格用于比较有限初段，所有维数的一致界另有证明。

[命题 18.3](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/边界相容多项式与稳定基?at=%5Egram-exponent) 证明，固定 $c>0$，原族 Gram 谱条件数的 $M$ 次根在归一化前后都趋于 $3+2\sqrt2$。在前 $M$ 项中先选最敏感的坐标，最小删项距离的 $M$ 次根趋于 $\sqrt2-1$；固定一个高次成员，距离的 $M$ 次根则趋于 $1$。

[积分基的直接截断与正交投影](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/边界相容多项式与稳定基?at=%5Eintegrated-sharp-projections)使用同一个空间。在第二左定空间中，截断误差除以最佳误差的上确界是 $1+c^2/(8M^4)+o(M^{-4})$。若允许改选整个空间，则是另一个问题：[§20.3.1](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Esharp-width-ratio) 证明，在高出 $\delta>0$ 阶的单位球上，按目标阶选取的相容多项式空间 $W_M(s)$ 的最坏误差与同维最优宽度之比趋于 $(\pi/2)^\delta$。固定有限个连续线性约束时，按约束后的实际维数比较，极限不变。

第 18 章还给出[完整初段中删去一个固定成员的距离常数](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/边界相容多项式与稳定基?at=%5Efixed-deletion-limit)，并证明：在第二左定空间中，若每个向量所用的原成员数有统一上界，且序列满足统一 Gram 上界，那么用平方可和系数合成的函数在[开单位圆盘内解析](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/边界相容多项式与稳定基?at=%5Ethm-no-bounded-support)，保证半径 1 最佳。

## 三个可以单独研读的问题

先用 [§20.5.4 的同维比较表](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Ecompare-budget)对照谱初段、原族完整初段、只换掉四次成员与隔项保留，再用[习题 20.6](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=习题%2020.6)收束主线。

[只换一项与隔项保留](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Edeletion-crossover)：在第二层量距离，试探空间都取 $2N+2$ 维。逼近 $2+\delta$ 阶单位球时，$0<\delta<1$ 只换掉 $p_4$ 的方案更快，$\delta>1$ 隔项保留更快。$\delta=1$ 时两者同阶。

| 问题 | 结论和阅读入口 |
| --- | --- |
| 把约一半自由度用于左半区间的零点约束会怎样？ | [定理 19.6](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/谱逼近与最优子空间?at=%5Eleft-grid)：在左半区间等距布点，第二层最坏误差不趋于零。圆盘估计可选读。 |
| 隔项保留后，整个球与单个缺项的误差阶相同吗？ | [命题 20.2](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Ealternate-ball)：光滑度增量 $\delta=5/2$ 是临界值，误差为 $N^{-5/4}\sqrt{\log N}$ 阶。 |
| 保持每个初段的稳定换基能省多少项？ | [定理 20.8](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Ethm-section-support)给出平方根阶余项，[定理 20.9](https://xsoc1.github.io/math-notes/#note/SL谱理论/讲义/高阶左定空间中的构造与删项?at=%5Esupport-sharpness)在一组固定基的无穷子列上达到这一量级。 |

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

发布前，将本版编译所需的文件及编译说明打成独立源码包，在空目录解压重编，逐页核对 PDF、书签和链接。将审核后的源码和同名 PDF 提交到主分支，核对阅读版的章节与题号，在该提交上创建独立标签和 GitHub Release，同时上传 PDF 和源码包。保留旧标签及附件。

[全部版本](https://github.com/xsoc1/sl-spectral-theory-lecture-notes/releases) 以日期和版号区分。第二版沿用主文件名。旧版的源码、PDF 和题号请以对应标签和发布附件为准。个人主页使用上方的最新版 PDF 链接。
