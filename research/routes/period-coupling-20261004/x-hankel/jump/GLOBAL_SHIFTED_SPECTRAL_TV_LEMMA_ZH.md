# 正向接口：二阶 shift 后的全 cut 实 signed measure 与根指数 TV 衰减

2026-10-03。此稿延续本目录实 jump 引理，适用于真实 `F,q(x)`，不依赖纯 q-Hankel 低秩压缩。旧包不改。

## 主引理

令 `E=[−3,3]`，在既有合法主分支上定义

`K_m(x)=F(x) q(x)^m/(1+q(x)^m)`, `m≥2`，

`B_m(z)=z K_m(1/z)`。

则存在**与 m 无关**的常数 `C,c>0`，使得：

1. `B_m` 是 E 外的 Cauchy transform

   `B_m(z)=∫_E dν_m(t)/(z−t)`，

   其中 ν_m 是有限实 signed measure，且绝对连续；其 density 为

   `dν_m(t)/dt=−[B_m(t+i0)−B_m(t−i0)]/(2πi)`。

2. 对每个 `n≥0`，

   `∫_E t^n dν_m(t)=[x^{n+2}]K_m(x)`。

3. 全 cut 的 total variation 满足

   `||ν_m||TV ≤ C m⁻¹ exp(−c√m)`。                         **(TV)**

这是真实全 cut 估计，包括五个 cusp inverse locations `−3,−1,0,1,3` 的邻域。它不是仅在去 cusp 的固定 compact 上成立。

`m≥2` 的限制确保 `B_m(z)=O(z⁻¹)` 于 infinity；本任务实际使用 `m≥3`。未 shifted 的 `K_m(1/z)/z` 在 z=0 可能不属于有限测度的 Cauchy transform，本稿不偷跳这一可积性问题。

## 1. 所有 cusps 的统一两项估计

设 `E₀={−3,−1,0,1,3}`。固定 E₀ 的充分小、互不相交邻域。在其中一个 cusp `e` 的任一侧，记 `δ=|t−e|`，`u=log(1/δ)`。存在统一 `a,C₀>0`，使实际上下 boundary branches 都满足

`−log|q(1/(t±i0))| ≥ a/(1+u)`，                         **(Q)**

`|t F(1/(t±i0))| ≤ C₀(1+u)`。                          **(F)**

### (Q) 来自 cusp uniformization，不是假设 unit disk 的边界正则性

`x(τ)` 是 `X₀(12)` 的 degree-one Hauptmodul，cusps 映到 `0,±1/3,±1,∞`。每个有限 inverse location 对应一个固定 rational cusp lift `a₀/c₀`。取 `γ∈SL₂(Z)` 将 ∞ 送至该 lift，令 `τ=γζ`，cusp width 为 w。沿选定 boundary branch，

`q_c=e^{2πiζ/w}`, `t−e=A q_c+O(q_c²)`，`A≠0`。

所以 `Im ζ=(w/(2π))u+O(1)`，且所选 branch 的 `Re ζ` 有界。精确恒等式

`Im τ=Im ζ/|c₀ζ+d₀|²`

给 `Im τ` 与 `1/u` 同阶，从而 (Q)；若 lift 是 ∞，则 `Im τ` 与 u 同阶，仍给同一较弱下界。只涉及有限个 cusps、两侧和固定 branches，故可统一常数。这里不要求 m-dependent modular lift。

在各 cusp 邻域外，inverse branch 可以跨实轴局部延拓到上半 τ-plane，所以 `|q|≤r₀<1`。

### (F) 由共同 Legendre 方程的全部局部指数给出

使用 `F=(2/π)K(λ)`，`λ=16x³/[(1−x)³(1+3x)]`。任意 continuation 都是同一个二阶 Fuchsian equation 的局部解。其在 `λ=0,1` 至多 log 增长，在 `λ=∞` 为 `λ^{-1/2}` 乘至多一次 log。换回 x：

- `x=1/3`：λ−1 一阶零，F 至多 log
- `x=−1`：λ−1 三阶零，F 至多 log
- `x=−1/3`：λ 一阶 pole，F 为 `O(δ^{1/2}(1+u))`
- `x=1`：λ 三阶 pole，F 为 `O(δ^{3/2}(1+u))`
- `x=∞`，即 inverse `t=0`：λ 一阶零，F 至多 log；乘 t 后反而更小

因此没有被漏掉的负实局部指数，(F) 在五处都成立。这一步也说明 z² shift 是安全的统一可积化操作。

## 2. 证明根指数 total variation

对任意 complex q、`|q|<1`，写 `ε=−log|q|`，有

`|q^m/(1+q^m)| ≤ 1/(e^{mε}−1)`。

对 `s>0`，

`1/(e^s−1) ≤ e^{−s/2}/s`，

因为 `2sinh(s/2)≥s`。由 (Q)、(F)，每一个 cusp 邻域的 density 绝对值积分至多

`(C/m) ∫_(u₀)^∞ (1+u)² exp[−u−am/(2(1+u))] du`。

置 `v=1+u`。使用

`v+am/(2v) = v/2+[v/2+am/(2v)] ≥ v/2+√(am)`，

得到

`≤(C/m)e^{−√(am)}∫_(1+u₀)^∞ v²e^{−v/2}dv`。

积分是固定常数。cusp 邻域外的 contribution 是 `O(r₀^m)`，也能吸收到 `Cm⁻¹e^{−c√m}`。有限相加即得 (TV)。

注意该论证对分母 `1+q^m` 没有假设相位不接近 pole；三角下界 `1−|q|^m` 已覆盖全部相位及所有 m。

## 3. Cauchy 表示的 contour collapse

主分支 `B_m` 在 `C\E` 全纯，并在 infinity 为 `O(z^{1−m})`。固定 m，在任一 cusp 小圆上，(Q)、(F) 给

`B_m=O_m((1+|log δ|)²)`。

严格地说，沿小圆的同类估计来自同一 cusp-coordinate sector，而非只从实 boundary 外推。于是小圆 contour contribution 为 `O_m(δ log²δ)→0`；z=0 处还有一个有利的 z 因子。两侧 density 的绝对值可积已由第 2 节得到。

因此从大 contour 缩到整条 E，五处小圆贡献全部消失，给出主引理中的 signed-measure Cauchy representation。实 Taylor coefficients 和上下 Schwarz reflection 使 ν_m 为实 signed measure。对 infinity 展开 `1/(z−t)` 得 moment identity。

## 4. 真实完整 one-witness source 的全局谱逼近

对完整 `H_p`，定义其二阶 shifted Cauchy transform

`B_p(z)=zH_p(1/z)=∫_E dν_p(t)/(z−t)`。

同一估计允许对 Lambert sum 在 TV norm 中绝对求和：每个 integrator m 的系数至多 `m⁻²`，其 elementary exponent 为 3m 或4m。写 `ν_base` 为 `F R₁(q)` 的二阶 shifted measure，则保留指标除1外均至少 p，且 delayed source 有 exponent 3Dm，因此

`||ν_p−ν_base||TV ≤ C_κ p⁻²e^{−c√p}+C D⁻¹e^{−c√D}`。       **(A)**

例如第一项由

`Σ_(m≥p) m⁻² · (Cm⁻¹e^{−c√m}) ≤ C'p⁻²e^{−c√p}`

直接得到；这里可降低 c 以统一 3m、4m 的因子。第二项来自

`Σ_(m≥1) m⁻² · [C(Dm)⁻¹e^{−c√(Dm)}] ≤ CD⁻¹e^{−c√D}`。

`|c_p^rep|≤4` 已包含于常数。这些是 whole cut 的 TV estimates，不仅是 local density bounds。

有限代表 `Ĥ_p` 的 measure 记为 `ν̂_p`。其两个高层分别直接给

`||ν̂_p−ν_base||TV ≤ C_κ[p⁻³e^{−c√p}+p⁻⁶e^{−cp}]`。       **(B)**

完整 source 与有限代表的差只含 integrator `m>Z=2p²` 及 delayed term，故

`||ν_p−ν̂_p||TV ≤ C_κ Z⁻²e^{−c√Z}+CD⁻¹e^{−c√D}`

`                   = O_κ(p⁻²e^{−c' p})`。                 **(C)**

因为 `Z<D≤2Z`，c′可取固定正数。另一方面，两者的前 N jets 精确一致，所以该 signed difference 的前 `N−1` 个 moments 精确为0，即 `∫t^j d(ν_p−ν̂_p)=0` 对 `0≤j≤N−2`。TV 小和这些 exact null-moment 条件同时成立，没有使用原 period relation。

结合 (B)、(C)，对本任务的完整 one-witness family 还可把 (A) 加强为

`||ν_p−ν_base||TV ≤ C_κ[p⁻³e^{−c√p}+p⁻²e^{−c'p}]`。       **(A-sharp)**

这使原 relation 的作用更清楚：它改变完整 source 极薄 cusp layer 的 continuation，但在这个 shifted spectral norm 下，完整 source 仍与同一 finite representative 指数接近。该差对实际 Hankel 所见 moments 是严格零，而不只是近似零。

## 5. 回到同一个未 shifted x-Hankel：精确单 border 恒等式

令 `c_n=[x^n]H_p`，`μ_n=∫t^n dν_p=c_(n+2)`。本族有 `c₀=c₁=c₂=0`、`c₃=1`。

原实际矩阵 `A_s=(c_(i+j))_(0≤i,j<s)` 可以不丢任何 entry 地写为

`A_s = [[0, bᵀ],[b,M]]`，

`M=(μ_(i+j))_(0≤i,j<s−1)`，

`b=(c₁,c₂,…,c_(s−1))ᵀ=(0,μ₀,μ₁,…,μ_(s−3))ᵀ`。

于是全阶精确恒等式为

`det A_s = −bᵀ adj(M)b`。                              **(Border)**

这在 M 奇异时仍成立；不需要擅自除以 `det M`。当 M 可逆时才可改写为 `−det(M)bᵀM⁻¹b`。

因此二阶 shift 不必被假装成原 determinant 相等：主引理给真实 moment block M，(Border) 精确保留原辅助数。后续若用正交化、relative Hankel 或 signed-weight Christoffel 结构，可以直接以这个 border 为算术和解析接口。

## 6. 同尺寸实际 Hankel 的显式 Chebyshev 归一化与 operator-norm 逼近

令 `r=s−1`，取 `P₀(t)=1`、`P_j(t)=√2 T_j(t/3)`，其中 T_j 是第一类 Chebyshev polynomial。令 T 为把 monomial basis `(1,t,…,t^(r−1))` 换成 `(P₀,…,P_(r−1))` 的下三角矩阵。记

`G=TMTᵀ`, `γ=Tb`, `Ã_s=[[0,γᵀ],[γ,G]]`。

这是同一原矩阵的显式 congruence，`Ã_s=diag(1,T)A_s diag(1,Tᵀ)`。其 entries 为

`G_ij=∫P_i(t)P_j(t)dν_p(t)`，

`γ_j=∫Q_j(t)dν_p(t)`, `Q_j(t)=[P_j(t)−P_j(0)]/t`，

其中 Q_j 在 t=0 取 removable value，`Q₀=0`。后一式使用 `c₁=0`，逐项展开就得到准确的 border，而非引入负 moments。

在 E 上 `|P₀|≤1`、`|P_j|≤√2`。另外

`sup_E|Q_j|≤j` 对 j≥1 成立。

一个自足证明是置 y=t/3。当 `|y|≥1/j`，`|T_j(y)−T_j(0)|/|y|≤2j`；当 `|y|≤1/j` 且 j≥2，用 `|T_j'(y)|≤j/√(1−y²)≤2j/√3`。乘 `√2/3` 后，两段均小于 j；j=1 直接验证。

所以任意两个这样的 signed measures 之差 ε=`||δν||TV` 给

`||δG||₂≤(2r−1)ε`，

`||δγ||₂≤[Σ_(j=1)^(r−1)j²]^{1/2}ε≤r^{3/2}ε`，

`||δÃ_s||₂≤(2r−1+r^{3/2})ε`。                         **(Op)**

取本任务 `r=3p²`，代入 (A-sharp)，得到**维数随 p² 增长的同一实际 matrix**与 baseline 对应 matrix 满足

`||Ã_s(H_p)−Ã_s(FR₁)||₂ = O_κ(e^{−c''√p})`。            **(Actual-op)**

这比逐个 monomial moment 乘 `3^n` 更强；不需要 baseline inverse，因此也没有偷用其 condition number。full-source 与 finite representative 的这两个同尺寸 matrices 则因 exact null moments 而完全相同。

### determinant 的 normalization 费用明确保留

`P_j` 的 leading coefficient 是 `2^(−1/2)(2/3)^j`（j≥1），故

`(det T)²=2^(−(r−1))(3/2)^(−r(r−1))`。

因此同一个原辅助数严格为

`Δ_p^x = 2^(r−1)(3/2)^[r(r−1)] · det Ã_s`

`      = −2^(r−1)(3/2)^[r(r−1)] · γᵀ adj(G)γ`。          **(Exact-scale)**

这一正的 quadratic capacity factor 不能因 operator-norm 逼近很好而被删除。特别，(Actual-op) 不自动控制 determinant 的 relative error：还需 baseline 的小奇异值、adjugate 与 border pairing 的实际估计。

## 7. 尚未取得的负预算

主引理是新的正向全局工具，不是 determinant decay theorem。由 TV 差只能粗得

`|δμ_n|≤3^n ||δν||TV`。

实际 n 达到 `N−2≈6p²`，这个 `3^n` 或任意更精细的 polynomial-basis conditioning 不能免费删去。同样，baseline moment block 的 determinant、inverse 或 adjugate 有其自身费用；原对象是 (Border)，不是只有 perturbation 的 determinant。

所以这项结果没有把 `e^{−c√p}` 当成能压过 `exp(O(p² log p))` 的最终负预算。它提供的是此前只有 fixed-compact 界时缺失的 **whole-cut signed-measure topology、根指数谱衰减、exact unshifted-Hankel border bridge，以及随维数增长仍成立的 operator-norm baseline approximation**。下一项确切缺口是 (Exact-scale) 中 baseline bordered matrix 的 determinant/小奇异值结构，而不是再次增大数值 determinant。

## 复核范围与来源

模主分支、Hauptmodul 与 F 归一化沿用冻结文件 `arch/HANKEL_CAPACITY_Q_MODEL_AND_RAMIFIED_COORDINATES_ZH.md` 及共同 Legendre 身份；本目录 companion 稿给出 `(1,3)` 上可直接计算的 jump 与变号证明。标准 elliptic connection normalization 已核对 NIST DLMF 19.7、20.9、23.15；原 Eichler/Lambert source见 Zagier §§5–6。

本引理的 cusp estimates、积分不等式、TV 求和和 border identity 在文内独立证明，不依赖猜测的正测度、未经认证的 determinant 数值或 pure-q 有限秩。
