# 整 μ 双解的椭圆丛唯一性与局部谱网格的解析插值障碍

相关：[根单位联合边界](QUANTUM_ROOT_UNITY_PAIRING_ZH.md)及[审定](QUANTUM_ROOT_UNITY_PAIRING_REVIEW_ZH.md)、[局部谱投影](QUANTUM_LOCAL_PROJECTORS_ZH.md)及[审定](QUANTUM_LOCAL_PROJECTORS_REVIEW_ZH.md)、[整双解唯一性](QUANTUM_ENTIRE_DOUBLE_INTERPOLATION_ZH.md)及[审定](QUANTUM_ENTIRE_DOUBLE_INTERPOLATION_REVIEW_ZH.md)、[多对数收缩](POLYLOGARITHM_CONTRACTION_ZH.md)及[审定](POLYLOGARITHM_CONTRACTION_REVIEW_ZH.md)。

2026-09-30。本稿已经独立审定，续接局部谱投影构造。

## 0. 新结论与适用域

固定此前 M,k,n,A,C,D,r，D=A+n²−1=C+k 为偶数。取 Im τ>0、b²=τ 的既定分支，以及原积分已核准的合法轮廓/同调延拓域。下述丛论计算对所有 Im τ>0 成立；以实际 I 非零识别唯一解时，使用其已证非零的域，特别包括充分大 ℓ 的 τ=2/ℓ 上侧邻域。

本稿给出比形式网格交换更强的检验：

1. 连续 μ 的两套约化方程，其整函数解空间至多一维。
2. 在原 I 非零处，整双解恰为 c I，c 对 μ 为常数；其 D×D descendant 矩形处处可逆。
3. 根邻域 rank-one 谱投影后的双网格，不能插值成满足两方程的整 μ 函数。障碍是基点矩形秩从 D 降为 1，不需要另假定 Fourier 边界。
4. 直接有限 descendant 延拓仍整且具有 Fourier–Schwartz 边界，却有一个严格非零的 q 方程缺陷积分。该缺陷可明确写出。

这里没有把 C(L) 上简单性移植为解析丛简单性。下面另行计算所有 degree-zero twists 的全纯截面维数，再用 Atiyah 原文的分类。

## 1. 两个一维度椭圆丛

记

q=h²=e^{2πiτ}, Q=H²=e^{2πi/τ}, T=Q^{-1},
L=e^{2πiμ}, V=Q^μ,
a_+(z)=(1+h^{-1}z)^k,
b_+(z)=h^A z^A ∏_{j=0}^{n−1}(1+hq^jz^n)/(1+hz),
a_-(z)=(1+H^{-1}z)^k,
b_-(z)=H^A z^A ∏_{j=0}^{n−1}(1+H Q^{r+j}z^n)/(1+Hz).

两个 b 确是多项式，次数 D，最低次数 A；a 次数 k，常数项1。约化方程为

[a_+(Sτ)−L b_+(Sτ)]f=0,
[a_-(S1)−V b_-(S1)]f=0.                      (DS)

令 A_+(L)、A_-(V) 为首坐标依次是 f,f_shift,… 的 companion 矩阵。常数项1、最高项分别 −Lh^D、−VH^{D+2nr}，故

det A_+(L)=−h^{-D}L^{-1},
det A_-(V)=−H^{-(D+2nr)}V^{-1}.             (detA)

负号不能在 rank D 的单丛层面省略；到 rank D² 的 determinant 时因 D 偶才消失。

在 Xτ=C/(Z+τZ) 上定义

E+: s(μ+1)=s(μ), s(μ+τ)=A_+(L)s(μ),
E−: t(μ+τ)=t(μ), t(μ+1)=A_-(V)t(μ).

矩阵及逆在整个 μ 平面全纯；交叉周期使 cocycle 严格成立。标准 theta automorphy 的 L^{-1} 给 deg E+=1。对 E−* 改用同向格基 (τ,−1)，坐标 z=μ/τ、周期 τ'=−1/τ、nome T，有

s(μ−1)=A_-(V/Q)^t s(μ),

det A_-(V/Q)^t=−H^{2-D-2nr}V^{-1}.

因此 deg E−*=1，rank E+=rank E−*=D。

## 2. E+ 的所有平坦 twist：恰一个截面

任意 degree-zero 线丛可用 μ→1 的乘子1和 μ→τ 的某常数来表示；改变指数 gauge 后，截面可等价写成以下标量 Laurent 问题，c∈C* 任意：

f(L)=Σ_{m∈Z} d_m L^m,
a_+(cq^m)d_m=b_+(cq^{m−1})d_{m−1}.          (R+)

状态各分量用相应 c 的幂重标，故这是整个 flat twist 的截面问题，不只一个选定 character。

### 2.1 共振点计数

a_+ 唯一根为 −h，重数 k，所在 q 轨道为 −h q^Z。

在 z=−h q^m 代入 b_+ 的未约分子，各因子为

1−q^{(n+1)/2+nm+j}.

|q|<1 迫使指数为0，0≤j≤n−1 时唯一解 m=−1、j=k/2。这一根 z=−h^{-1} 正好被 1+hz 约去。因此 a_+ 根轨道与约后 b_+ 的非零根轨道不交。

b_+ 不同非零根若相差 q 的整数幂，比较 n 次方给 j₁−j₂=nN；因 |j₁−j₂|<n，必 j₁=j₂、N=0，且根的单位相位相同。因此所有剩余 b 根各占不同 q 轨道，均简单。

固定 c 后，(R+) 的两侧系数至多出现一个零，而且不会同时来自 a 与 b。无零时 d₀ 任取后唯一决定双边序列。a 在某 m₀ 零时，强制所有 m<m₀ 的系数为0，d_{m₀} 自由；b 在某 m₀−1 零时，强制所有 m≥m₀ 为0，左侧初值自由。每种情形维数均为1。a 的 k 重零不增加固定 c 的自由系数数目。

### 2.2 全 C* 收敛

m→+∞ 时，非零比值为 const·q^{Am}(1+O(q^m))；m→−∞ 时为 const·q^{Cm}(1+O(q^{-m}))。向相应方向迭代得到

|d_m|≤exp[−c₀m²+O(|m|)], c₀>0.

在任意紧环带上 Laurent 级数及其任意导数绝对一致收敛。截面没有隐藏的极点或端点。反过来任一全纯截面都有唯一 Laurent 展开并满足 (R+)。因此

h⁰(Xτ,E+⊗L₀)=1，对每个 L₀∈Pic⁰(Xτ).       (H+)

## 3. E−* 的所有 twist：显式伴随消元

此处不能把 |Q|>1 的发散正向级数当成截面。改用 T=Q^{-1} 的逆向伴随。

若原 dual 标量算子 P=Σ_{j=0}^D p_j(μ) S1^j，p₀=1、p_D=−VH^{D+2nr}，则对偶 companion 截面 z 满足

z(μ−1)=A_-(V/Q)^t z(μ).

消去其分量，令 g(μ)=z_D(μ+1)/p_D(μ)，精确得到

Σ_{j=0}^D p_j(μ−j)g(μ−j)=0.

p_D 全平面无零，消元及反向重构都全纯。用 Sg(μ)=g(μ−1)、SV=T VS，标量算子为

a_-(S)−V b_-(T S).                         (Adj)

在 z=μ/τ 坐标，V=e^{2πiz}，任意 flat twist 的 Laurent 系数满足

a_-(cT^m)d_m=b_-(cT^m)d_{m−1}.              (R−*)

相对于 (R+) 的 m−1 差异来自伴随中的 T S，不能省略。

根轨道检查同样直接：在 z=−H T^m 处，未约 b 因子为

1−Q^{(n+1)/2+r+j−nm}.

唯一可能的交点是 m=1、j=k/2−r，正是被 1+Hz 约掉的 z=−H^{-1}。其余 b 根的 T 轨道互异。因此全部 c 的零系数情形仍各只有一个自由参数。两尾估计分别为 T^{Am²/2+O(|m|)}、T^{Cm²/2+O(|m|)}。所以

h⁰(Xτ,E−*⊗L₀)=1，对每个 L₀∈Pic⁰(Xτ).      (H−*)

### 3.1 不依赖伴随消元的 Serre 对偶交叉核验

也可直接计算 E−。坐标 μ/τ 中的步进 nome 为 Q，|Q|>1。任意 flat twist 的 Laurent 递推为

a_-(cQ^m)d_m=b_-(cQ^{m−1})d_{m−1}.

m→+∞ 的比值由次数差 C 控制，m→−∞ 由最低次数 A 控制；任何非零双边序列在两端分别呈 |Q|^{Cm²/2+O(|m|)}、|Q|^{Am²/2+O(|m|)} 增长，不能是全 C* 全纯函数的 Laurent 系数。共振 a 零只截断负尾，剩余正尾仍增长；共振 b 零只截断正尾，负尾仍增长。a 与 b 轨道不交，不会出现两头都截断的 Laurent 多项式。因此每个 flat twist 的 h⁰(E−⊗L₀)=0。

rank D、degree −1 给 Euler characteristic −1，故 h¹=1；椭圆曲线的 canonical bundle 平凡，Serre 对偶给 h⁰(E−*⊗L₀)=1（将 L₀ 取逆仍遍历全部 Pic⁰）。这与 (R−*) 的直接收敛计算一致。

## 4. 原文分类的准确使用：唯一整双解

一手来源：M. F. Atiyah, Vector Bundles over an Elliptic Curve, Proc. London Math. Soc. (3)7 (1957), 414–452；特别 Lemma15、Theorem5、Theorem7及其Corollary、Lemma22。公开原文 https://math.berkeley.edu/~nadler/atiyah.classification.pdf 。以下应用只概括所需分类事实，不把 degree0 自动等同于稳定。

对 rank D、degree1 的丛 E，若所有 flat twist 的 h⁰ 都是1，则 E 必不可分解：将 E 分成 indecomposable summands。正度 summand 的 h⁰ 等于其度，负度为0；零度 summand 在某 flat twist 后有非零截面。若存在负度 summand，正度总和至少2，矛盾；若存在零度 summand，在使它有截面的 twist 上，正度部分仍贡献至少1，又矛盾。于是只有一个 degree1 indecomposable summand。

(H+)、(H−*) 因而证明 E+、E−* 都是 rank D、degree1 indecomposable（也即该互素情形的稳定丛）。不必额外援引稳定性：Atiyah Theorem7 Corollary 给两个这样的丛相差 degree-zero line twist；Lemma22 给

End(E+)≅⊕_{L₀^D≅O} L₀,

其中 D² 个线丛互异。于是

dim Hom(E−*,E+)≤1，

且任何非零 Hom 必为同构：有非零截面时该 twist 为 D-torsion，Theorem7 Corollary 给丛同构，End 的截面只有标量。

连续双系统 (DS) 的整函数 f 对应矩形

Y_f(μ)_{j,a}=f(μ+jτ+a), 0≤j,a<D.

有

Y_f(μ+τ)=A_+(L)Y_f(μ),
Y_f(μ+1)=Y_f(μ)A_-(V)^t.

故 Y_f 是 Hom(E−*,E+) 的全纯截面。反过来任一这样矩阵，由 companion 首 D−1 行/列的移位恒等式，唯一还原其 (0,0) 整函数及以上矩形。因此

**dim {整 μ 双解}≤1。**                         (U)

在每个已核准 Gaussian 衰减轮廓 C=t_c+dR 的 τ 处，原 I 都不是恒零整函数：取 μ=iξb/d（ξ∈R），则 exp(−2πμt_c/b)I(μ) 是非恒零 Schwartz 核 d F₀(t_c+ds) 的 Fourier 变换。该核不恒零，Fourier 注入性排除全 μ 恒零。因此在全部这样的合法 τ 域，I 张成该空间，Y_I 在每个 μ 都可逆。这是解析丛论的新证明，既不用全局 C(L) 投影禁制，也不用 q/dual 块被假定独立。

### 4.1 比有理禁制更强的全纯投影禁制

Lemma22 同时给 H⁰(End E+)=C·Id。因此若 Π(μ) 在整个 μ 平面全纯，并满足

Π(μ+1)=Π(μ),
Π(μ+τ)A_+(L)=A_+(L)Π(μ),

它必是常数标量矩阵；若又幂等，则只能是0或I。这里无需假设 Π 在 L 上有理。该结论有明确的全 μ 全纯性和1周期性前提；允许极点的 meromorphic projector 及只在离散轨道给出的投影仍不在禁制范围。

## 5. determinant 的额外一致性检验

这里 Δ=det Y 是 D×D 截面矩阵的行列式，不是 rank D² 向量化丛的 automorphy 行列式。左乘/右乘一次 A 只引入一次 det A，因此必须保留两个负号：

Δ(μ+τ)=−h^{-D}e^{-2πiμ}Δ(μ),
Δ(μ+1)=−H^{-(D+2nr)}e^{-2πiμ/τ}Δ(μ).

D−1、D+2nr−1 都为奇整数。因而精确有

Δ(μ)=K(τ) exp{−πi[μ²/τ+(D−1)μ+(D+2nr−1)μ/τ]}, (Det)

其中 K 对 μ 为常数：除去显示指数后是全纯双周期函数。两个奇整数恰好再现上述负号。对 Y_I，由第4节 K(τ)≠0。该式尚未计算 K 的算术性质，也没有给 bounded degree。

## 6. rank-one 谱双网格不能整插值

取 LOCAL_PROJECTORS 的充分大 ℓ、固定分支 Π₀(ε)，并取上半 τ 平面的足够小根邻域，使其收敛。原过滤值 Jₓ 非零保证 I 不是零解；故上述矩形 Y_I(m₀) 可逆。

原投影网格在 j=0、a=0,…,D−1 的 q-state 矩形正是

Y^x₀=Π₀(ε)Y_I(m₀).

它的秩恰为1。假如存在一个整 μ 函数 f，在全双网格上取这些投影值并满足 (DS)，则第4节给 f=cI。非零初始矩形排除 c=0，而 cY_I 的秩是 D，与 rank Y^x₀=1 矛盾。因此

**该 rank-one 投影双网格没有满足原连续双系统的整 μ 插值。** (NoEntire)

此结论不否定每个固定网格坐标的 ε 收敛 germ，也不否定形式双网格相容；它准确识别了被这些条件遗漏的 μ 解析边界。特别不可能再要求同一插值继承原 Fourier–Schwartz/Gaussian 条件。

## 7. 直接整延拓的实际非零缺陷积分

设首行多项式

pε(z)=e₁ᵗΠ₀(ε)(1,z,…,z^{D−1})ᵗ，
fε(μ)=pε(Sτ)I(μ)=∫C Fμ(t)pε(u)dt，u=e^{2πbt}.

它是整 μ 函数；固定有限次指数乘子不破坏两端 Gaussian，所以在原 Fourier 参数线上仍有相应 Schwartz 性质。它保持 dual 方程，因为 μ→τ 不改变 V。但它只匹配基点 j=0 的 a 方向数据，尚不匹配整张运输网格。

令 Jμ(t)=(1+h^{-1}u)^k Fμ(t)。原确切准周期给 Lb_+(u)Fμ(t)=Jμ(t+ib)。加权条带消除了所有原 k 阶极点；p 是整函数且仅增加指数线性项，端部仍衰减。因此

**P_+^red fε(μ)=∫C Jμ(t)[pε(u)−pε(u/q)]dt。** (Def)

沿合法 C=t_c+dR，把 μ 取在使 2πμd/b 纯虚的直线上，除去明确 t_c 因子后，右端是一个 Schwartz 函数的 Fourier 变换。Fourier 注入性说明 (Def) 恒零，当且仅当 pε(u)−pε(u/q) 在 C 上恒零，继而由解析恒等原理为零多项式。|q|<1 时这等价于 pε 为常数。

p₀ 确不是常数：已证 Jₓ≠0 给 e₁ᵗΠ₀(0)≠0。若它是常数行，幂等性强制该行为 e₁ᵗ。再由 Π₀Mℓ=−xΠ₀ 得 e₁ᵗMℓ=−xe₁ᵗ，故 −x=(Mℓ)₁₁∈Q(ζℓ)。但 (ℓ,M)=1，Q(ζℓ)∩Q(ζM)=Q，而上半本原 M 根 x 非有理，矛盾。故根邻域内至少一个非恒定系数保持非零。

所以 (Def) 在整个足够小的上侧根邻域，都是非零的整 μ 函数。不能据此宣称它在每个指定 μ 点非零；结论是候选连续 q 方程不成立。

## 8. 结论范围

真正失败的是：把固定 companion 的 rank-one 全阶网格谱分量解释成保持连续 μ 整性的实际双量子周期。失败有两种相互一致的证据：所有整双解的矩形必须满秩；直接 finite-descendant 整延拓又有明确非零的 q 缺陷积分。

允许 μ 极点的亚纯插值、Stokes/扇区解或带额外除子的连接仍可能存在；本稿未将其排除，也没有赋予它们原物理 Fourier 边界。要保留目标 rank-one 分量，至少必须放松 μ 整性或某一连续方程，而不能只援引格点双递推交换。

源稿指纹记录审定版本；路径与行文整理后的副本指纹见本目录 MANIFEST.sha256。
