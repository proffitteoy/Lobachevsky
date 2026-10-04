# Baseline 的固定维 Geronimus 例外通道：全阶恒等式、谱隔离与严格共振反例

2026-10-03。研究稿。只研究真实 baseline

`H_*(x)=F(x)[q(x)^3/(1+q(x)^3)−κq(x)^4/(1+q(x)^4)]`

及其两个实嵌入。旧稿不改；不宣称已经证明此 baseline 的最小奇异值下界。

## 0. 结果与边界

1. 本 baseline 的 whole-cut density 有有限个变号点。利用固定 cusp 的两变量解析展开还能证明：乘一个固定的变号多项式后，得到全支撑正测度，其 density 具有可放松为幂次的下包络。这里“有限”是全阶结构结论；本文没有报出变号点总数或位置的认证数值。
2. 若该多项式为 `P`、`deg P=d`，则原始、未 shifted 的 `n×n` Hankel，包括原 border，精确归约为 `D=d+2` 阶通道。D 与 n、p 无关。无需假设 shifted moment block 可逆，也不需要把 `ν/P` 当作可积测度。
3. 通道给原 determinant 和 `γᵀadj(G)γ` 的完整因子；Chebyshev 归一化后的矩阵除至多 D 个奇异值外，全部有 polynomial 下界。还需单独控制的只有这个固定维通道的定量非退化。
4. 一般的“有限变号、代数系数、同样的初始 jets 和 n=3p²+1”不能排除共振。本文构造第三类 Chebyshev 的严格反例，在无限多个同样的 prime indices 上，原完整 bordered matrix 精确奇异。

因此可用的下一项任务是**本 baseline 的固定维反共振定理**，不是大阶 determinant 扫描，也不是从 signed-weight 的一般性推出最小奇异值下界。

## 1. 把真实 border 编码为一个 polynomial functional

令 `dν=w(t)dt` 为 `zH_*(1/z)` 的实 signed measure，支撑 `E=[−3,3]`。既有 whole-cut 引理给

`μ_j=∫t^j dν=c_(j+2)`, `c_j=[x^j]H_*`,

并有 `c₀=c₁=c₂=0,c₃=1`。定义 polynomial functional

`Λ(f)=∫ [f(t)−f(0)−t f′(0)]/t² dν(t)`。             (1)

被积函数在 t=0 取 removable value，故没有负 moments 或 principal value。显然 `Λ(t^j)=c_j`、`t²Λ=ν`，其中乘法约定为 `(SΛ)(f)=Λ(Sf)`。

对 `r=n−1`，沿既有稿的 Chebyshev 基

`Ψ=(1,tP₀,…,tP_(r−1))`, `P₀=1,P_j=√2T_j(t/3)`，

Gram matrix 正是

`Ã_n=(Λ(Ψ_iΨ_j))=[[0,γᵀ],[γ,G]]`。

所以以下计算始终保留同一个原始 Hankel；没有用 shifted determinant 代换它。

## 2. 本 baseline 的有限变号与幂次下包络

本节使用两项已固定的几何输入：

- `jump/GLOBAL_SHIFTED_SPECTRAL_TV_LEMMA_ZH.md` 的合法 boundary branches、有限实 signed measure 与 cusp 坐标
- `FINITE_PREFIX_GLOBAL_MONODROMY_ZH.md` 的非零 rational-in-q 函数 `FR` 的精确稳定子 `Γ∞`

后一输入说明每个实 cut open component 的 jump 均非恒零。否则在该 component 的某个开子段上下支接合，可在实 cut 中打开一个间隙；围绕该间隙一侧的非空真 cusp 子集的 monodromy 必须固定函数，与精确稳定子矛盾。当前 R 的 q³ 首项非零，两个实嵌入都满足此输入。

### 2.1 固定 cusp 的精确解析类别

在任一个有限 inverse cusp 的任意固定侧，取 cusp uniformizer `q_c`。在必要的固定有限 ramification 后，局部实距离 δ 与 q_c 满足

`q_c=Aδ(1+O(δ))`, `A≠0`，

其倒换是收敛解析的。写 `τ=γζ`，`γ=(a b;c d)`、`c≠0`，则

`W=(cζ+d)^(−1)`，`q_original=e^(2πia/c) exp(−2πiW/c)`。

weight-one modularity 把 F 写成

`F=W^(−1) q_c^α U(q_c)`，

其中固定的 α 为非负有理数，U 在0解析且非零；字符、分支相位吸收入常数。因为 R 有理且非零，

`R(e^(2πia/c)exp(−2πiW/c))`

是 W=0 的非零 meromorphic germ。这一点不同于一般无限 Lambert sum，且不能只由“F 是 Fuchsian”替代。

令 `v=1/logδ`。因为 `log q_c=logδ+常数+解析(δ)`，W 可写成 `v` 乘在 `(δ,v)=(0,0)` 附近非零解析函数。对上下两支取共同 ramification、共同 Laurent 极阶后，真实 density 因而有形式

`w(e±δ)=δ^α v^(−M) H(δ^(1/L),v)`，                 (2)

H 是二变量收敛解析函数，α、M、L 固定。t=0 时额外的 z 因子只改变 α。不同 branch 的幂指数以共同 ramification 对齐；常数相位和 `logδ±iθ` 也已吸收在 H 中。

### 2.2 为什么不存在“无限抵消后才开始”的漏洞

置 `u=δ^(1/L)`，展开 `H(u,v)=Σ_(j≥0)u^j h_j(v)`。若 H 非零，令 j₀ 为最小的非零 coefficient index，再写

`h_(j₀)(v)=a v^k(1+O(v))`, `a≠0`。

在充分小的共同 bidisc 中，其余部分为 `O(u^(j₀+1))`，因此沿 `v=1/logδ`，

`H(u,v)=a u^(j₀)v^k[1+O(v)+O(u|v|^(−k))]`。

最后一项趋0，因为任何正幂 δ 比任何 log 幂衰减更快。因此 (2) 有非零的 `a′δ^β(logδ)^ℓ` 首项。若所有 h_j 都为零，则 H 恒零，jump 在该侧邻域恒零，已被 monodromy 排除。这个论证同时证明沿该曲线代入的唯一性，不能用二维形式级数“可能全抵消”的说法绕开。

结论：每个 cusp 两侧符号最终固定，且存在有限 A，使 `|w(e±δ)|≥cδ^A`。log 的正负幂可通过稍增 A 吸收。

在去掉 cusp 邻域的 compact 上，w 实解析且不恒零，故只有有限个零点；各零点具有有限阶。这证明全 E 上只有有限个 sign changes，而不仅是每个固定 compact 内有限。

### 2.3 正测度的选择：乘 P，不除 P

在每个符号翻转位置置一个 simple root，取整体符号使

`P(t)w(t)≥0`，`η=Pν`。                              (3)

若 cusp 处符号翻转，也放一个根在那里。即使 w 在 cusp 发散，乘 P 仍给有限正测度；`ν/P` 却可能不可积，因此不使用后者。偶数阶零点不必加入 P。两个实嵌入分别选择自己的固定 P。

由上述首项和内部有限阶零点，存在有限集合 Z（包含 cusps、P 的根及 w 的零点）、A≥0、c>0，使

`dη/dt ≥ c dist(t,Z)^A` a.e. on E。                 (4)

η 在 E 的每个开子区间有正质量，特别其正交多项式全阶存在。P 的根未被证明是代数数；本文只把 P 用作 archimedean 工具。

**定性/有效性的区分。** (2)–(4) 是依赖上述固定 branch 和 modular 输入的存在性结论。欲报出具体 d、A、c 或计算某一具体通道，仍需认证全部变号根、cusp leading coefficients 与相应参数。这不是从少量采样自动获得的。另可用 R_an,exp 的 o-minimality 证明定性有限性，但该定理本身不给这里需要的有效常数或反共振。

## 3. 全阶固定维 Geronimus 通道

置

`S(t)=t²P(t)`, `D=deg S=d+2`, `s_D=lc(S)≠0`。

从 (1)、(3) 有精确 functional identity

`SΛ=η`。                                               (5)

令 φ_j 为 η-orthonormal polynomials，leading coefficient `κ_j>0`。对任意 `n≥D` 定义

`E_n(i,j)=Λ(t^i φ_(n−D+j))`, `0≤i,j<D`；              (6)

`F_n(i,j)=Λ(t^i φ_j)`, `0≤i<D, 0≤j<n−D`。

(1) 给这些 entries 完全有限、无奇异积分的公式，例如

`E_n(i,j)=∫ D₀²[t^iφ_(n−D+j)] dν`，

其中 `D₀²f=(f−f(0)−tf′(0))/t²`。可以用正测度三项递推加认证积分评价它，不必计算 n 阶 signed determinant。

取 test basis

`χ=(1,t,…,t^(D−1), Sφ₀,…,Sφ_(n−D−1))`

和另一侧 basis

`Φ=(φ_(n−D),…,φ_(n−1),φ₀,…,φ_(n−D−1))`。

由 (5) 和正交性，精确有

`(Λ(χ_i Φ_j)) = [[E_n,F_n],[0,I_(n−D)]]`。           (7)

两侧都是 polynomial space degree<n 的基。于是：

- `nullity Ã_n=nullity E_n≤D`
- `Ã_n` 可逆当且仅当 `E_n` 可逆
- 没有调用 G 的可逆性，故包含 G 奇异而 border 修复，以及 border 自身再发生抵消的全部情况

## 4. 原 determinant 与 adjugate pairing 的精确因子

先在 monomial basis 记 `A_n=(c_(i+j))_(0≤i,j<n)`。χ 的 coefficient determinant 为

`s_D^(n−D) ∏_(j=0)^(n−D−1)κ_j`；

Φ 的 coefficient determinant 为

`(−1)^[D(n−D)] ∏_(j=0)^(n−1)κ_j`。

对 (7) 取 determinant，得到全阶恒等式

`det A_n = (−1)^[D(n−D)] det E_n`

` / [s_D^(n−D)(∏_(j=0)^(n−1)κ_j)(∏_(j=0)^(n−D−1)κ_j)]`。  (8)

空乘积按1处理。该式在 `det E_n=0` 时仍成立。

原 Chebyshev border congruence 的精确平方 determinant 为

`β_n=2^(−(n−2))(2/3)^[(n−1)(n−2)]`。

故

`det Ã_n = β_n · RHS(8)`，

`γᵀadj(G)γ = −β_n · RHS(8)`。                         (9)

这就是所需 adjugate pairing 的固定维表达。原稿的 `(3/2)^[r(r−1)]` capacity normalization 没有被丢弃。

也可用 monic η-orthogonal π_j、`h_j=∫π_j²dη` 表达：若 `E_n^mon(i,j)=Λ(t^iπ_(n−D+j))`，则

`det A_n=(−1)^[D(n−D)]s_D^(−(n−D))(∏_(j=0)^(n−D−1)h_j)det E_n^mon`。

## 5. 定量谱隔离：只剩至多 D 个真正例外

令 R_n、U_n 为 χ、Φ 在 Ψ basis 中的 coefficient matrices。由 (7)，

`R_n Ã_n U_nᵀ = B_n=[[E_n,F_n],[0,I]]`。             (10)

这是 exact certificate。若 E_n 可逆，

`B_n^(−1)=[[E_n^(−1),−E_n^(−1)F_n],[0,I]]`，

因此

`σ_min(Ã_n) ≥ {||U_n||·||R_n||·[1+(1+||F_n||)/σ_min(E_n)]}^(−1)`。  (11)

所有 norm 都是 Euclidean operator norm。更重要的是，令奇异值按升序排列，由子空间 `z=(0,y)` 上

`||B_n z||²=||F_n y||²+||y||²≥||z||²`

及 min–max，得到

`σ_(D+1)(Ã_n) ≥ [||R_n||·||U_n||]^(−1)`。           (12)

不需要 E_n 非奇异，也不需要控制 F_n。这隔离的是至多 D 个例外 singular directions，不是把整个 indefinite spectrum 假装成正的。

### 5.1 为什么本 baseline 的换基费用仅为 polynomial

(4) 提供一个自足估计。对 degree≤m 的 polynomial f，在达到 sup 的位置附近用 Markov inequality 留下长度 `c/m²` 的区间，那里 `|f|≥||f||∞/2`。从该区间删掉 Z 的有限个更短邻域，仍留下长度 `c′/m²`，且 `dist(t,Z)≥c′/m²`。因此

`∫|f|²dη ≥ c″ m^(−2A−2)||f||∞²`。                 (13)

所以 `||φ_j||∞≤C(1+j)^(A+1)`。

若 `f=a+t g` 在 Ψ basis 中展开，则

`||coeff_Ψ(f)||₂≤|a|+||g||_(L²(arcsine))`

`≤C(1+m)²||f||∞`，

后一式用 `g=(f−f(0))/t` 和 Markov。固定 S 乘法也只产生 polynomial 费用。于是 `||R_n||,||U_n||≤Cn^C`。

从 (1) 和 Markov 再得

`|Λ(f)|≤(1/2)||ν||TV ||f″||∞≤C m⁴||f||∞`，

故 `||E_n||,||F_n||≤Cn^C`。这些 C 对固定 κ、P 不依赖 n。

结合 (11)–(12)：存在固定 C，使

`σ_(D+1)(Ã_n)≥n^(−C)`，

并且若另能证明 `σ_min(E_n)≥n^(−B)`，则 `σ_min(Ã_n)≥n^(−C′)`。

**最后这个 if 不能删除。** 正测度的 regularity 与有限变号只给 bulk bound，不给 E_n 的非退化。

### 5.2 容量规模与固定通道分离

对 η 的 monic extremal norm，把 (13) 与 monic Chebyshev 的 minimax property 合用，可得

`c(1+j)^(−C)(3/2)^(2j) ≤ h_j ≤ C(3/2)^(2j)`。

故 `κ_j=(2/3)^j exp(O(log(j+2)))`。代回 (8)：

`log|det A_n| = [n²−(D+1)n+D(D+1)/2]log(3/2)`

` −(n−D)log|s_D| + log|det E_n| + O(n log n)`，         (14)

其中 det E_n 非零时取 log；零时用 (8) 本身。再乘 β_n 后，n² capacity 项相消，得到

`det Ã_n = exp(O(n log n)) · det E_n`，               (15)

此处 exp(O(...)) 是一个非零实 factor 的绝对值上下界，不是说 determinant 正。

因此任何能抵消原 quadratic capacity scale 的极强 signed cancellation，必须真实出现在这个固定维 E_n 中。`||Ã_n(H_p)−Ã_n(H_*)||=O(e^(−c√p))` 本身没有给 `det E_n` 的下界。

## 5.3 Moving family：同一原 Hankel 的固定维 effective channel

这里把既有 whole-cut TV theorem 真正用在同一个原 determinant 上。对每个实嵌入分别固定 baseline 的 P、η、S、φ_j；不令正测度或换基随 p 改变。

令 `Λ_p(t^j)=[x^j]H_p`，`δν_p=ν_p−ν_*`。因为两族 `c₀=c₁=0`，由 (1)

`(Λ_p−Λ_*)(f)=∫D₀²f d(δν_p)`。

χ_i、Φ_j 的 degree≤n−1，sup norm 由 (13) 至多为 n 的固定幂。对 product 用二阶 Markov inequality，得到

`||(Λ_p(χ_iΦ_j))−(Λ_*(χ_iΦ_j))||₂ ≤ C n^C ||δν_p||TV`。

取 `n=3p²+1`，既有 TV 界给右端 `ε_p=O(e^(−c′√p))`。因此 exact transformed matrix 为

`B_p=[[E_n+δ₁₁,F_n+δ₁₂],[δ₂₁,I+δ₂₂]]`，          (18)

每个 δ-block norm≤ε_p。充分大 p 时，下右 bulk `D_p=I+δ₂₂` 可逆，定义固定 D 阶 Schur channel

`C_p=E_n+δ₁₁−(F_n+δ₁₂)D_p^(−1)δ₂₁`。             (19)

注意 `D_p` 是 bulk matrix，勿与通道固定维数 D 混淆。由 `||F_n||≤Cn^C`，降低一次 c′ 即得

`C_p=E_n+O(e^(−c″√p))`，                            (20)

而 `|log det D_p|≤Cnε_p=o(1)`；它沿 `I+tδ₂₂` 与 I 连通，故实 determinant 为正，`det D_p=1+o(1)`。

精确恒等式为

`det A_n(H_p)=(−1)^[D(n−D)] det D_p det C_p`

` / [s_D^(n−D)(∏_(j=0)^(n−1)κ_j)(∏_(j=0)^(n−D−1)κ_j)]`。  (21)

这是同一个 actual x-Hankel 的全阶归约。finite representative 与完整 source 因 exact jets 给相同 A_n，故同样给相同 transformed matrix 和 C_p。

**(20) 是绝对差，绝不是 `det C_p/det E_n=1+o(1)`。** E_n 可以奇异或极小；此时 effective channel 必须整体保留。bulk 接近 I 的结论不需要 E_n 可逆。

### 5.4 两实嵌入的 quadratic budget 明确集中到通道

用 σ=± 区分 κ 与 −κ，它们可有不同的固定 `P_σ,η_σ,D_σ`。对非零实际 determinants，(21) 和 monic Chebyshev 界给

`log|det A_n(H_p)^+ det A_n(H_p)^−|`

`=2n²log(3/2)+log|det C_(p,+)det C_(p,−)|+O(n log n)`。  (22)

其非零正归一化因子由 (21) 精确指定；若任一通道为零，则直接使用乘积恒等式而不取 log。

所以，仅为了抵消这个 quadratic capacity 增长，两个 fixed-dimensional channels 的乘积就必须具有

`log|det C_(p,+)det C_(p,−)| ≤ −2n²log(3/2)+O(n log n)`

的负规模；任何额外 denominator/height 费用仍须另计。这里 `n=3p²+1`，首项为 `−18p⁴log(3/2)+O(p²)`。

这不是不可能性结论：固定维通道仍可能 exact zero、异常共振或带有本问题特有的强抵消。它把“哪里还需要新机制”从 O(p²) 维 signed matrix 精确缩到了两个固定维通道，并保留了原辅助数的全部 quadratic factor。

## 6. 严格反例：同样的 jets 和 prime 尺寸仍可精确共振

先在 `[−1,1]` 取第三类 Chebyshev 正测度

`dη₀(t)=π^(−1)√[(1+t)/(1−t)]dt`。

令

`V_j(cosθ)=cos((j+1/2)θ)/cos(θ/2)`。

代换 `t=cosθ` 立即验证 `∫V_iV_jdη₀=δ_ij`。特别

`V₃(t)=8t³−4t²−4t+1`。

定义 signed polynomial functional

`Λ₀(f)=8∫f(t)V₃(t)dη₀(t)`。

由正交性及 V₃ leading coefficient8，

`Λ₀(1)=Λ₀(t)=Λ₀(t²)=0`, `Λ₀(t³)=1`。             (16)

令 `ν₀=t²Λ₀`。它是有限 signed measure，只有三个 algebraic sign-changing zeros，且恰对应与本任务一样的 shifted relation 和 single border。所有 moments 都是有理数。

V₃ 的三个根为

`a_j=cos((2j−1)π/7)`, `j=1,2,3`。

当 `n=7k+6` 时，三角公式给

`V_n(a_j)=V_(n+1)(a_j)=(−1)^(k+1)`。

因此

`f_n(t)=[V_(n+1)(t)−V_n(t)]/V₃(t)`                    (17)

是非零 polynomial，degree=n−2<n。对任意 degree g<n，

`Λ₀(f_ng)=8∫[V_(n+1)−V_n]g dη₀=0`。

故原 `n×n` Hankel 有明确 kernel vector，整个 bordered matrix 精确奇异；这是全阶证明，不是 determinant 数值猜测。

取本任务完全相同的尺寸 `n=3p²+1`。凡 prime `p≡±2 (mod7)`，有 `p²≡4 (mod7)`，所以 `n≡6 (mod7)`，(17) 适用。由素数算术级数定理，这样的 prime 有无限多个；单是具体 prime p=5 即已给 n=76 的严格反例，无须计算76阶 determinant。

若要求同样的支撑 `[−3,3]`，取 η₃ 为 η₀ 经 `t↦3t` 的 pushforward，并定义

`Λ₃(f)=(8/27)∫f(t)V₃(t/3)dη₃(t)`。

(16) 不变；kernel 取 `f_n(t/3)`；ν₃=t²Λ₃ 的 support 闭包为 `[−3,3]`。归一化 congruence 不改变奇异性。

**反例的准确含义。** 它不是当前 modular baseline 的反例，也没有否定该 baseline 可存在更特殊的 anti-resonance。它否定的是：仅凭 signed density 有限变号、代数性、同样 jets、全区间支撑和 prime 尺寸，就能推出 polynomial minsv。这里甚至无须 Liouville phase，固定代数相位已发生精确 resonance。

## 7. 本 baseline 尚缺的特定输入

要把 operator-norm baseline approximation 变成实际 determinant 的相对控制，下一步需要：

1. 认证 baseline 的全部 sign changes/cusp 首项，以选择实际 P，并落实 D 与 positive-normalization 常数。不能把 (1,3) 上已知的至少两次变号当成全 cut 的确切 d
2. 对这个 η=Pν 的固定维通道，证明沿 `n=3p²+1` 的非退化或可控例外集，例如 `σ_min(E_n)≥n^(−B)`；或者另给足以压过所需扰动的更弱定量下界
3. 若用 strong asymptotics 将 E_n 化为有限个振荡项，要同时控制主项可能为0的 residue classes、剩余项和 phase 的近共振。κ 为 real algebraic 并不证明变号根、Szegő 相位或相关 elliptic periods 满足所需 Diophantine 下界

若第2项成立，既有根指数 operator perturbation 加 Weyl inequality 即可在充分大 p 时传递 invertibility；而 `n·||δÃ||/σ_min(Ã_*)→0` 进一步给 log-determinant 的相对稳定。所有 capacity 因子仍按 (8)–(9) 保留。

目前严谨结论停在 (8)、(11)、(12)、(14) 和反例 (17)，没有宣布 baseline 全阶非零或完成负预算。

### 7.1 通道维数也有 κ-uniform 的有限上界（定性补充）

在每个 open cut component 写 `w_κ=A−κB`，A、B 分别为两个 elementary baseline terms 的 density。B 非恒零。若 `A/B` 在某区间恒为常数 κ₀，则相应非零 rational `R₃−κ₀R₄` 的 jump 恒零，违反同一稳定子定理。因此

`W=A′B−AB′`

在该 component 非恒零。§2 的两变量解析类别对乘法、加法和 t-微分封闭：`dv/dδ=−v²/δ`，所以求导只改变外面的有限 δ/log 幂，并保留解析 H。

对 B 和 W 再用§2的 leading-term 论证，它们在每个 component 均只有有限个零点。用这些零点分割后，`A/B` 在每段严格单调，故 `A−κB=0` 对任意实 κ 每段最多一个根；分割点中的共同零点和固定 cusps 另加有限数。于是存在与 κ 无关的有限 sign-change 总数上界，从而 D 有 κ-uniform 的有限上界。

此处没有给出该上界的数值，也没有声称 positive-normalization 常数或通道最小奇异值对 κ 一致。即使 κ 有限代数度，后者仍是独立问题。

## 8. 已核对的一手文献

- C. Krattenthaler, *A determinant identity for moments of orthogonal polynomials that implies Uvarov’s formula for the orthogonal polynomials of rationally related densities*, arXiv:2103.03969, 2021，Theorem1、Corollaries2–3、§6。https://arxiv.org/abs/2103.03969 。本文 (7)–(8) 给一个独立线性代数证明，允许 support 内 roots 和原 functional 的 specified jets，不直接套用不收敛的 reciprocal-weight integral
- NIST DLMF §18.5(i), equation18.5.3：V_j 的三角表达。https://dlmf.nist.gov/18.5.E3 。正交性和反例 kernel 已在文中直接验证
- NIST DLMF §19.12：complete elliptic K 在 cusp 附近的 convergent logarithmic series；§19.7 的 continuation。https://dlmf.nist.gov/19.12 ；https://dlmf.nist.gov/19.7 。本文对 FR 的额外 rational-in-q 部分明确使用 meromorphic W-germ，没有把它当作 Fuchsian 解
- L. van den Dries, A. Macintyre, D. Marker, *The elementary theory of restricted analytic fields with exponentiation*, Annals of Mathematics140 (1994),183–205。https://annals.math.princeton.edu/1994/140-1/p05 。只作有限变号的替代定性依据；主证明是§2的 cusp 两变量 leading-term

另见同目录 exact regression script。它只检验低阶代数恒等式和明确 kernel polynomial，不使用大阶 determinant 扫描。
