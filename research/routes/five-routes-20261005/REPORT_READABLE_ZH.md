# 五条路线续推：证明、证书与适用边界（阅读版）

本页是[原始报告](REPORT_ZH.md)的排版阅读版；原稿、程序与冻结结果保持原字节。阅读版恢复 §3 三处受损的带内求和下标，并将一重、二重约消的求和范围显式写为同一素数带；数学含义沿用该节定义。包的来源和本机重放范围见[接入记录](../../../history/docs/five-routes-intake-2026-10-05.md)。当前方法关系见[证明地图](../../structural-period/ACTIVE_PROOF_MAP_ZH.md)，可继续的任务见[推进接口](../../../docs/research-main-direction-action.md)。

日期：2026-10-05。固定仓库版本：`995355a9c74885918bfaeea7ea8a495dbc952b1f`。

本稿记录本轮实际推导和精确计算。一般 Milnor–Lobachevsky 猜想与 N=12 的完整无关性仍未证明。本稿没有改变仓库的 MAIN、BLOCKER，也没有向远端提交。

以下新推导附证明，但尚未经外部独立审定；代码用于核对恒等式、固定实例和明确常数，不承担无限量词的证明。这里没有核查全部历史材料或文献优先权。“新增”均指本轮产生的结果，不宣称它们此前从未出现。

## 结果摘要

| 路线 | 本轮产物 | 尚未完成 |
|---|---|---|
| 原域 m=0 Bézout–Mellin | 对固定合法原 M-step 构造，精确识别全部显示分母范围外的真实分母范数；给出局部边界耦合判据 | 全阶 scalar 分母上界及充分共同理想约消 |
| source / 完整分布耦合 / transport | 按坏节点事件分离反馈，得到新的全指数稳定性判据；新增三组素数对的全部指数家族 | 原周期关系到实际 saddle 的配对、Taylor 算术、合法换叶词和 CDT 全费用 |
| 原 Rodrigues | N=12 可能关系方向的获胜阶，必须有至少约 82.67% 的带内对数素数质量一重约消，至少约 65.34% 二重约消 | 这些平方约消事件在所有阶或某个无限子列上的控制 |
| 饱和内部 / Schur | 同一饱和商获得自身的解析界；固定 N=12 模型的保证衰减率提高到约 23.47285；另给完全有理的有限阶证书 | 同一商的真实分母进入该门槛；没有得到 Jacobi/tensor 的新算术界 |
| Rodrigues × Apéry | 对原有六组阶数配比，覆盖全部非退化整数方向和任意整数仿射混合系数的证书下界均大于 1 | 其他阶数配比、有理/代数整数混合系数，或利用实际符号相消的新误差证书 |

第二、第四条属于正向结构改进。第一、第三、第五条主要澄清并收紧可行机制的边界，不能按“完成一条证明路线”计数。

---

<a id="route1-mellin"></a>

## 1. 原域 m=0 Bézout–Mellin：检查归一化新素数能否自动约消

### 1.1 固定输入

使用仓库 [INTEGRATION_REPORT_ZH.md](../../../research/routes/method-fusion-20261004/INTEGRATION_REPORT_ZH.md) §4 的显式合法正则化输入：

$$
K=\mathbb Q(\sqrt3),\quad M=12,\quad q=(1,-2),\quad
R(t)=-1+3\sqrt3t-t^2,\quad D(t)=t^4-t^2+1,
$$

$$
S(t)=2+3\sqrt3t-t^2-3\sqrt3t^3+3D(t),\qquad
RS\equiv24\pmod D.
$$

这里回到原 M-step 内部，固定边界阶 n=1、滤波参数 m=0；不使用饱和内部。所用正则化多项式明确固定如上，不宣称复刻另一个未读取的冻结数表。

记 λ=24，ρ=R²S/D。由 RS=λ+DH 得

$$
\rho(t)=\lambda\frac{R(t)}{D(t)}+P(t),\qquad P=RH\in K[t].
$$

记 ξ=∫∫(R/D)(xy) dxdy。对 a,b 为 M 的非负倍数，可以完全代数地分离周期。a=b 时有

$$
\iint x^ay^a\frac{R(xy)}{D(xy)}\,dxdy
=\xi+\int_0^1\frac{R(t)(t^a-1)}{D(t)}(-\log t)\,dt.
$$

a≠b 时有

$$
\iint x^ay^b\frac{R(xy)}{D(xy)}\,dxdy
=\frac1{a-b}\int_0^1\frac{R(t)(t^b-t^a)}{D(t)}\,dt.
$$

D 整除 t^M−1，所以右端除 ξ 外的被积式都是多项式。使用 ∫t^k=1/(k+1)、∫t^k(−log t)=1/(k+1)² 即得到精确 K 元素。

用基 (1,x^12,y^12,(xy)^12) 的完整有限部分形成 4×4 矩阵 A⁰，Γ=det A⁰。将最后一项换为 (xy)^12−1 是行列式为 1 的换基；其 1×1 内部行列式为

$$
\Delta=\iint W(xy)\,dxdy,\qquad
W(t)=\frac{(t^{12}-1)^2R(t)^2S(t)}{D(t)},\quad\deg W=28.
$$

因此 b=Γ/Δ 正是上述固定原 M-step 商。矩阵条目所有显示分母只含不超过 29 的素数。

### 1.2 无需分解大整数的完整新素数计算

精确计算得到

$$
\Delta=
\frac{43936897816238284819328}{3027153008674048629375}
-\frac{2164920129}{458057600}\sqrt3.
$$

把 N(Δ) 写成最简有理分数，其正分子为

$$
R_{\rm new}=150819738738130948176790998711171766745102395667.
$$

程序用整数 gcd 精确验证：

$$
\gcd\left(R_{\rm new},\prod_{p\le29}p\right)=1,
\qquad
\gcd\bigl(R_{\rm new},|\operatorname{num}(N\Gamma)|\bigr)=1.
$$

还核对了 Γ、Δ 的实际坐标分母与 R_new 互素。于是，对每个整除 Δ、位于 p>29 上方的素理想，Γ 都是单位。这说明该例的**全部显示分母范围外的真实分母范数恰为 R_new**，其自然对数约为 108.6324145。

这个整数是合数；结论不依赖分解它，也没有把它误称为素数。这里使用有理范数互素作为“没有共同素理想”的充分判据；没有把一般的有理范数 gcd 当成共同理想范数。

该例否定了一个可以直接检查的免费接法：原内部行列式新产生的素因子，不会因为矩阵来自同一 Gram 构造就自动从 Γ/Δ 中消失。它没有给全阶下界，也不排除其他阶发生充分约消。

### 1.3 一般的局部边界耦合判据

这个现象可在任意固定阶精确定位。设在一个离散赋值环中，内部矩阵存在单位补块，经整可逆消元后剩余一个非单位标量 d。完整矩阵可进一步写成边界块 E、耦合列 u,v 和 d。则

$$
b=\det(E-uv^t/d)
=\det E-\frac{v^t\operatorname{adj}(E)u}{d}.
$$

这只是秩一行列式恒等式的局部应用。若 E,u,v 都整、v(d)>0，而 vᵗadj(E)u 是单位，则 b 的极点阶恰为 v(d)，没有约消。若 d 恰为一阶且该耦合量模最大理想为零，则该处没有分母极点。

因此，尝试从内部 Smith 因子得到收益时，还必须检查边界对相应局部核的实际耦合。内部小特征值、正定性和行列式总赋值本身不决定这个耦合量。

**本条停点。** 得到了同对象的新素数成本实例及局部判据；没有建立原商所需的全阶二次分母上界。

---

<a id="route2-coupling"></a>

## 2. source 支线：按坏节点事件分离完整反馈

### 2.1 继承输入

使用 [THEOREM_ZH.md](../../../research/routes/coupled-stability-20261004/THEOREM_ZH.md) 的原对象与完整余切分布核等价。

设 p,r 是不同奇素数，p,r≥5；M=2^e p^a r^b，e,a,b≥1；N=2M=4m。在原系数函数 f:Z/mZ→C 上写

$$
d(c)=f(c)-f(c-1),\qquad
H_1(c)=d(c+1)+3d(c),\qquad
H_3(c)=-3d(c+1)-d(c).
$$

把 H₁(c)、H₃(c) 分别放在指标 4c+1、4c+3。令 ε 为单位指标上 |H| 的最大值，h 为全部指标上 |H| 的最大值。

原稿的矩形引理给出：好节点上的 |d|≤ε/2，坏节点上的 |d|≤5ε/2，且 h≤7ε。坏节点 c 的定义是 4c−1、4c+1 都不是单位。坏节点不相邻。

原完整修正算子为

$$
\mathcal RH=\sum_{i,j\ge0}\frac{H(p^ir^ju)}{p^ir^j},\qquad
\delta_{p,r}=\frac{p+r-1}{(p-1)(r-1)}.
$$

原稿统一使用 7δ<1。本轮把只有少数位置会出现的“7”从普通位置分离。

### 2.2 非单位位置分类

定义 χ₄(u)=1（u≡1 mod4），χ₄(u)=−1（u≡3 mod4）。

**分类引理。** 对奇数指标 u，有：

$$
\begin{aligned}
p r\mid u&\Longrightarrow |H(u)|\le2\varepsilon,\\
p\mid u,\ r\nmid u&\Longrightarrow
 |H(u)|\le\left(2+5\,1_{\chi_4(u)u\equiv2\pmod r}\right)\varepsilon,\\
r\mid u,\ p\nmid u&\Longrightarrow
 |H(u)|\le\left(2+5\,1_{\chi_4(u)u\equiv2\pmod p}\right)\varepsilon.
\end{aligned}
$$

证明：先设 u=4c+1 且 p|u。若 H₁ 所在边接触坏节点，则只能是 c 坏；c+1 坏将要求 u+2、u+4 分别被 p,r 整除，但二者都不被 p 整除，且 r≥5 不能同时整除二者。c 坏恰好要求 r|(u−2)。其余情形两端均好，两个梯度都≤ε/2，故 |H₁|≤2ε。u=4c+3 时对称，唯一例外要求 r|(u+2)。二者统一为 χ₄(u)u≡2 mod r。p、r 互换相同。若 pr|u，两种坏节点条件都不可能，故界为 2ε。证毕。

该分类只使用整除 p,r 的信息，因此不依赖 e,a,b 的大小。

### 2.3 大反馈事件的精确周期

令

$$
L_p=\operatorname{ord}_r(\chi_4(p)p),\qquad
L_r=\operatorname{ord}_p(\chi_4(r)r).
$$

固定单位 u。在纯 p 轨道上，例外条件是

$$
(\chi_4(p)p)^i\chi_4(u)u\equiv2\pmod r.
$$

满足条件的 i 要么不存在，要么恰落在一个模 L_p 的剩余类。因此

$$
\sum_{i\ge1}\frac{1_{\rm exception}(p^iu)}{p^i}
\le\frac{1}{p(1-p^{-L_p})}.
$$

纯 r 轨道同理；i,j 都为正的混合轨道始终处于 2ε 的普通界中。完整无限级数没有截断。

于是得到

$$
\|\pi_U(\mathcal R-I)H\|_\infty\le\beta_{p,r}\varepsilon,
$$

$$
\boxed{\beta_{p,r}=
2\frac{p+r-1}{(p-1)(r-1)}
+5\left(\frac1{p(1-p^{-L_p})}+
\frac1{r(1-r^{-L_r})}\right).}
$$

### 2.4 新稳定性定理

令 η=‖π_U RH‖∞。单位指标上 H=RH−(R−I)H，因此

$$
\varepsilon\le\eta+\beta_{p,r}\varepsilon.
$$

当 β<1 时，

$$
\varepsilon\le\frac\eta{1-\beta},\qquad
h\le\frac{7\eta}{1-\beta},\qquad
\|d\|_\infty\le\frac{5\eta}{2(1-\beta)}.
$$

对原有理 q，继承的余切核等价把 T_M(q)=0 送到 η=0。因此 d=0，f 为常数；原反射条件 f(−c−1)=−f(c) 迫使 f=0，继而 q=0。

所以：**β_p,r<1 时，原 T_M 在有理方向上单射，对全部 e,a,b≥1 同时成立。** 对复函数的范数估计没有被误用成原标量数族在 C 上线性无关。

β≤7δ，因为每条纯素数轨道的例外质量不超过整条轨道质量，而混合轨道只按 2 收费。因此新判据保留原判据覆盖的全部家族。

### 2.5 三组新增家族

当 L_p,L_r≥2，可用更简单的有理上界

$$
\widehat\beta_{p,r}=2\delta_{p,r}
+5\left(\frac p{p^2-1}+\frac r{r^2-1}\right).
$$

| 素数对 | 原 7δ | 新有理上界 β̂ | 精确周期 β，展示用小数 |
|---|---:|---:|---:|
| (11,23) | 231/220 > 1 | 859/880 < 1 | 0.9723484849 |
| (13,17) | 203/192 > 1 | 62/63 < 1 | 0.9808298441 |
| (13,19) | 217/216 > 1 | 709/756 < 1 | 0.9348103164 |

相应 (L_p,L_r) 分别为 (11,2)、(4,6)、(18,12)。得到新增的全部指数家族

$$
M=2^e11^a23^b,\qquad
M=2^e13^a17^b,\qquad
M=2^e13^a19^b,\qquad e,a,b\ge1.
$$

在原来列出的六对中，(11,13)、(11,17)、(11,19) 的新 β 仍大于 1。本方法没有完成它们。

**本条停点。** 这是原 source 局部系数单射范围的真实扩大。T_M(q)=0 和原 Lobachevsky 周期关系为零仍是不同假设。没有因此得到实际 saddle 配对、算术 Taylor 控制、全局合法 word 或 CDT 预算。

---

<a id="route3-rodrigues"></a>

## 3. 原 Rodrigues：获胜需要多少平方约消

### 3.1 限定到 N=12 的可能关系

沿用 `FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md` 的原完整和、真实尾和与固定误差证书。

写 q=(q₁,q₅)。U_q(1)=q₁+q₅。若 q₁+q₅=0 且 q≠0，则

$$
\xi_q=2q_1\Lambda(\pi/6)\ne0.
$$

这由二倍分布恒等式和 Λ(π/6)>0 得到，不依赖待证猜想。因此每个可能关系都满足 t_*=1。

令 T_m=24m+2，考察素数带 T_m/2<p≤T_m。剔除只依赖固定方向的有限坏集；当 m 充分大时，这些固定坏素数不再出现在该带。

令

$$
a_p=\left\lceil\frac{p-2}{6}\right\rceil,\qquad
F_{m,p}=\sum_{j=\max(0,a_p-m)}^{3m}
\binom{3m}{j}\binom{4m+j}{3m}.
$$

这是原完整尾和，不是单项系数。记 τ_p=min(v_p(F_m,p),2)。原逐素理想公式给

$$
\log N\mathfrak d(b_m)\ge
4\sum_{T_m/2<p\le T_m}\log p
-2\sum_{T_m/2<p\le T_m}\tau_p\log p.
$$

该下界不要求 p∤A_m；除以正整数 A_m 不能消掉已经出现的负赋值。

### 3.2 一重和二重约消的分别收费

定义

$$
S_m=\sum_{T_m/2<p\le T_m}\log p,\quad
S_{1,m}=\sum_{\substack{T_m/2<p\le T_m\\p\mid F_{m,p}}}\log p,\quad
S_{2,m}=\sum_{\substack{T_m/2<p\le T_m\\p^2\mid F_{m,p}}}\log p.
$$

则 Στ_p log p=S₁,m+S₂,m，而 S₂,m≤S₁,m≤S_m。素数定理给 S_m=12m+o(m)。

若原固定范数证书在某个无界获胜子列上小于 1，则原双边误差渐近迫使

$$
\log N\mathfrak d(b_m)\le12(\log2)m+O(\log m).
$$

结合分母下界，得到沿该子列

$$
S_{1,m}+S_{2,m}\ge(24-6\log2)m+o(m).
$$

分别利用 S₂≤S₁ 和 S₁≤S，得到必要条件

$$
\boxed{\liminf\frac{S_{1,m}}{S_m}\ge1-\frac{\log2}{4}
\approx0.8267132049,}
$$

$$
\boxed{\liminf\frac{S_{2,m}}{S_m}\ge1-\frac{\log2}{2}
\approx0.6534264097.}
$$

比例按 log p 加权。它们是沿无界获胜子列的渐近必要条件，不能不加误差项地用于任意小阶。

这把“需要稀疏异常阶”具体化了：仅仅找到一些模 p 约消远远不够；必须使该移动带的大部分素数质量发生模 p² 的真实尾和约消。

### 3.3 固定小阶检查的准确作用

只重用已有 m=1,…,6 的范围。该带内，m=1 时发现 p=19 的一重约消，其余这些阶没有发现一重约消；六阶均无二重约消。

这些计算仅核对公式和展示当前尺度，不能外推出所有 m，更不能否定无限稀疏子列。

**本条停点。** 得到平方约消质量的明确门槛，没有证明它在所有足够大阶都不能达到，也没有构造满足它的无限子列。

---

<a id="route4-saturated"></a>

## 4. 饱和内部：同一商的直接解析界

### 4.1 同一个辅助数

固定仓库饱和内部构造的 M,K,q,R,D,S、λ，ρ=R²S/D，W=DS。设

$$
d_n=\max(Mn+\deg(RS)+1,\deg(DS)),\qquad
\mathcal I_n=\frac{D(xy)}{R(xy)}K[x,y]_{\deg_x,\deg_y<d_n}.
$$

边界仍为 (1,x^M,…,x^{Mn},y^M,…,y^{Mn})，s=2n+1。原商 b_n^sat=Γ_n^sat/Δ_n^sat 没有改变。

各嵌入的真实 Schur 补记为 S_n,σ；继承的周期分离恒等式为

$$
\sigma b_n^{\rm sat}=\det(S_{n,\sigma}-\lambda\xi_{q,\sigma}J).
$$

只有指定嵌入假定 ξ_q=0，此处 b_n^sat=det S_n>0。

### 4.2 有理函数的显式 Chebyshev 尾界

D 整除 t^M−1，且在 [0,1] 上为正，所以其根简单且不落在 [0,1]。R/D 是真分式。对每个根 z，置

$$
a_z=2z-1,\qquad
w_z=a_z+\sqrt{a_z^2-1},\quad |w_z|>1,\qquad
\rho_* =\min_{D(z)=0}|w_z|>1.
$$

平方根按 |w_z|>1 选支。若 c_z=R(z)/D'(z)，则 R/D=Σ c_z/(t−z)。由 Chebyshev 生成恒等式

$$
\frac{1-u^2}{1-2xu+u^2}=1+2\sum_{k\ge1}T_k(x)u^k
$$

得到每个极点的展开。用 |T_k(x)|≤1（−1≤x≤1），可构造次数≤ℓ 的实多项式 P_ℓ，使

$$
\left\|\frac RD-P_\ell\right\|_{[0,1]}
\le C_F\rho_*^{-(\ell+1)},
$$

$$
C_F=\sum_{D(z)=0}
\frac{4|c_z|}{|\sqrt{a_z^2-1}|(1-|w_z|^{-1})}.
$$

常数不依赖 ℓ。生成恒等式可参见 NIST DLMF 18.12.7；这里的尾界和后续试探空间估计由上述公式直接推出。

P_ℓ 只用于实 Hilbert 空间的试探和上界；它没有成为辅助数的算术系数。因此无需把这些试探系数带来的扩域计入原辅助数，原矩阵和分母均未变。

### 4.3 逐边界选择试探次数

对边界 x^{Mj}，j=1,…,n，取

$$
\ell_j=d_n-1-Mj,\qquad
v_j(x,y)=\frac{D(xy)}{R(xy)}x^{Mj}P_{\ell_j}(xy)\in\mathcal I_n.
$$

y^{Mj} 对称处理，常数边界取 ℓ₀=d_n−1。所有次数都在原内部截断内。

加权平方误差严格约消为

$$
\rho\left(x^{Mj}-\frac DR x^{Mj}P_{\ell_j}\right)^2
= W(xy)x^{2Mj}\left(\frac RD-P_{\ell_j}\right)^2.
$$

因此其积分至多 K₀ρ_*^{-2(ℓ_j+1)}，K₀=‖W‖∞ C_F²。R 的零点不会造成不可积问题。

Schur 补是边界正交投影残差的 Gram 矩阵。任意上述试探残差 Gram 都不小于它。由行列式单调性和 Hadamard 不等式，

$$
\boxed{\det S_n\le
K_0^{2n+1}\rho_*^{-2[(2n+1)d_n-Mn(n+1)]}.}
$$

充分大 n 有 d_n=Mn+c，其中 c 固定。因此

$$
\boxed{\log b_n^{\rm sat}\le-2M\log\rho_*\,n^2+O_{M,q}(n)
\quad(\xi_q=0).}
$$

这是衰减保证，不声称实际渐近常数恰好等于 2M log ρ_*。

### 4.4 固定 N=12 模型的改善

对第 1 节固定的 R,D,S，有 d_n=12n+7，n≥1。D 的根为 exp(±iπ/6)、exp(±5iπ/6)。最近的 Bernstein 椭圆参数来自 z=exp(iπ/6)：

$$
\rho_*=
\left|\sqrt3-1+i+\sqrt{(\sqrt3-1+i)^2-1}\right|
\approx2.65922705863510,
$$

其中选取使模大于 1 的支。另一对根的实坐标绝对值更大、虚坐标相同，因此椭圆参数更大。

于是

$$
2M\log\rho_*=24\log\rho_*\approx23.47285202656.
$$

原先从旧内部继承的保证为约 7.43756318673。本轮直接利用饱和内部的实际截断，得到约 3.16 倍的二次衰减系数。

### 4.5 完全有理的有限阶证书

还可避免把未定 O 常数留给有限阶验收。

取较保守的椭圆参数 ρ=5/2。对最近极点的标准化坐标 (√3−1,1)，椭圆外条件为

$$
\frac{(\sqrt3-1)^2}{(29/20)^2}+\frac1{(21/20)^2}>1.
$$

例如用 √3<7/4，即得到左端减 1 大于 53719/370881>0。较远两根自动在椭圆外。

四个极点均有 |R(z)|<29/4、|D'(z)|=2√3>3、|√(a_z²−1)|>1、1−ρ_z^{-1}>3/5，所以 C_F<580/9<65。两实嵌入均有 0<W≤7，因此可统一取 K₀=7·65²=29575。

由上一节公式得到，对指定关系嵌入，

$$
\boxed{B_n=29575^{2n+1}(2/5)^{24n^2+28n+14},\qquad
0<b_n^{\rm sat}\le B_n.}
$$

这个保守证书的二次系数是 24 log(5/2)≈21.99097756498。

同一试探估计还在两实嵌入给出

$$
\|S_{n,\sigma}\|\le\operatorname{tr}S_{n,\sigma}
\le\frac{2\cdot29575(2/5)^{14}}{1-(2/5)^{24}}
<0.159<1.
$$

原 Q=3，使用安全周期界 |ξ_q,σ|≤18，λ=24，且 J 为单位置换矩阵。因此另一嵌入有完全有理界

$$
\boxed{C_n=433^{2n+1},\qquad |\sigma b_n^{\rm sat}|\le C_n.}
$$

最终可以直接交给真实分母的同对象验收量是

$$
\boxed{\mathcal Q_n^{\rm sat}
=N\mathfrak d_K(b_n^{\rm sat})\,B_n C_n.}
$$

在原关系假设下，非零整数范数给 1≤Q_n^sat。若能在某阶证明右端小于 1，便排除这个固定关系方向。

### 4.6 仍缺的算术

原报告对这个固定模型给出的粗二次分母常数约 7140.4665，本轮没有把它变成真实分母增长下界，也没有取得足够的共同理想约消。

本轮改善的是同一饱和商的解析输入和有限阶证书。没有计算 n=1 的 364×364 饱和矩阵行列式，没有测出该商的完整真实分母；第 1 节的 4×4 原 M-step 计算不能冒充这里的分母。

整数 Jacobi 和 tensor 是其他对象。本轮没有把这里的 23.47、B_n、C_n 移植给它们。

**本条停点。** 新解析界已建立；同一辅助商的真实分母仍未过关。

---

<a id="route5-fusion"></a>

## 5. Rodrigues × Apéry：从有限系数扫描到全整数系数排除

### 5.1 不改变旧阶数和证书

使用 [fusion_check.py](../../../research/routes/method-fusion-20261004/fusion_check.py) 的原 N=12 端点、同一规范周期和完全有理误差界。

固定 m，Rodrigues 阶为 m，两个 Apéry 阶分别为 n_C=4m、n_E=12m。记两个端点为 b_R(q)、b_A(q)，混合为

$$
b_t(q)=t b_R(q)+(1-t)b_A(q),\qquad t\in\mathbb Z.
$$

沿用原绝对误差证书

$$
\varepsilon_t=|t|\varepsilon_R+|1-t|\varepsilon_A,
\qquad
\Theta_t=N\mathfrak d(b_t)\varepsilon_t(6Q+\varepsilon_t),
\quad Q=|q_1|+|q_5|.
$$

下面排除的是这个证书小于 1，不是证明实际有符号误差不能出现额外相消。

### 5.2 二次域中的全 t 分母下界

先给一个一般引理。对

$$
x=(A+B\sqrt3)/D,\qquad y=(C+E\sqrt3)/D,
$$

令 z_t=y+t(x−y)，t∈Z，且 R=CB−EA≠0。则 z_t≠0，且

$$
\boxed{N\mathfrak d(z_t)\ge\frac D{\gcd(D,R)}\quad(\forall t\in\mathbb Z).}
$$

证明：z_t 的两个整数分子为 A_t=C+t(A−C)、B_t=E+t(B−E)。其 gcd 整除

A_t(B−E)−B_t(A−C)=CB−EA=R。

乘法整基矩阵为 [[A_t,3B_t],[B_t,A_t]]，Smith 因子为

$$
s_1=\gcd(A_t,B_t),\qquad s_2=|A_t^2-3B_t^2|/s_1.
$$

因此

$$
N\mathfrak d(z_t)=\frac D{\gcd(D,s_1)}\frac D{\gcd(D,s_2)}
\ge\frac D{\gcd(D,R)}.
$$

这里 D 不必是最小公共分母；公式对任意共同整数表示成立。R≠0 也排除了某个整数 t 使 z_t=0。

### 5.3 同时消掉关系方向的高度

写 s=q₁+q₅、d=q₁−q₅。原两个构造都有精确分离形式

$$
b_R=\alpha_R s+\beta_R d\sqrt3,\qquad
b_A=\alpha_A s+\beta_A d\sqrt3,
$$

其中四个系数为有理数。取它们的共同分母 D₀，写整数系数 a_R,b_R,a_A,b_A，并令

$$
R_0=a_A b_R-b_A a_R,\qquad g_0=\gcd(D_0,R_0).
$$

对 sd≠0，上一引理和 gcd 不等式给

$$
N\mathfrak d(b_t(q))\ge
\frac{D_0}{\gcd(D_0,R_0sd)}
\ge\frac{D_0}{g_0|sd|}
\ge\frac{D_0}{g_0Q^2}.
$$

原误差界具有

$$
\varepsilon_R=Q\Delta_m,\qquad
\varepsilon_A=k_s|s|+k_d|d|,
$$

其中 k_s,k_d>0 是旧 Apéry Casoratian 尾界的有理系数。因为 max(|s|,|d|)=Q，取

$$
c_m=\min(\Delta_m,k_s,k_d)>0
$$

后，两个端点的误差界都≥c_mQ。再用 |t|+|1−t|≥1，得到对全部整数 t

$$
\varepsilon_t\ge c_mQ.
$$

因此关系方向的 Q² 完全抵消：

$$
\boxed{\Theta_t(q)\ge L_m:=
\frac{D_0}{g_0}\,c_m(6+c_m)
\quad(sd\ne0,\ q\in\mathbb Z^2,\ t\in\mathbb Z).}
$$

这是同时覆盖无界 q 和无界 t 的下界，不是扩大一个搜索框。

### 5.4 原六组阶数的精确结果

所有比较都先用有理整数算术证明 L_m>1，下面的小数只展示其自然对数。

| m | n_C | n_E | log L_m |
|---:|---:|---:|---:|
| 1 | 4 | 12 | 1.7038624232 |
| 2 | 8 | 24 | 17.5360194836 |
| 3 | 12 | 36 | 24.6324112140 |
| 4 | 16 | 48 | 49.8756483779 |
| 5 | 20 | 60 | 48.2028834350 |
| 6 | 24 | 72 | 67.6623730830 |

故在这六组固定配比中，**任意非退化整数方向、任意整数 t，都不能让原绝对误差范数证书小于 1**。

sd=0 的两个方向不需要上述引理：q₁=q₅≠0 是两个正 Lobachevsky 值的同号和；q₁=−q₅≠0 由第 3 节的二倍分布恒等式排除。对 $0<\theta<\pi/2$，Fourier 积分形式 $\Lambda(\theta)=\frac12\sin(2\theta)\int_0^1(-\log t)/(1-2t\cos(2\theta)+t^2)\,dt>0$ 给出上述正性。它们不会成为 N=12 的未知关系。

### 5.5 结论的量词边界

该结果覆盖旧六组阶数，不能外推到所有 m。它只处理保持周期系数为 1 的整数仿射混合 t、1−t；不覆盖一般有理 t、K 中的代数整数 t，或其他阶数配比。

还必须区分赋给误差的上界和实际误差。这里证明的是现有“绝对值相加”证书始终不能获胜；若找到实际同符号/异符号余项之间的额外相消，必须建立新的误差证书，本结论不会自动排除它。

**本条停点。** 扩大原来的整数系数扫描范围没有意义；改进必须改变阶数关系、系数类别或实际误差机制。

---

## 6. 本轮检查与可复算范围

运行：`python checks.py`。

程序需要 Python 3.10+ 与 SymPy；饱和解析常数的展示数值使用 SymPy 环境的 mpmath。结果写入同目录 `results.json`，不会访问网络或修改仓库。

实际检查包括：六对原未覆盖素数对的精确反馈常数、一个完整剩余类周期内的坏节点分类、例外事件的几何级数相位；Chebyshev 核恒等式、次数求和恒等式、ρ=5/2 的有理椭圆外证书、Schur trace 的有理上界；旧六阶 Rodrigues 和 Apéry 端点与尾界重建；全 q、全 t 下界的六项精确比较及少量固定交叉检查；原 M-step 4×4 矩阵行列式的两种精确计算与新素数成本 gcd 证书。

全部程序断言通过。精确输出包含大整数/有理数原值；浮点仅用于展示对数与常数。

未执行：全仓库重放、所有旧证明的独立审定、364×364 饱和行列式、完整全局 source monodromy 数值计算、任何一般猜想的形式化证明。

## 7. 来源和接入位置

固定 commit 下的主要输入：

- [NORMALIZED_PRIME_MASS_ALTERNATIVE_ZH.md](../../../research/routes/normalized-prime-mass-20261004/NORMALIZED_PRIME_MASS_ALTERNATIVE_ZH.md)：原 m=0 商和完整算术费用的范围。
- [THEOREM_ZH.md](../../../research/routes/coupled-stability-20261004/THEOREM_ZH.md)：完整余切核等价、实际 H₁/H₃ 和矩形 7 倍引理。
- [FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md](../../../research/structural-period/third-prime-band-20261003/FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md)：原完整尾和、首活跃带和真实分母下界。
- [INTEGRATION_REPORT_ZH.md](../../../research/routes/method-fusion-20261004/INTEGRATION_REPORT_ZH.md)：饱和内部、显式正则化及继承解析界。
- [fusion_check.py](../../../research/routes/method-fusion-20261004/fusion_check.py)：原混合端点、Apéry 递推、Casoratian 误差、Rodrigues 有理误差证书。
- [NIST DLMF §18.12，公式 18.12.7](https://dlmf.nist.gov/18.12.E7)：Chebyshev 生成恒等式。

按数学归属，第二条应接入完整分布耦合的局部单射范围；第四条应接入饱和内部自身的解析证书；第五条应接入成品融合的精确适用边界。它们均不足以替换 MAIN 或把 BLOCKER 标记为完成。
