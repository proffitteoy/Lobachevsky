# 多斜率一变量 Faddeev 积分：可和性与整数轮廓定理适用性核查

核查日期：2026-09-30。本文只判断现有定理能否直接使用；“未找到可直接套用的定理”不表示所需结论为假，也不表示不存在尚未公开或未检索到的推广。

## 结论先行

对

\[
\mathcal I_{r,m}(b)=\int_C e^{-\pi i nMt^2+2\pi mt/b}
 \frac{\Phi_b(t)^n}{\Phi_b(nt+ir/b)}\,dt,
\quad M\ge4\text{ 偶数},\quad k\in M\mathbb Z_{>0},\quad n=k+1,
\]

已核查的 Fantini–Wheeler 2024 定理不能直接推出它的 Borel–Laplace 可和性、有限整数 state-integral 轮廓分解或整数 Stokes 矩阵。关键不是积分维数：FW24 处理的是**一个量子二对数的单一仿射参数的正整数幂**；本题反演后仍有两个不同斜率。经典非退化鞍点、某条轮廓的绝对收敛、局部形式驻相展开与“全扇区 Borel 和等于特定收敛量子积分”是不同命题。

[主报告§9](CONVERGENT_STATE_INTEGRAL_ZH.md)已利用本文件§7的一致估计及独立轮廓分析，证明上半圆根、实 b→0⁺ 时目标驻点实际主导且积分非零。这项已完成的实射线结果不等同于完整 Borel/Stokes 定理。

此外，就算成功推广 FW24，其整 Laurent 系数属于对偶指数变量的格。它不自动给出原径向变量 w 的整数幂级数或有限 Z[w^{±1}] descendant 组合。

## 1. 反演只消除了分母，没有进入 FW24 的现成族

采用 Garoufalidis–Kashaev 的标准规范

\[
\Phi_b(u)\Phi_b(-u)=e^{\pi i u^2}\Phi_b(0)^2.
\]

本题被积函数精确变成

\[
\Phi_b(0)^{-2}e^{\pi i r^2/b^2}
 e^{-\pi i n(M+n)t^2+2\pi(m+nr)t/b}
 \Phi_b(t)^n\Phi_b(-nt-ir/b).
\]

所以 Gaussian 的系数是 **n(M+n)**，一次项系数是 **m+nr**。这条恒等式在共同的避极点轮廓上直接成立；它本身不授权跨越极点，也不证明轮廓能变形为任何指定的鞍点轮廓。

n≥5 且为奇数。仿射换元不能同时把斜率 +1 与 −n 化为同一个量子二对数参数。即使进一步用乘法恒等式改写成多项平移因子，仍需证明得到的是 FW24 的单一幂形式，不能只数因子数量就把 B 设成 n+1。

一个纯经典的结构检查：小 b 规范 ħ=2πib²、u=2πbt、x=−e^u 下，量子比值给出的主要 dilogarithm 部分是 n Li₂(x)−Li₂(x^n)，整数 r 影响其分支而不改变指数参数。局部可选兼容分支使用分布公式

\[
\operatorname{Li}_2(x^n)=n\sum_{j=0}^{n-1}\operatorname{Li}_2(\zeta_n^j x).
\]

于是 x=1 的对数分歧消去，而剩余 n−1 个 n 次单位根处仍有分歧。这不同于 FW24 每个周期只有一个 dilogarithm 分歧点的覆盖空间。此检查不是不可约性定理；它足以说明“同为一变量”不能替代一个实际归约证明。

## 2. FW24 已证明什么，未声称什么

来源：[Fantini–Wheeler, arXiv:2410.20973v1](https://arxiv.org/abs/2410.20973)，2024-10-28，44页；本地全文已逐段核查。当前 arXiv 页面仍列该版本。

### 精确族

- §1.1、式(2)–(4)，pp.2–3：A,B∈Z>0，A≠B；经典势由 B Li₂(e(z)) 加二次式及整数线性项组成；临界方程是 (−x)^A−(1−x)^B=0
- §1.2、式(13)，p.4：量子积分的核心是 Φ((z−ℓ)τ;τ)^B 乘 Gaussian，m,ℓ∈Z。它不是任意有限乘积 ∏_j Φ(a_jz+c_j;τ)^{B_j} 的定理
- A>B 也被涵盖，不能错误缩小成 B>A；§4.2 的 (A,B)=(4,1) 正是重要例子

### 可用结论及定位

1. Theorem 1.4，p.7：其指定的形式驻相级数在避开 Stokes 射线的方向 Borel–Laplace 可和，算法给出有限 Z[q^{±1}] 线性 state-integral 组合；Re τ<0 使用式(23)中的另一族
2. Proposition 2.6，pp.14–15，及 Corollary 2.8，p.15：在专门构造的截断相对同调空间中，某些提升的 state-integral 轮廓构成基，指定 thimble 可写成有限轮廓组合。完整未截断空间并非有限维；不能转述成“一切量子积分都有固定有限轮廓基”
3. Theorem 3.4 与 §3.2，p.20：关键是对构造出的周期证明统一的 Gevrey-1 余项界，再由 Nevanlinna/逆 Laplace 方法得到 Borel 可和性
4. 式(26)，p.8：合适同侧非 Stokes 扇区间的连接矩阵在 GL_d(Z[q^{±1}])，d=max(A,B)
5. 式(28)，p.8：跨越累积射线的整体 Stokes 资料用 Laurent-形式幂级数完成化描述，不能把所有方向的整体连接都说成一个有限 Laurent 多项式
6. Corollary A.2，p.37：对应 descendant×鞍点形式基本解矩阵可逆。它没有证明某个原 Nahm 整数格上的单鞍点幂等投影是整的

### 推广到本题至少缺的四组核验

- **几何/同调：**为多处分歧点及其单值化覆盖重新构造相对同调，证明相关量子轮廓生成目标 thimble 类；仅有抽象整系数同调不足以识别所需的量子积分族
- **统一估计：**沿变形轮廓，对两个斜率的 Φ_b 同时取得恰当分支和统一 Gevrey 界；控制随 b 移动的零极点与可能的夹挤
- **全局尾项：**推广 §3.1 的匹配、递归及终止论证。局部形式级数乘法、局部 thimble 存在或指数衰减端点不证明这一点
- **格与规范：**跟踪分支作用量、Gaussian、Φ_b(0)及 r 平移的全部标量；证明周期移位确实落在声称的整 Laurent 环，并确定独立周期数及对应的非退化临界点集合

这些是需要证明的内容，并不是每一点都必然失败。

## 3. GK 的 q-级数分解并非一般 Borel 定理

来源：[Garoufalidis–Kashaev, From state integrals to q-series](https://arxiv.org/abs/1304.2705)，本地全文为2013预印本，后发表于 Mathematical Research Letters 24 (2017), 781–801。

§1.1、p.2 明确选择 Φ_b(x)^B exp(−Aπix²)，B>A>0；Theorem 1.1、Corollary 1.2，p.3 给出具体的有限 q/对偶 q 双线性分解。引言虽然解释一般多维、多因子积分的留数分解原理，但明确没有陈述一个一般多维定理。该文不是对任意多斜率积分的 Borel summability 或整数 thimble 基定理。

尤其本题不能以反演后“有 n+1 个 Φ 因子”为由套 B=n+1：斜率不同；而其 Gaussian 系数 n(M+n) 又大于 n+1。后一个比较只是说明连数值条件也不能如此套用，不是本题某种旋转轮廓无法收敛的证据。

## 4. 另两类一般结果也不能省掉量子振幅核验

### 4.1 量子二对数这个构件的可和性

[Garoufalidis–Kashaev, Resurgence of Faddeev's quantum dilogarithm](https://arxiv.org/abs/2008.12465) 证明相应差分方程形式解的 Borel 和给出量子二对数，并确定 Borel 奇点与 Stokes 现象。它是被积函数构件层面的结论，不直接证明对无界且随分支变化的 t 轮廓积分之后仍可交换 Borel 求和与积分。FW24 p.7 本身专门解释了为什么这种直接交换/轮廓变形不够。

### 4.2 固定振幅的真正 thimble 积分

[Fantini–Fenyes, SIGMA 21 (2025), 101](https://doi.org/10.3842/SIGMA.2025.101)，正式版 Theorem 1.10/4.7、§4.2，pp.34–37，处理

\[
I_a(z)=\int_{C_a^\theta}e^{-zf}\nu,
\]

其中 X 是一维复流形，f 是固定的全纯 Morse 函数，ν 是固定的全纯体积形式；在该 thimble 积分绝对收敛条件下证明 Borel regularity。旧预印本中定理编号是1.4/4.5，不宜混用。

本题把经典相位抽出后，余下的量子振幅仍依赖 ħ。该定理可以处理固定经典振幅的问题，却不能不经证明就吞掉完整的 ħ-依赖量子修正。需要额外参数型/卷积型可和性及统一积分控制，或者直接完成 FW 式量子周期构造。

### 4.3 Meromorphic transforms

[Andersen, Resurgence Analysis of Meromorphic Transforms](https://arxiv.org/html/2011.01110v2)，Theorems 1–2，研究固定核 K(w,z) 与缩放 f(γz) 的积分；其可和性要求避极点轮廓、衰减及逆 Laplace 的统一增长界。本题没有自动给出这种表示及全部假设。该文可作为证明工具，不能仅凭标题当作现成覆盖定理。

## 5. 原 w 整数格与对偶 q Stokes 格严格分开

FW24 使用

\[
\hbar=-2\pi i/\tau,\qquad
q_{\rm FW}=e^{2\pi i\tau}=e^{4\pi^2/\hbar},\qquad
\widetilde q_{\rm FW}=e^{-2\pi i/\tau}=e^{\hbar}.
\]

若原径向变量 w=e^ħ，则 **w=\widetilde q_FW**，不是 q_FW。在 w=e^(−h)、h→0+ 的径向极限中，q_FW=e^(−4π²/h)，为指数小的对偶变量。按标准小 b 规范 ħ=2πib²，对应 q_FW=e^(−2πi/b²)；不同 Φ 规范及 Re τ 两侧的选择仍须按 FW24 原文处理。

因此需要区别：

- Z 系数相对同调中的周期；
- 经作用量整数平移组织出的 Z[q_FW^{±1}] 周期/Stokes 格；
- 原问题在 w=0 的整数 Taylor/Laurent 系数格，或有限 Z[w^{±1}] descendant 格

这些不是同一个对象。一个非零有限 Laurent 多项式 P(w) 在 w=1 附近只能有有限阶零点；q_FW=e^(−4π²/h) 对 h 全阶平坦。故 q_FW 不可能等同于任何这样的 P(e^(−h))。这已经给出为什么不能直接把两个 Laurent 环交换的最简单解析见证。

进一步，“Stokes 矩阵整”也不等于“选择一个 Galois/鞍点子集的 projector 在原整格上可实现”。基本解矩阵 Y 仅有可逆性时，共轭 Y E Y⁻¹ 一般仍是特殊函数系数。若本题只要求选一个收敛周期而不要求原 w 整性，这一后半障碍可以从当前目标中移除，但可和性与轮廓识别的前半工作仍需完成。

## 6. 当前公开进展应如何措辞

2026-06-02 的 [Fantini 在 IHÉS 的报告](https://www.carmin.tv/en/collections/mathematics-inspired-by-physics/video/on-resurgence-and-summability-of-andersen-kashaev-states-integrals) 摘要引用 FW24，并提到与 J. E. Andersen、M. Kontsevich、C. Wheeler 的 ongoing work。它说明一般方向存在新进展，但摘要没有给出本题可逐假设核查的多斜率定理。当前检索不能把未陈述的后续结果补成已证定理。

**适用性结论：**这个多斜率比值提供了一个比高维正定 Nahm 和更接近 FW24 技术的具体一变量构造；主报告已证明其反演、收敛轮廓、指定鞍点及上半圆根实射线主导。不过现有已核查的 FW24/GK 定理没有直接完成从该候选到指定全阶 Borel 周期及整数轮廓基的桥接。应把它列为“明确的推广命题与证明任务”，而不是引用这些文献宣布已完成。

## 7. 关键正面补充：实 b→0 的全水平线一致估计，足以支持新的直接驻相证明

**此补充比前面的通用定理范围判断更直接有用。** 不必等待一般多斜率 Borel 定理，就已有构件的全实轴一致小参数控制。

来源为 [GK20, arXiv:2008.12465v2](https://arxiv.org/pdf/2008.12465v2)，Theorems 1.1–1.3、Corollary 1.4，pp.4–5，式(9)、(14)–(17)。以下只使用无争议的实参数 τ=b²>0；不要把此处单条实射线估计自动升级为整个复扇区结论。

### 7.1 可直接引用的公式

采用从 Re z→−∞ 处归一化的全纯对数，置

\[
R_\tau(z)=\log\Phi_b\left(\frac{z}{2\pi b}\right)
 -\frac{\operatorname{Li}_2(-e^z)}{2\pi i\tau},\qquad \tau=b^2>0.
\]

Theorem 1.3 给出精确公式

\[
R_\tau(z)=\int_0^\infty e^{-\xi/\tau}G(\xi,z)\,d\xi,
\quad
G(\xi,z)=\frac1{2\pi i}\sum_{j\ge1}\frac{(-1)^j}{j^2}
 \left(\frac1{1+e^{\xi/j-z}}+\frac1{1+e^{-\xi/j-z}}\right).
\]

适用 |Im z|<π；z 的实部无界也允许。固定 y∈(−π,π)，任选 0<δ<π−|y|，记

\[
L_{y,\delta}=\max\left\{2,\frac{\pi^2}{3\sin(|y|+\delta)}\right\}.
\]

Theorem 1.2(a) 或 Corollary 1.4 的 N=0 立即给出

\[
\sup_{x\in\mathbb R}|R_\tau(x+iy)|\le L_{y,\delta}\tau.
\]

这正是所需的

\[
\log\Phi_b\left(\frac{z}{2\pi b}\right)
 =\frac{\operatorname{Li}_2(-e^z)}{2\pi i b^2}+O_y(b^2),
\qquad \operatorname{Re}z\in\mathbb R,
\]

而不只是紧集上的渐近。更强的全阶估计为

\[
\left|\log\Phi_b\left(\frac z{2\pi b}\right)
 -\sum_{j=0}^{N}\frac{(2\pi i)^{2j-1}B_{2j}(1/2)}{(2j)!}
 \partial_z^{2j}\operatorname{Li}_2(-e^z)\,\tau^{2j-1}\right|
 \le L_{y,\delta}(2/\delta)^{2N}(2N)!\,\tau^{2N+1}.
\]

较宽闭水平带上的同样一致界结合 Cauchy 估计给出任意固定阶 z 导数的一致 O(τ)，以及全阶余项的导数版本。

### 7.2 直接由文献显式核推导的 L¹ 导数界（不是文献原文编号结论）

对 h(v)=1/(1+e^(−v))，有

\[
\int_{-\infty}^{\infty}|h'(x+iy)|\,dx
 =\int_0^\infty\frac{dr}{r^2+2r\cos y+1}
 =C_y:=\frac{|y|}{\sin|y|},
\]

y=0 时连续定义 C₀=1。对实 ξ，核中两个 h 的实平移不改变这个 L¹ 范数。于是 Tonelli 及 ∑j^(−2)=π²/6 给出

\[
\int_\mathbb R|\partial_xG(\xi,x+iy)|\,dx\le\frac\pi6 C_y,
\qquad
\int_\mathbb R|\partial_xR_\tau(x+iy)|\,dx\le\frac\pi6 C_y\tau.
\]

还有对 0<τ<1 的简单逐点尾部估计

\[
|\partial_xR_\tau(x+iy)|
 \le \frac\pi6\sec^2(y/2)\frac{\tau}{1-\tau}\,e^{-|x|}.
\]

证明用 |h'(x+iy)|≤sec²(y/2)e^(−|x|)，把 ±ξ/j 平移的损失估成 e^ξ，再做 Laplace 积分。它给出指数可积尾部，而非仅有导数一致有界。

由同一核的受控收敛，

\[
R_\tau(-\infty+iy)=0,\qquad
R_\tau(+\infty+iy)=\frac{i\pi\tau}{12}.
\]

### 7.3 专用于本题比值的量子振幅

设 T 的虚部为 y，且 nT+2πir 也具有同样的虚部 y。这一条件等价于 (n−1)y+2πr=0。对单位根 x=e^(2πia/M)、0<a<M/2，取 T=Log(−x)、y=−π+2πa/M 时，r=k/2−ka/M 确为整数。

定义

\[
A_\tau(s)=\exp\{nR_\tau(T+s)-R_\tau(nT+ns+2\pi ir)\}.
\]

则

\[
\sup_{s\in\mathbb R}|A_\tau(s)|\le e^{(n+1)L_{y,\delta}\tau},
\qquad
\sup_s|A_\tau(s)-1|=O(\tau),
\]

且

\[
\int_\mathbb R|A_\tau'(s)|\,ds
 \le e^{(n+1)L_{y,\delta}\tau}(n+1)\frac\pi6 C_y\tau.
\]

这里第二个 R 的微分因子 n 与 ds 换元的1/n抵消。端点为

\[
A_\tau(-\infty)=1,\qquad
A_\tau(+\infty)=e^{(n-1)i\pi\tau/12}.
\]

这些结果已用于[主报告§9](CONVERGENT_STATE_INTEGRAL_ZH.md)的完整证明：经典相位在上半圆根对应的实参数线上有唯一严格全局峰，局部非退化驻相给主项；紧区间外用有界变差和可积导数配合非驻相分部积分控制。主报告还证明了水平条件振荡积分与绝对收敛倾斜轮廓相等，以及尾部相位导数的非零性和增长界。

**上半圆根、实 b→0⁺ 的目标主鞍点渐近与充分小 b 非零性已由主报告§9证明。** 本节给出所用的强一致分析输入；完整多斜率 Borel/Stokes 定理及原 w 整数格比较仍未完成。

### 7.4 已下载核对的确切来源版本

- GK20 源 PDF：https://arxiv.org/pdf/2008.12465v2
- PDF 首屏版本：arXiv:2008.12465v2 [math-ph]，5 Oct 2020；正文日期4 October 2020；共14页
- 核查副本：[GK20 v2 PDF](https://arxiv.org/pdf/2008.12465v2)，以以下 SHA256 标识
- PDF SHA256：`e3888b719f9bf3416557d1ab85a8ee5b6551206dd9ba222ff5aa57352db18e8b`
- 核公式与Borel界在PDF第4页（页脚4），精确Laplace识别与Corollary 1.4在第5页（页脚5）
