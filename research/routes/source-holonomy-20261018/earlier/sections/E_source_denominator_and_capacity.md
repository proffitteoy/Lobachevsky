# 线路⑥研究——原 raw Source 的有限处费用与受限容量

## E. 原 raw Source 的有限处费用与受限容量

日期：2026-10-18。本文区分外部已发表定理、本轮直接证明及仍未完成的接口。没有得到 Milnor 猜想 B 的完整证明。

**与已有仓库工作去重。** 原 ray 稿 §4 已将固定坏素数的指数费用计入完整公分母，§10 已显式使用 \(Q_M=M^8\prod_{p\mid M}p^{\lceil8/(p-1)\rceil}\) 及相应坐标与 LCM 阵列。因此，下面的 \(C_m\) 是既有整化方式在约分后单源上的复核，不能登记为新构造，也不能据此声称仓库遗漏了该费用。本轮补充的是 raw 单源的**精确坏素数赋值与前缀下界**、非多项式单源经固定微分处理的同率结论，以及一个明确多叶模板类的容量上界。

### 1. 已核对的一手文献与精确终点

1. F. Calegari、V. Dimitrov、Y. Tang，*The linear independence of 1, ζ(2), and L(2,χ₋₃)*，arXiv:2408.15403v2（218页）：<https://arxiv.org/pdf/2408.15403v2>。
2. 同文作者当前稿（220页）：<https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf>。定理编号与下列引用一致；后半部页码比 arXiv v2 多一页。
3. 三位作者，*Arithmetic Holonomy Bounds and Effective Diophantine Approximation*，ICM 2026 Proceedings，3，356–376。正式出版信息：<https://authors.library.caltech.edu/records/meecf-0zp15>；可读预印本：<https://arxiv.org/pdf/2510.04156>。

**CDT Theorem 2.5.1。** 对一个在 \(\mathbb Q(x)\) 上线性无关的 holonomic 函数族 \(f_1,\ldots,f_r\in\mathbb Q[[x]]\)，若其第 \(i\) 行分母为 \(\prod_j\operatorname{lcm}(1,\ldots,\lfloor b_{ij}n\rfloor)\)，且每列由零段接一个固定正数构成，令 \(\sigma_i=\sum_jb_{ij}\)、\(\tau=r^{-2}\sum_i(2i-1)\sigma_i\)。同一 \(\phi:(\mathbb D,0)\to(\mathbb C,0)\) 必须使全部 \(f_i\circ\phi\) 在整个圆盘单值亚纯。若 \(\log|\phi'(0)|>\tau\)，则

\[
r\bigl(\log|\phi'(0)|-\tau\bigr)\le E(\phi),\qquad
E(\phi)=\iint_{\mathbb T^2}\log|\phi(z)-\phi(w)|\,d\mu(z)d\mu(w).
\]

其中函数数量是实际标量函数的线性秩；不能用188维或865维的某个状态实现直接替代。一般分母阵列须用 Theorem 8.0.1 的 \(\tau^{\flat\flat}\)，额外积分分母 \(n^{e_i}\) 须按 Theorem 6.0.2 加入 \(\tau^\sharp(e)\)。

**单叶条件。** Proposition 2.9.3 使用有限奇点分拆 \(\Sigma=\Sigma_0\sqcup\Sigma_1\)，要求 \(\phi\) 避开 \(\Sigma_1\)，全部 \(\phi^{-1}(\Sigma_0)\) 位于同一个可缩单叶 \(\Omega\)，且原函数在 \(\phi(\Omega)\) 全纯。一个路径上的配对或局部单射不替代这些条件。这里采用命题的明确全纯假设，不用“沿径向数值有界”替代可去性。

**数域形式。** 对 \(K\) 的全部复嵌入计数（共轭嵌入各计一次），归一化为

\[
S_K=\frac1{[K:\mathbb Q]}\sum_\sigma\log|\phi_\sigma'(0)|,
\qquad E_K=\frac1{[K:\mathbb Q]}\sum_\sigma E(\phi_\sigma).
\]

原稿 Remark 8.2.42 给出较强入口条件下的数域版本；仓库 `NUMBER_FIELD_RELAXED_CDT_ZH.md` 对先验 holonomic、纯 LCM 情形另行给出 relaxed 推导，其预算为 \(r(S_K-\tau)\le E_K\)。本轮核对了该推导的秩、共同 jet 跳跃集及有限处分歧因子，未发现额外乘一次域次数的理由。使用该版本时必须保留其 \(e_i=0\) 范围，且不能把命题本身当作 actual maps 已合法的证明。

最终矛盾须严格满足 \(S_K>\tau\) 和 \(r(S_K-\tau)>E_K\)。2026稿 Theorem 2.6 允许同时配置有限处 maps；这给出更多选择，也要求把相应有限处导数与能量一并计入。

### 2. 本轮定理一：原 raw Source 的固定坏素数费用

#### 2.1 固定对象

采用仓库实际 source 的原坐标及规范化。令 \(0<a<m\)、\((a,m)=1\)、\(\xi=a/m\)，固定整数 \(d\ge2\)，并写

\[
S_{\xi,d}(z)=\sum_{k\ge0}s_kz^k,
\quad
s_k=\frac{(4k+1)!\bigl[(1-\xi)_k(1+\xi)_k\bigr]^6}
{(k!)^{12}(k+1)^{2d}(1-\xi)_{2k}(1+\xi)_{2k}}.
\tag{1}
\]

原 \(r/M\) 通道先约成 \(a/m\)，不能始终以 \(M\) 代替实际约分后的 \(m\)。以下定理不需要假定任何周期关系。

#### 2.2 每阶精确赋值

**定理1。** 对每个 \(p\mid m\)，有

\[
v_p(s_k)=v_p((4k+1)!)-12v_p(k!)-2d\,v_p(k+1)-8k\,v_p(m).
\tag{2}
\]

因此令 \(A_{p,m}=8\bigl(v_p(m)+1/(p-1)\bigr)\)，则

\[
v_p(s_k)=-A_{p,m}k+O_{m,d}(\log(k+2)).
\tag{3}
\]

**证明。** 因 \((a,m)=1\)，对所有 \(j\ge1\)，整数 \(mj-a\) 与 \(mj+a\) 均为 \(p\)-单位。所以 \(v_p((1\pm\xi)_k)=-k\,v_p(m)\)，长度 \(2k\) 时为 \(-2k\,v_p(m)\)。把四个 Pochhammer 因子的赋值代回(1)，立得(2)。Legendre 公式 \(v_p(n!)=(n-s_p(n))/(p-1)=n/(p-1)+O(\log(n+2))\) 给出(3)。证毕。

#### 2.3 前缀共同分母具有同一主率

定义 \(D_n\) 为 \(s_0,\ldots,s_n\) 的最小正整数共同分母。则

\[
v_p(D_n)=\max_{0\le k\le n}\max(0,-v_p(s_k))
=A_{p,m}n+O_{m,d}(\log(n+2)).
\tag{4}
\]

**证明。** 取 \(k=n\) 给下界；对每个 \(k\le n\)，(3)的右侧不超过 \(A_{p,m}n+C\log(n+2)\)，给上界。此处系数随 \(k\) 的 \(O(\log k)\) 误差有统一常数，故最大值不能改变线性主项。

因此仅 \(p\mid m\) 的部分已经具有精确对数费用

\[
\sum_{p\mid m}v_p(D_n)\log p
=B_m n+O_{m,d}(\log(n+2)),\qquad
B_m=8\log m+8\sum_{p\mid m}\frac{\log p}{p-1}.
\tag{5}
\]

这是固定有限坏素数集的精确前缀费用；其他素数尚未计入。对 \(m\ge3\)，\(B_m\ge12\log3>13\)。若 \(m\) 含奇素因子，函数 \(p\mapsto p\log p/(p-1)\) 在 \(p\ge3\) 上递增，最小值来自 \(m=3\)；若 \(m\) 为二幂，则 \(m\ge4\)，相应值至少 \(24\log2>12\log3\)。

**直接后果。** 原 \(z\) 坐标中的 raw Source 不可能满足任何固定纯 LCM 分母类型，也不能仅用固定 \(k^e\) 与有限个 LCM 因子修复。对固定 \(p\)，这些分母的赋值至多 \(O(\log k)\)，而(3)需要线性费用。固定代数乘数 \(c_q(r)\ne0\) 只改变 \(O(1)\) 项。

这里“坏素数只有有限个”不意味着费用与逼近阶数无关。它们的赋值随阶数线性增长。

#### 2.4 复核已有尺度：显式清除全部 \(p\mid m\) 的线性费用

令

\[
C_m=m^8\prod_{p\mid m}p^{\lceil8/(p-1)\rceil}.
\tag{6}
\]

则对所有 \(k\ge0\) 与全部 \(p\mid m\)，

\[
v_p\bigl((k+1)^{2d}C_m^ks_k\bigr)\ge0.
\tag{7}
\]

**证明。** 由(2)，左侧恰为
\(v_p((4k+1)!)-12v_p(k!)+k\lceil8/(p-1)\rceil\)。
利用 \(8v_p(k!)\le8k/(p-1)\le k\lceil8/(p-1)\rceil\)，其不小于 \(v_p((4k+1)!)-4v_p(k!)\)。最后一项非负，因为 \((4k+1)!/(k!)^4\) 为整数。证毕。

所以对缩放芽 \(S_{\xi,d}(C_mz)\)，其前 \(n\) 项在这些坏素数处可以用 \(\operatorname{lcm}(1,\ldots,n+1)^{2d}\) 清分母。**(7)不声称全素数整性；对 \(p\nmid m\) 仍须建立实际 profile。**

此外，在“用正整数 \(C\) 缩放原变量，再要求固定 LCM 型”的范围内，(3)说明必须有 \(v_p(C)\ge8v_p(m)+\lceil8/(p-1)\rceil\)。故(6)在所列坏素数上的整数指数已最小。

### 3. 本轮定理二：固定微分算子不能免费消掉非多项式单源的坏素数主率

**定理2。** 固定 \(P\in K[z,\theta]\)，\(\theta=z\partial_z\)。若 \(PS_{\xi,d}\) 不是多项式，则对 \(p\mid m\) 及 \(\mathfrak p\mid p\)，其第 \(n\) 系数 \(h_n\) 满足

\[
v_{\mathfrak p}(h_n)
=-e_{\mathfrak p}A_{p,m}n+O_{P,m,d,K}(\log(n+2))
\tag{8}
\]

于全部充分大 \(n\)。其前缀共同分母有相同线性率。

**证明。** 把 \(P\) 写成有限和 \(\sum_{j,l}c_{jl}z^l\theta^j\)。因 \(s_n\ne0\) 且 \(s_{n-1}/s_n\) 为 \(n\) 的有理函数，对所有充分大的 \(n\)，存在固定 \(R_P(X)\in K(X)\)，使 \(h_n=s_nR_P(n)\)。若 \(R_P=0\)，则 \(PS\) 的尾项全部为零，输出是多项式，已排除。因此 \(R_P\ne0\)，除有限个整数外分子分母皆非零。

清除 \(R_P\) 系数的固定分母，写成 \(A(X)/B(X)\) 且 \(A,B\in\mathcal O_K[X]\)。非零 \(A(n)\) 的范数为非零整数，各嵌入的大小至多是 \(n\) 的固定幂，故 \(0\le v_{\mathfrak p}(A(n))=O(\log n)\)；\(B(n)\) 同理。于是 \(v_{\mathfrak p}(R_P(n))=O(\log n)\)。结合(3)与 \(v_{\mathfrak p}(s_n)=e_{\mathfrak p}v_p(s_n)\)，得(8)。前缀结论照(4)证明。证毕。

这一定理允许 \(P\) 杀掉原源或将其化成多项式；这种情形不受(8)限制。也不把单源结论自动推广到参数导数与多源聚合的真实约消。原 \(Pa_q\) 若已消除全部源通道，必须单独计算其实际 Taylor 算术，不能沿用本节下界。

### 4. 本轮定理三：指定的单原点、二重反射模板容量至多4

下面是一个明确受限的模板类，非全部 Source 延拓 maps 的分类。

**定理3。** 设 \(\phi:\mathbb D\to\mathbb C\) 全纯，\(\phi(0)=0\)、\(\phi'(0)\ne0\)、\(\phi^{-1}(0)=\{0\}\)，且 \(1-16\phi\) 的每个零点重数均为偶数。则

\[
|\phi'(0)|\le4.
\tag{9}
\]

**证明。** 因圆盘单连通且所有零点为偶重，可取全盘全纯平方根 \(w^2=1-16\phi\)、\(w(0)=1\)。令 \(u=(1-w)/2\)，则 \(\phi=u(1-u)/4\)。由 \(\phi^{-1}(0)=\{0\}\) 可知 \(u^{-1}(0)=\{0\}\)，且 \(u\) 在整个圆盘避开1。

CDT §2.9.5 的 modular lambda 极值性质给 \(|u'(0)|\le16\)：在 \(\Sigma_0=\{0\}\)、\(\Sigma_1=\{1,\infty\}\) 的 Proposition 2.9.3 模板中，\(\lambda'(0)=16\) 是最大值。这里 \(u\) 具有唯一简单零点，故可取原点的一个足够小单叶，使该命题的几何条件成立。因此 \(|\phi'(0)|=|u'(0)|/4\le4\)。证毕。

若额外要求 \(\phi\) 完全避开 \(1/16\)，直接对 \(16\phi\) 应用相同 lambda 极值，得到更强的 \(|\phi'(0)|\le1\)。

#### 4.1 与实际 Source 的关系

对(1)直接用 Gamma 比值或 Stirling 公式得到 \(s_k\sim c_{\xi,d}16^kk^{1/2-2d}\)，\(c_{\xi,d}\ne0\)，所以原点半径为 \(1/16\)。在该点的非整局部指数是 \(2d-3/2\)，与实际系统的二阶反射一致。在一个确实具有非零该分支系数的到达分支上，拉回后亚纯要求穿越重数为偶数。因此(9)覆盖“唯一原点原像，并通过偶分歧统一吸收 source 反射”的模板。

原系统额外 saddle 或其他坏叶只会给这类模板增加条件；不能放宽(9)。但以下两项尚未证明，故不能把(9)提升为任意 source map 的普遍上界：

- 任意合法 map 是否必须只有一个原点原像；
- 在任意新 stem 到达 \(1/16\) 后，实际被使用的所有源分支中是否必有一个非零反射系数。某条到达分支若恰落在反射不变超平面，偶重条件就未必必要。

允许多个原点原像、改用更复杂共同覆盖或用真实换支消去的构造仍在本定理范围之外。

这个限制不能省略。对任意实数 \(T>0\)，令

\[
\phi_T(z)=\frac{e^{Tz}(1-e^{Tz})}{4}.
\]

则 \(\phi_T(0)=0\)、\(|\phi_T'(0)|=T/4\)，而
\(1-16\phi_T=(2e^{Tz}-1)^2\)，所以所有 \(1/16\) 原像均具有偶重分歧，但导数没有统一上界。当 \(T>2\pi\) 时，原点在圆盘内具有多个原像。这个反例只针对几何条件的放宽；它不声称 \(S\circ\phi_T\) 真正全盘单值。是否能沿连接这些原像的实际路径返回全纯源分支，恰是需要另证的 holonomy 问题。

#### 4.2 这个模板类不能支付原 raw Source 的坏素数费用

若用(6)清除固定坏素数的线性部分，缩放后的芽是 \(g(z)=S(C_mz)\)。原合法 \(\phi\) 对应 \(\widetilde\phi=\phi/C_m\)，而

\[
\log|\widetilde\phi'(0)|=\log|\phi'(0)|-\log C_m,
\qquad E(\widetilde\phi)=E(\phi)-\log C_m.
\tag{10}
\]

因此(9)给 \(|\widetilde\phi'(0)|\le4/C_m<1\)（\(m\ge3\)）。任意非负 \(\tau\) 都无法满足最初的正预算条件。这个排除对所有固定 \(d\ge2\)、所有既约 \(0<a<m\)、\(m\ge3\) 成立，且没有把其他素数费用设为负。

对实际秩为 \(r\) 的同坐标函数族，其 archimedean 净量在这个坐标缩放下精确增加 \((r-1)\log C_m\)。这解释了为何 \(C_m\) 虽只依赖固定导子，其 \(C_m^n\) 效应仍不能作为“固定费用”删除。

### 5. 本轮定理四：纯扩域不改变归一化预算

设所有实际 Taylor 系数原在 \(F\)，\(K/F\) 为有限扩张。以 \(\mathfrak D_{F,n}\) 表示一个给定系数前缀的完整分母理想。则

\[
\mathfrak D_{K,n}=\mathfrak D_{F,n}\mathcal O_K,
\qquad
\frac{\log N_{K/\mathbb Q}\mathfrak D_{K,n}}{[K:\mathbb Q]}
=\frac{\log N_{F/\mathbb Q}\mathfrak D_{F,n}}{[F:\mathbb Q]}.
\tag{11}
\]

**证明。** 对 \(\mathfrak P\mid\mathfrak p\)，每个系数的赋值乘 \(e(\mathfrak P/\mathfrak p)\)，取各系数负赋值的最大值与该乘法相容，故有理想延拓式。利用 \(\sum_{\mathfrak P\mid\mathfrak p}ef=[K:F]\)，得到范数式。

同一有限函数族的 \(F(x)\)-独立性在 \(K(x)\) 上保持。证明可将一个给定次数的多项式关系化为系数在 \(F\) 的线性方程，常数扩张不改变秩。若每个 \(K\) 嵌入使用其限制到 \(F\) 的同一 map，则每个 \(F\) 嵌入恰重复 \([K:F]\) 次，故 \(S_K=S_F\)、\(E_K=E_F\)。

因此，把几何定义域从 \(F\) 扩到 \(K\) 不会使实际好嵌入收益自动变大，也不额外平白损失一次域次数。若在 \(K\) 中另造新函数或新 maps，那是新的数学输入，不能援引“扩域本身”取得收益。

固定非零代数乘数同样只改变前缀费用的常数项，故不能消掉(5)。若用代数数 \(c\in K\) 缩放变量，要求 \(S(cz)\) 在 \(p\mid m\) 各处具有纯 LCM 型至少需要
\(v_{\mathfrak p}(c)\ge e_{\mathfrak p}A_{p,m}\)。所有这些有限处的归一化费用仍至少为 \(B_m\)。分歧允许更细的分数指数，不允许免除它们的乘积公式费用。

### 6. 同一函数包的无条件基线支配

这是一个便于使用的形式判据。假设某套 maps 对一个无条件存在的独立 \(r\) 函数族合法，分母费用为 \(\tau_0\)。若某个关系条件下拟使用的另一套函数也只有秩 \(r\)，用相同 maps，且所需费用 \(\tau\ge\tau_0\)，则不存在 CDT 负预算。

证明：若 \(S\le\tau\)，入口已经失败。否则 \(S>\tau_0\)，无条件族给 \(E\ge r(S-\tau_0)\)，从而 \(E-r(S-\tau)\ge r(\tau-\tau_0)\ge0\)。

raw Source、其规范参数导数及所有固定代数微分组合均无条件存在。若最终函数包及其 maps 的合法性只使用这些源输入，不使用原周期关系所带来的新分支消去，那么该函数包本身就是无条件基线，CDT 定理禁止其产生负预算。要逃离这个判据，需要证明关系改变了实际可用 maps、独立秩或真实算术类型中的至少一项。

还可定量表述单嵌入收益：若同秩基线费用为 \(\tau_0\)，只有嵌入集合 \(T\) 的 maps 改变，令 \(\delta S_\sigma\)、\(\delta E_\sigma\) 为其未经平均的变化，则获胜必要条件为

\[
\sum_{\sigma\in T}\bigl(r\delta S_\sigma-\delta E_\sigma\bigr)
>[K:\mathbb Q]\,r(\tau-\tau_0).
\tag{12}
\]

这只是一条必要条件；基线本身可能没有达到它的 CDT 上界，实际要求会更强。

### 7. 本轮确定结论与尚未完成的工作

**本轮补充。** 原 raw Source 的逐阶坏素数赋值、前缀共同分母主率、非多项式单源的固定微分保持主率、指定二重反射模板的 \(|\phi'(0)|\le4\)、该模板支付 raw Source 后不能满足正预算，以及同对象纯扩域的预算不变性。显式坏素数整化 \(C_m\) 与此类费用本身在原 ray 稿中已经存在，本轮仅给单源直接证明并核清范围。

**条件性使用。** 若最终 Source 函数包确实保留某个非零 raw value 源，则本轮费用对该坐标存在；若某个 map 满足定理3的两个全局几何条件，则容量界适用。二者不能未经证明移植到已经消源的 \(Pa_q\) 或所有任意 stem 模板。

**仍未完成。** 原 \(a_q\) 的保周期消源算子及非零性；所有关系方向的实际配对；同一整数 continuation word；关系专属的新共同叶；最终使用函数的实际独立秩；全部 finite-place profile 和严格负预算。

本轮结果缩小了仍可推进的对象：可继续研究真正消除昂贵源通道且保留原周期的 \(Pa_q\)，或越过上述唯一原点/统一二重反射模型的新全局延拓。它没有把剩余接口宣布为已证。

### 8. 核验来源

raw Source 公式见仓库：

- `research/structural-period/source-retraction-20261004/PROOF_ZH.md` §1。
- `research/structural-period/global-transport-20261002/lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md`。
- `research/routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md` §§5–6。
- 已有完整尺度与费用：`research/structural-period/ray-sheet-research/ray-recovery/ACTUAL_RAY_G_FUNCTION_AND_SINGLE_PERIOD_BRANCH_ZH_RECONSTRUCTED.md` §§4、10。


计算复核：对 \(m\in\{3,4,5,6,7,8,9,10,11,12,15,16,25\}\)、所有既约 \(0<a<m\)、\(d\in\{2,5,8\}\)、\(0\le k\le12\) 及 \(p\mid m\)，用 Python 标准库 `Fraction` 从(1)精确构造有理数，检查(2)和(7)，共3822项全部通过。这只复核有限阶公式实现，定理的全阶结论由上文证明给出。


