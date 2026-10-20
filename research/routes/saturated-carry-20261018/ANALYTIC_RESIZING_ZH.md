# 线路③审查：任意线性截断的饱和商、投影源整性与全参数证书障碍

日期：2026-10-18。审查基线为 `c1415b65b05e3f5e670587fd0ad5226419b377ad`。本稿为本次本地推导，经数学交叉复核；不主张文献优先权。

**状态：没有完成 Milnor 猜想的证明。** 已核查固定饱和商的关系到范数链，并给出一族允许内部次数小于边界次数的新辅助数及其完整二次算术账本。一个显式投影公式避免把新交叉列错误地当作整列。对这族新商，任意固定正截断比例与现有双变量逐列近似证书仍有严格正预算；即使将内部实行列式换成精确的双弧正弦主项，结论也成立。

## 1. 已读取和核对的输入

- `AGENT.md`、`README.md`、`docs/problem.md`、`research/status.md`；
- `proof/MAIN.md`、`proof/BLOCKER.md`；
- `research/routes/mellin-constructions.md`；
- `research/routes/method-fusion-20261004/INTEGRATION_REPORT_ZH.md`；
- `research/routes/continuation-20261005/REPORT_READABLE_ZH.md`；
- `research/routes/core-arithmetic-20261005/REPORT_READABLE_ZH.md`。

现有固定对象的身份没有发现错误：固定原实数域 K、偶分母 M、整数方向 q，以及 R,D,S∈O_K[t]，满足 D 首一、D|(t^M−1)、R 与 D 互素、RS≡λ mod D、λ>0，所有实嵌入的 D,S 在 [0,1] 严格正。令 Z=RS、W=DS、ρ=R²S/D。原商的边界固定为 B_n=(1,x^M,…,x^{Mn},y^M,…,y^{Mn})。

原来的 d_n=Mn+deg Z+1 保证交叉列的 Hilbert 投影整性。它不属于 Schur 非零性或周期保持所必需的条件。因此可以定义下面的新商，但必须重新计费。

## 2. 任意线性截断的新饱和商

固定 τ>0，令 d=d_n=τn+O(1) 为整数，最终满足 d≥max(deg W,deg Z+1)。令 V_d 为两个变量次数均小于 d 的完整矩形多项式空间。采用内部 (D/R)V_d 和原边界 B_n，构造其完整有限部分矩阵 A^0_{n,d}、内部矩阵 G_d，并定义

$$
b_{n,d}=\frac{\det A^0_{n,d}}{\det G_d}\in K.
$$

此商一般不同于旧 d=Mn+degZ+1 的商。

### 2.1 周期身份和非零性

内部权为 W，交叉权为 Z；两者都是多项式权，故均无周期。边界未变，因此对每个实嵌入 σ，仍有

$$
\sigma b_{n,d}=\det(S_{n,d,\sigma}-\lambda\xi_{q,\sigma}J),
$$

其中 S 是真实 Schur 补，J 为原边界的对称置换矩阵。只在指定嵌入假定 ξ_q=0。

边界与内部的线性独立性不依赖 d 的大小。若 RB+Dp=0，则由 gcd(R,D)=1 得 D|B。取 D 的任意根 ζ 并代入 y=ζ/x，因为 ζ^M=1，B 变为系数互异的 Laurent 单项式 1,x^{Mj},x^{−Mj} 的线性组合，故所有边界系数为零，然后 p=0。于是所有实嵌入的完整真实 Gram 正定、内部 Gram 正定；关系假设给 b_{n,d}=det S>0。

### 2.2 其他嵌入仍只支付 O(n)

固定 σ，ρ_σ 在 [0,1]² 有统一上界 C_σ。对边界多项式 f=c_0+u(x)+v(y)，由 (a+b+c)²≤3(a²+b²+c²) 得

$$
\int|f|^2\le3\left(|c_0|^2+\frac\pi M\|u\|_{\ell^2}^2+\frac\pi M\|v\|_{\ell^2}^2\right).
$$

这里一变量 Hilbert 核 1/(i+j)、i,j≥1 的算子范数至多 π：取 Schur 权重 i^{−1/2}，用递减函数的求和积分比较得到 ∑_{j≥1}[(i+j)√j]^{−1}≤π/√i。对 1/[M(i+j)+1] 用逐项绝对值比较即可。

因此边界 Gram 的算子范数被固定常数 T_σ 控制。S≤边界 Gram，且 ||J||=1，故 |σb_{n,d}|≤(T_σ+|λξ_{q,σ}|)^{2n+1}。该估计没有要求 d≥Mn，没有将关系传播至其他嵌入。

### 2.3 指定嵌入的二次解析率

沿用已核对的乘积 Bernstein 椭圆。令

$$
\gamma_M=1+2\sin\frac{\pi}{2M},\quad
\varrho_M=\gamma_M+\sqrt{\gamma_M^2-1},\quad
1<\rho<\varrho_M,\quad
\alpha_\rho=\frac{1+(\rho+\rho^{-1})/2}{2}.
$$

R(xy)/D(xy) 在闭乘积椭圆附近解析。对每个边界项 x^{Mj}R/D，矩形 Chebyshev 截断到 V_d 的误差至多 C_ρ α_ρ^{Mj}ρ^{−d}。按原证明的 Schur 最小能量与 Hadamard 不等式，得到

$$
0<b_{n,d}\le K_\rho^{2n+1}\rho^{-2(2n+1)d}
\alpha_\rho^{2Mn(n+1)},
\qquad
\limsup\frac{\log b_{n,d}}{n^2}
\le-\mathcal C(\tau,\rho),
$$

其中 C(τ,ρ)=4τ logρ−2M logα_ρ。该式对所有 τ>0 成立；C>0 时才提供衰减。τ=M 时恢复旧商的保证率。临界椭圆只允许 limsup 或 ε 损失。

Chebyshev 试探系数只用于指定实 Hilbert 空间中的变分上界，不进入代数矩阵的定义，因此没有扩充 K 或改变辅助数。

## 3. 新的精确投影整性引理

令 P_d 为标准 L²[0,1] 到次数小于 d 的正交投影。若 m<d，P_dx^m=x^m。若 m≥d，则

$$
P_dx^m=
\frac1{\binom{m+d}{d}}
\sum_{i=0}^{d-1}(-1)^{d-1-i}
\binom{d+i}{i}\binom mi\binom{m-i-1}{d-i-1}x^i.
\tag{3.1}
$$

特别地，全部幂系数的分母整除 binom(m+d,d)。

**证明。** 设 P_dx^m=∑c_ix^i，正交条件等价于 1/(m+j+1)=∑c_i/(i+j+1)，j=0,…,d−1。取

$$
F(z)=\frac1{z+m+1}-\sum_{i=0}^{d-1}\frac{c_i}{z+i+1}.
$$

它在 z=0,…,d−1 为零，比较 z=−m−1 的留数给

$$
F(z)=\frac{\binom md}{\binom{m+d}d}
\frac{\prod_{j=0}^{d-1}(z-j)}{(z+m+1)\prod_{i=0}^{d-1}(z+i+1)}.
$$

再取 z=−i−1 的留数，并使用
d binom(d−1,i)binom(m,d)/(m−i)=binom(m,i)binom(m−i−1,d−i−1)，得到 (3.1)。

令 z_0=deg Z，并对 m≥0 定义

$$
e_{m,d}=\begin{cases}
1,&m+z_0<d,\\
\binom{m+d}{d}\prod_{a=1}^{z_0}(m+d+a),&m+z_0\ge d.
\end{cases}
$$

若 d>z_0，则二维 Hilbert 投影 P_d⊗P_d 将 Z(xy)x^m 投影为 ∑_a Z_a(P_dx^{m+a})y^a。上述 e_{m,d} 清掉它的全部系数分母，因为对 0≤a≤z_0，binom(m+a+d,d) 整除 e_{m,d}，直接由相邻二项式系数比值验证。y^m 的源列同理。该结论是逐个实际交叉列的整性，未假定未截断投影仍恒等。

## 4. 全部有限处的完整整数化

设 H=C_d⊗C_d 为连续 Hilbert 参考，Q=H^{-1}G_d。沿用已证末 w 列引理，w=deg W，令

$$
\ell_d=\binom{2d}{d}\prod_{j=1}^{w-1}2(2d+2j-1),
$$

并令 T 为每个张量因子的末 w 列乘 ℓ_d 的对角变换。则 QT 为整矩阵、detT=ℓ_d^{2wd}。

原边界有限部分的显示分母由固定整数乘 lcm(1,…,2Mn+O(1))² 清除；交叉矩的显示分母不超过 d+Mn+O(1)。取固定 c_q 和

$$
t_n=\max(2Mn,d+Mn)+O_{M,q}(1),\qquad
a_n=c_q\operatorname{lcm}(1,\ldots,t_n)^2.
$$

令 E 为边界列的整数对角变换：常数列乘1，每个 x^{Mj}、y^{Mj} 列乘 e_{Mj,d}。引理3保证 H^{-1}CE 整。于是

$$
U=\det(QT),\qquad
V=\det\left[\operatorname{diag}(a_nI_s,H^{-1})
A^0_{n,d}\operatorname{diag}(E,T)\right]
$$

均属于 O_K，并有严格恒等式

$$
b_{n,d}=\frac{V}{a_n^s\det(E)U},\qquad
\mathfrak d(b_{n,d})=
(a_n^s\det(E)U)
(V,a_n^s\det(E)U)^{-1}.
\tag{4.1}
$$

U 非零无条件成立；V 非零在原关系假设下成立。这里保留 U 的全部新素理想、交叉列新增分母以及所有小素数。没有把两个不同内部空间的分母混用。

令
F(u,τ)=(u+τ)log(u+τ)−u logu−τ logτ，并定义

$$
J_M(\tau)=\begin{cases}
2\displaystyle\int_{\tau/M}^1F(Mx,\tau)\,dx,&0<\tau<M,\\
0,&\tau\ge M.
\end{cases}
$$

Stirling 公式及 Riemann 求和给 logdetE=J_M(τ)n²+o(n²)。阈值附近仅 O(1) 个源列，额外固定次数乘积总共 O(n logn)；它们不改变二次主项。

若 0<W_σ≤B_σ，则完全粗分母上界的二次主系数为

$$
\mathcal A_B(\tau)=
4r\max(2M,M+\tau)+rJ_M(\tau)
+4rw\tau^2\log2+\tau^2\sum_\sigma\log B_\sigma.
\tag{4.2}
$$

τ=M 时恢复旧完整上界 8rM+4rwM²log2+M²∑logB_σ。τ<M 时新增 J_M 已完整计入；没有退回三次清分母。

## 5. 加入精确内部实主项后的全参数障碍

采用仓库既有 `research/routes/parity-denominator-20261004/CONTINUOUS_HILBERT_SMALL_COLUMN_CERTIFICATE_ZH.md` §9 的双弧正弦实主项（本次独立复核，不列为新定理），设 X,Y 独立服从 [0,1] 的弧正弦分布，并记 I(W)=ElogW(XY)。对每个固定正多项式 W，

$$
\log\det Q=d^2I(W)+O_W(d).
$$

故 (4.2) 中 ∑logB_σ 可以换成 ∑I(W_σ)，记所得系数为 A_I(τ)。由于 (4.1) 的分母估计仍丢弃实际共同理想，此处准确讨论的是该整数化上界证书。

### 5.1 乘积弧正弦对数势下界

单一弧正弦分布满足 Elog|X−z|≥−log4。可由 z−(1+cosθ)/2 对 e^{iθ} 的二次多项式和 Jensen 公式直接证明；等号在 z∈[0,1] 成立。条件于 Y 后，

$$
E\log|XY-z|=E\left[\log Y+E_X\log|X-z/Y|\right]
\ge-2\log4=-4\log2.
\tag{5.1}
$$

若 S 次数 b、最高系数 S_b 非零，则逐根分解给 ∑_σI(S_σ)≥log|N(S_b)|−4rb log2≥−4rb log2。

令 a=degD≥1。D 首一且全部根在单位圆，故对 0≤t≤1，|t−ζ|≥1−t。再由 1−XY≥1−X 得 I(D_σ)≥−2a log2。因而

$$
\kappa:=4rw\log2+\sum_\sigma I(W_\sigma)
\ge2ra\log2>0.
\tag{5.2}
$$

### 5.2 任意 τ 的明确正差额

因为 J_M≥0，且 logα_ρ>0，

$$
\mathcal A_I(\tau)-\mathcal C(\tau,\rho)
\ge8rM+2ra\log2\,\tau^2-4\tau\log\varrho_M
\ge8rM-\frac{2(\log\varrho_M)^2}{ra\log2}>0.
\tag{5.3}
$$

最后的严格正性例如由 M≥4、r,a≥1 及 γ_M<2 得到：logϱ_M<arcosh2<√2，右端大于32−4/log2>0。该粗正下界已覆盖所有允许固定参数，不依赖数值搜索。

**因此，仅把内部改为 d≈τn，重新完整清整，并同时使用现有逐列 Chebyshev/Hadamard 解析界，即使算入精确内部实主项，也不能使所写范数上界趋零。** 结论只限制这张证书，没有断言实际分母满足同样下界，没有断言所有新商失败，也没有排除更强解析消去、完整共同理想抵扣或不同整数化。

### 5.3 更强结论：假设边界与交叉源清整全部免费，仍然失败

本小节使用实际原周期源的额外输入：其约分分母 D 是不同的非实圆分二次因子的乘积，a=degD=2s_q≥2。这个条件由 `mellin-constructions.md` 的“新二维族：原域正则化”输入给出。仅凭“D 首一、D|(t^M−1)、D 在 [0,1] 正”不能推出 a≥2，例如 t+1 满足那三个较弱条件；因此这里明确写出所用实际源结构。

即使将 A_I 中的整项 4r max(2M,M+τ)+rJ_M(τ) 删去，只留下内部固定列清整及其精确实行列式项 κτ²，所得乐观差额仍严格为正。具体地，固定任意合法 ρ，令 t=logρ、s_ρ=sinh²(t/2)。有 α_ρ=1+s_ρ、0<s_ρ<sin(π/(2M))，并且 t²=4asinh²√s_ρ≤4s_ρ、logα_ρ≥s_ρ/(1+s_ρ)。因此

$$
\begin{aligned}
\kappa\tau^2-\mathcal C(\tau,\rho)
&\ge2M\log\alpha_\rho-\frac{4t^2}{\kappa}\\
&\ge2M\log\alpha_\rho-\frac{2t^2}{ra\log2}\\
&\ge2s_\rho\left[\frac M{1+s_\rho}-\frac4{ra\log2}\right]>0.
\end{aligned}
\tag{5.4}
$$

严格正性来自 raM log2≥8log2>4(1+sin(π/8))。最后一个纯常数不等式可以完全有理认证：sin(π/8)<383/1000，且 log2>693/1000，由 log2=2∑_{k≥0}[(2k+1)3^{2k+1}]^{−1} 的前四项已足够。于是 2log2−1>386/1000>sin(π/8)。

这一加强版本同时覆盖所有固定 τ>0 与全部合法 ρ，不只覆盖临界椭圆参数。它表明障碍已存在于此固定列清整的内部费用中。仍然不能将该上界证书的正费用当作真实分母的下界；只有实际共同理想、另一种清整方式或更强解析估计才能改变它。

## 6. 真正未完成的命题

对固定对象，在关系假设下已有非零 b_{n,d} 和全嵌入估计。整数范数矛盾需要同一无限子列满足

$$
\log N\mathfrak d(b_{n_j,d_j})
<\mathcal C(\tau,\rho)n_j^2-\varepsilon n_j^2.
$$

该实际分母估计仍未证明。现有材料没有从唯一指定实关系推出足够的有限处共同理想条件。第5节进一步说明缩小矩形内部这一具体参数自由度本身没有闭合现有证书。

## 7. 可审查的交付边界

公式 (3.1)、完整整数化 (4.1)、二次列源费用 (4.2) 及包含既有精确 I 的全参数障碍 (5.3)–(5.4) 是本次推导，未核查文献或仓库全部历史中的优先权。它们具有一般 M 的量词，未增加特例作为证明替代。本稿没有使用有限 n=1 的 6467 位分母来推断渐近失败。

`check_projection.py` 以标准库 Fraction 精确执行了 1476 个投影正交矩恒等式、1476 个投影系数清整检查及 30380 个实际高次源列系数清整检查，并以有理数认证 log2>693/1000、sin(π/8)<383/1000 等所用常数。结果保存为 `projection_checks.json`，全部通过。有限检查核对公式实现；任意阶结论的依据仍是正文证明。

## 8. 对并行 Smith 推导的独立审读

已完整审读同目录 `LOCAL_SMITH_ZH.md`。其 §§2–5 的所有素数投影格上界、中央进位带完整负谱以及全负质量主项推导通过独立数学检查：

- 高次 Legendre 块 T=pU 的全部条目赋值由 p²>2(d+w) 和进位区给出；U 的三角对角元为单位。
- 前 w 系数子式的节点差 (j−i)(2d+i+j+1) 在指定区间不被 p 整除，故值域分裂 V⊕x^wV_{d−w} 确为整直和。
- 输入和值域使用不同整基合法；R_w=I 保证两个 p^{−1} 混合首块为单位。p^{−2} 首块消元对其余部分只作整修正，完整负谱为 −2:w²、−1:2w(d−w)，没有丢掉其他负层或假定正层为零。
- 端点例外素数确实整除给出的固定宽度 B_{d,w}；所有小素数和固定坏素数均由投影格上界付费，故 E_−=4rwlog2·d²+O(d^{3/2}logd) 的全部有限处论证完整，不需要素数定理。
- §6 的精确质量恒等式和 §7 的固定标量规范变换亦一致。N12 粗统一责任系数 6305.191979174343 及其减去31.0255170968143后的6274.166462077529与计算一致；这些小数仅作展示。

该审读支持并行稿的实际数学推导。它没有将负质量定理改写成真实 标量分母下界或充分约消结果。
