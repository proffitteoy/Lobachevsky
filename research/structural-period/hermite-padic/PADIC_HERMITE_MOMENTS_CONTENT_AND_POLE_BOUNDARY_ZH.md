# Hermite L₂ 矩的有限处：兼容分布、一阶损失、统一坏素数 clearing 与真实 pole 边界

2026-10-01。原创有限处续稿，待独立复核。只在本目录写本地数学稿及原创标准库 QA；无远端写入，无第三方代码执行。**本文不证明实际 rational Hankel 的正内容增益或原 conjecture。**

## 0. 可以使用的结果

固定原非零整数 q，不扩大其零关系。对新 Hermite polynomial functional

    L̃(t^e)=m_e=(2e+1)(−1)^e μ_(2e)

得到：

1. 候选 ball weights `z^a/(1−z^(p^r))` 确实兼容；n>0 的矩是 **+Li_(−n)(z)**，零次矩是 `1+Li₀(z)`。反字母配对后额外的1消掉，得到原 μ_n
2. 除唯一可能的 pure prime-power conductor prime 外，原 μ_n 来自整数值 bounded p-adic measure。新的 m_e 则是该 measure 经 `x↦−x²` 后的一阶导数 functional；一般不能称为 bounded measure。一个全 r 的整数值 polynomial 测试精确达到 v_p=−r
3. 对 M=p^a 的坏素数，新的因子2e+1恰消掉 Bernoulli 定义中的除数。**所有 m_e 的全局共同 clearing 与 e 无关**：可取 M（M为prime power），其余M取1
4. falling-factorial 基及与实际平方节点相配的 monic D_i 基给真正的 polynomial Hankel 正内容；`t^dD_N(t)^6` 的 numerator 也有明确的 factorial 内容
5. 这些 positive-content 结论不能直接用于仍有 D_J poles 的实际 rational family。N=d=0 时，其 X^h 系数恰为±1，给出一个严格反检
6. 第3项的 **clearing** 可以合法用于实际 rational family 的 integer polynomial quotient，把作者的保守 certificate 改成 `H̃_M Δ_J L_(MJ)²`。这不等于把第4项的 content 移过去

另给 y=Mz 的完整 normalization：若同时把 functional 除以 M²以恢复 pole coefficient `X−H_(Mj)`，原 determinant 与 scaled determinant 相差明确的 `M^(2h(d+5N))`。分析尾率中的 M 因此不能被称为免费消失。

## 1. 对象、已审输入及去重

实际 family 在

`../lobachevsky-hermite-weighted-poles/HERMITE_COMPATIBLE_POLES_AND_PAID_GRAM_POSITIVITY_ZH.md`

正文 SHA256 为 `076fc53d8b2ea61e464196784a8e892f92ff46fb08e39e4b269bcd1ad042e10b`。本目录另一份独立审稿 `HERMITE_FUNCTIONAL_AND_SQRT_LOCALIZATION_INDEPENDENT_REVIEW_ZH.md` 已单独认证其实积分、O(√h) 正定化、full-rank X coefficient 与原保守 clearing；该认证不覆盖本文的新 finite-prime 推导。

还读过已审 `BISECTOR_POLYNOMIAL_PART_CONDUCTOR_CONTOUR_ZH.md` 的 Mom/H_M(d)、原 periodic-functional 及其审稿、相关 Hankel arithmetic/finite-distribution 材料。非prime-power 的原 Abel moments 整性及旧 conductor bounds 已有；本文不把它们重复记为新结果。新增的是明确 p-adic measure、Hermite 导数的实际整数值损失、坏素数上的 degree-independent 新 m_e clearing，以及 square-node polynomial content 与 rational-pole 的分界。

固定 M≥3、ζ=ζ_M、E=Q(ζ)、K=Q(ζ+ζ⁻¹)，原整数方向 q 的下标为 primitive 上半圆 I。令 δ=ζ−ζ⁻¹、

    c(k)=Σ_(b∈I)q_b(ζ^(bk)−ζ^(−bk))/δ∈O_K，
    μ_n=δ⁻¹Σ_bq_b[Li_(−n)(ζ^b)−Li_(−n)(ζ^(−b))]。

n=0也按 Li₀=z/(1−z) 定义。对每个有限 place 用 v_𝔭(p)=1。下面任何 algebraic Galois/embedding 操作只作用于这些代数 coefficients，绝不作用于未知实 period 的数值零。

## 2. 兼容 ball weights 与正确的矩符号

先取一个单位根 z，假设其 prime-to-p 部分的阶大于1。对 N=p^r、0≤a<N，定义

    ν_z(a+NZ_p)=z^a/(1−z^N)。                         (2.1)

因 z^N 的 reduction 不是1，分母在所选 p-place 是单位。几何和严格给

    Σ_(j=0)^(p−1) z^(a+jN)/(1−z^(pN))=z^a/(1−z^N)。

所以这是兼容的、有界的有限 clopen distribution。对 locally constant functions 先定义积分；uniform continuity 与 weight 的统一范数界使 step-function 逼近的积分 Cauchy，唯一延伸到连续函数。这里**没有**假设 x↦z^x 是 Z_p 上的连续 character；在 prime-to-p 阶情形，那种解释通常不成立。

有限几何生成式是

    Σ_(a=0)^(N−1) z^a e^(aT)/(1−z^N)
       =[1−z^N e^(NT)]/[(1−z^N)(1−ze^T)]。

对每个固定 T 次数取系数，N→0 p-adically，而分母保持单位。故

    ∫x⁰dν_z=1/(1−z)=1+Li₀(z)，
    ∫x^n dν_z=Li_(−n)(z)， n≥1。                     (2.2)

正号由实际分母 `1−z^N` 决定；若换成 `z^N−1` 才会整体反号。

## 3. 反字母配对的局部整性，含 mixed conductor primes

只要 M 的 prime-to-p 部分大于1，定义

    η_q=δ⁻¹Σ_b q_b(ν_(ζ^b)−ν_(ζ^(−b)))。             (3.1)

零次矩中的1成对相消，所以对所有 n≥0：

    ∫x^n dη_q=μ_n。                                  (3.2)

即使 δ 不是所选 p 处的单位，也不能只粗除 δ 后停下。先通分，令 z=ζ^b：

    ν_z(a+NZ_p)−ν_(z⁻¹)(a+NZ_p)
     =[(z^a−z^(−a))+(z^(N−a)−z^(−(N−a)))]
          /[(1−z^N)(1−z^(−N))]。                    (3.3)

共同分子的每一反对称项除以 δ，都是整数 Chebyshev 值，位于 O_K；共同分母是所选 p 处的单位。因此

    η_q(a+NZ_p)∈O_(K,𝔭)， ||η_q||≤1。                (3.4)

这是**局部**整性。不能把尚未通分的某个 numerator 宣称全局可被 δ 整除，也不能声称每个 ball weight 都全局整。例如 M=6、p=2、N=2、a=0、q=1 时，配对 weight 是1/3，是2-adic单位但不是全局代数整数。

如果 M 不是 prime power，(3.4) 对每个 p 都适用，包括 p|M。如果 M=p₀^a，只排除 p=p₀。前一情形的 μ_n∈O_K 与旧已审 Abel recurrence 的结论一致；这里提供额外的 measure structure，而不是新的 integrality 优先权。

在 pure conductor prime p₀ 上，(2.1) 的分母最终为0，不能继续使用它。原 μ-functional 的 formal Amice transform 是

    δ⁻¹Σ_b q_b[(1−ζ^b(1+T))⁻¹−(1−ζ^(−b)(1+T))⁻¹]。

其非零 poles 位于 T=ζ^(±b)−1，模为 `p₀^(−1/φ(M))<1`，不同 active letters 的 poles 不抵消。故它不可能是 bounded measure 的 Amice series：若是，binomial moments 有界，收敛半径至少1。这个失败针对原 μ-measure；新 m_e 在该处改用第5节的不同 Volkenborn representation。

## 4. 新 Hermite functional 是实际一阶 distribution

对允许 (3.1) 的 p，令 ρ_q 为 η_q 在 `t=−x²` 下的 pushforward measure。对每个 polynomial F，

    L̃(F)=∫ [d/dx(xF(−x²))]dη_q
          =∫[F(t)+2tF′(t)]dρ_q。                    (4.1)

在 F=t^e 上恰为 `(2e+1)(−1)^e μ_(2e)`，因此与作者的新 functional 的 polynomial part 完全相同。

令 F 的 degree≤d，且 F(Z_p)⊂O_(K,𝔭)。Newton 展开

    F(t)=Σ_(k=0)^d a_k binom(t,k)， a_k∈O_(K,𝔭)

由 a_k=Δ^kF(0) 得到；反向由非负整数的稠密性和连续性成立。生成函数求导给

    [binom(t,k)]′=Σ_(j=1)^k (-1)^(j−1)binom(t,k−j)/j。

定义 `ℓ_p(d)=floor(log_p d)`（d=0时取0），则

    v_𝔭(L̃(F))≥−max(0,ℓ_p(d)−v_p(2))。              (4.2)

这是全部 coefficients 上可用的线性界：若 polynomial input 另带 formal parameters，且每个 parameter coefficient 都满足相同整数值条件，逐 coefficient 应用即可。它不是对未知 period 定义 p-adic valuation。

### 4.1 损失真实存在：全 r 的反例，而非有限扫描

固定 k≥1 且 μ_(2k)≠0。这样的 k 可取≤#supp(q)：若前 t 个正偶矩均为0，在 `s=cosh z−1` 变量下，对 t 个不同分母 `1−cosθ_b+s` 作 Vandermonde 即迫 q=0。

取一个允许 (3.1) 的奇 prime/place，使 μ_(2k) 为单位。令

    N=p^r， F_r(t)=t^(k−1)binom(t,N)， r≥1。

F_r 在 Z_p 上整数值。导数恒等式给，作为整数值函数，

    p^r[binom(t,p^r)]′≡(-1)^(p^r−1) mod p。

其余导数项及 p^rF_r 项都在 p 中，故

    p^rL̃(F_r)
      ≡2(-1)^(p^r−1)(−1)^k μ_(2k) mod p，
    v_𝔭(L̃(F_r))=−r。                                (4.3)

所以一般不能把 L̃ 称为 bounded measure。对固定非零 q，排除有限个 odd primes 后，单位条件在各 place 均成立。2-adic 的 (4.2) 是安全界，不声称最优；原 measure 的偶对称可能给进一步消去。

## 5. pure conductor prime：Volkenborn 的正确 normalization 与统一 clearing

现在 M=p^a。此时 c(x) 可以在 Z_p 上按 x mod M 定义为 locally constant 函数；这只使用 p-power 周期，不涉及前述 prime-to-p character 误用。

对 polynomial f，定义 Volkenborn integral

    I_V(f)=lim_(r→∞)p^(−r)Σ_(x=0)^(p^r−1)f(x)。

它在 monomial 上等于 Bernoulli 数 B_j，约定 B₁=−1/2。按 M 个余类分开，并用 c(0)=0，有

    μ_n=−I_V[x^(n+1)c(x)]/(n+1)，
    L̃(F)=−I_V[x c(x)F(−x²)]                          (5.1)
          =−M⁻¹Σ_(b=0)^(M−1)c(b)
               I_V[(b+Mx)F(−(b+Mx)²)]。

这个 representation 与 good-prime 的 bounded-measure derivative 是不同的局部构造。

### 5.1 一个无需完整 von Staudt 定理的基本界

对每个 j，整数幂和 `Σ_(x=0)^(p^r−1)x^j` 被 `p^(r−1)` 整除。可按 r 归纳：把 x 写成 b+tp^(r−1)，零次展开项由归纳假设给因子 p，所有高次项至少含 p^(r−1)。Faulhaber 恒等式除以 p^r 后趋于 B_j。因此

    pB_j∈Z_p，所有 j≥0。                             (5.2)

这也包括 p=2及 j=1，不依赖未核的 denominator cancellation。

### 5.2 新 m_e 的 denominator 不随 degree 增长

直接展开 Bernoulli polynomial，或用 (5.1)，得到

    M m_e=(-1)^(e+1)Σ_(b=0)^(M−1)c(b)
       Σ_(j=0)^(2e+1)binom(2e+1,j)B_j b^(2e+1−j)M^j。 (5.3)

j=0项整；j≥1时 `v_p(M^jB_j)≥aj−1≥0`。故 `Mm_e` 在 conductor prime 整，且在其它 primes 由第3节已经整。于是全局可取

    H̃_M = M， M为prime power；
    H̃_M = 1， M不是prime power；
    H̃_M m_e∈O_K，全部 e≥0。                          (5.4)

这是比旧 μ_(2e) 的 degree-dependent certificate 更强的、针对新因子2e+1的结论。它不是最简 denominator 主张。

### 5.3 坏素数的整数值 polynomial 界

由有限求和 `Σ_(x=0)^(N−1)binom(x,j)=binom(N,j+1)`，有

    I_V(binom(x,j))=(-1)^j/(j+1)。

若 G 是 degree≤D 的整数值 polynomial，则 `v_p(I_VG)≥−floor(log_p(D+1))`。对于 degree≤d 的 F∈Int(Z_p)，(5.1) 内每个 polynomial 的 degree≤2d+1且仍整数值。因此

    v_𝔭(L̃(F))≥−a−floor(log_p(2d+2))。                (5.5)

对整数系数 F，(5.4) 给更好的 degree-independent `≥−a`。不能把这个有界 monomial clearing 等同于整个 Int(Z_p) 上的 bounded measure。

## 6. 真正的 polynomial Hankel content

以下矩阵严格指

    H_h=(m_(i+j))_(0≤i,j<h)，

不含 rational poles，也不含 X。det 可为0；内容结论不冒充非零性。

### 6.1 通用 falling-factorial 基

令 F_i(t)=(t)_i=i!binom(t,i)。该 monic basis 与 monomials 之间是整数 unimodular 换基。对允许第3节 measure 的 p，写

    v_i=v_p(i!)， ℓ_i=floor(log_p i)（ℓ₀=0），
    d_i=max(0,ℓ_i−v_p(2))。

由 (4.1) 的 product rule，

    v_𝔭 L̃(F_iF_j)≥v_i+v_j−max(d_i,d_j)。             (6.1)

因此 determinant 至少满足

    v_𝔭(det H_h)≥2Σ_(i<h)(v_i−d_i)。                 (6.2)

令 L_i=lcm(1,…,i)，L₀=1。相应整数内容为

    C_h^(fall)=Π_(i<h)[i!/(L_i/gcd(L_i,2))]²。        (6.3)

若 M 非prime-power，(6.3) 可在全部 primes 使用，故 `det H_h/C_h^(fall)∈O_K`。若 M 为prime power，只在非conductor primes 使用；坏 prime 可另采用 (5.4) 或 (5.5)。例如后者直接给

    v_𝔭(det H_h)≥2Σ_(i<h)v_p(i!)
                   −h[a+floor(log_p(4h−2))]          (6.4)

并可与单纯 `≥−ah` 取较强者。

### 6.2 与实际平方节点匹配的更强 good-prime 基

令 `D_i(t)=Π_(j=1)^i[t+(Mj)²]`。当 p∤M，z=x/M∈Z_p，且有精确 identity

    D_i(−x²)/[M^(2i)(i!)²]
      =Π_(j=1)^i(j²−z²)/(i!)²
      =binom(i−z,i)binom(i+z,i)。                    (6.5)

两因子在 Z_p 上都整数值。分别求导，只损失 ℓ_i；不需要把 product 当作 degree2i 后使用更粗的 loss。因为 D_i 同样 monic、整数 unimodular，得到

    v_𝔭(det H_h)≥4Σ_(i<h)v_p(i!)−2Σ_(i<h)ℓ_i， p∤M。 (6.6)

等价地，

    C_h^(square)=Π_(i<h)[(i!)²/L_i]²                 (6.7)

在全部 p∤M 的部分可从 det H_h 清除。p|M 时 x/M 未必在 Z_p，不能免费用 (6.5) 的整数值结论；mixed conductor primes 仍可使用 (6.2)。这些都是对同一个 polynomial moment determinant 的真实内容下界。

### 6.3 与实际 numerator D_N⁶ 相配

在 p∤M，把 (6.5) 的右边记作 Π_N(z)。对任何 d≥0，

    t^dD_N(t)^6/[M^(12N)(N!)^12]

在 t=−x² 后是 `(−x²)^dΠ_N(x/M)^6`。应用 `d/dx[x·]`，一项带整数2d+1，另一项带6Π_N⁵Π_N′。因此

    v_𝔭 L̃(t^dD_N(t)^6)
      ≥12v_p(N!)−max(0,ℓ_N−v_p(6))， p∤M。          (6.8)

该界不依赖 d。把 d换成d+i+j同样成立。这里还没有除以 D_J；这是严格的 numerator polynomial 结论。

## 7. 不能跨越的 rational pole 边界，及一个实际 family 的反检

作者的真实输入为

    t^(d+i+j)D_N(t)^6/D_J(t)， J=N+h。

t=−x² 后，未消去的 denominator 在

    x=±Mk∈Z_p， k=N+1,…,J

有 poles。它不是 Z_p 上连续的整数值 polynomial，也不是有界 analytic function。因此第4、6节的 measure bounds **不能**直接作用于该 rational function。必须保留真实 partial fractions、`X−H_(Mk)` 及所有 polynomial corrections。

这只否定未经证明的直接套用，不排除独立处理后的局部延拓。例如 M=p^a 时，(5.1) 的 c(x) 在 MZ_p 恒为0，正好覆盖这些 pole 位置，故加权 integrand 可能逐余类作可去延拓。若要让该局部延拓处理指定的 pole values，应另证其 pole assignment 与 p-adic 常数规范。若进一步沿用本文讨论的**全系数 Gauss 充分证书**，还须证明完整 formal X 的 coefficient-wise 界；这最后一项仅是该充分证书的要求，**不是原单一零关系目标的必要条件**。原证明也可直接估计实际常数 F(0)，或在 Ξ_q=0 下的 specialized A，及其真实分母／内容，而不先控制全部 X 系数。原实 Ξ_q=0 不会自动使一个另行定义的 p-adic 常数为0。本文没有将这些尚待研究的局部修补或直接常数估计认作已经完成。

这个边界可用同一个 family 精确检验。取 N=d=0，所有 h≥1。其 period coefficient B 的 determinant 恰为±1，故完整 `det G(X)` 的最高 X^h coefficient 为±1。另一方面 polynomial Hankel 的 (6.7) 对足够大 h 含正 p 内容。于是不存在“把 (6.7) 原样传给全部 rational-family coefficients”的一般推论。这个反例**仅排除全部系数的统一内容移植**，不排除常数 F(0) 自身的正赋值或额外内容。例如 F(X)=p+X^h 的最高系数是单位，常数项却满足 v_p(F(0))=1。

最小的明确 QA 是 M=3、p=2、h=3、N=d=0：polynomial content 含4，而 rational determinant 的 X³ coefficient 为−1。此反例不声称作者经过 d=O(√h) 正定化后的特殊子族没有别的内容；它只堵住上述未经证明的全系数直接移植，不对 F(0) 的实际算术增益作否定。

### 7.1 uniform clearing 可以合法改进，positive content 还不行

实际 quotient 已证明属于 Z[t]，所以 (5.4) 可直接替换作者保守 polynomial clearing，而不需要给 rational poles 定义 measure 积分。保持

    Δ_J=M^(2J−2)(2J)!，
    C_new=H̃_M Δ_J L_(MJ)²，                         (7.1)

便有

    C_new G(X)∈Mat_h(O_K[X])，
    C_new^h det G(X)∈O_K[X]。                         (7.2)

证明分别处理 integer polynomial quotient、由 Δ_J 清掉的 residues、由 L_(MJ)² 清掉的 finite harmonic sums。X coefficient 也已由原 monic Laurent proof 证明为整数。没有对未知 period 定义任何有限处赋值。

相较原 `MΦ_M(1)^(2E+1)Δ_JL_(MJ)²`，(7.1) 的 polynomial factor 不再随 E 增长。特别增加 localization 次数 d 不增加这份 entry clearing；但 numerator heights、实际内容和 Archimedean 费用仍随 d 变化。Δ_J 的 factorial 成本并没有被本稿已证明的 polynomial positive content 自动抵消。

在原假设 Ξ_q=0 时，pole values 确实化成有限代数数 `−H_(Mk)`；其全部 finite-prime 估计仍须对该有限和作，而不是从 bounded-measure theorem 猜得。其它 orbit periods 没有被置零。

## 8. y=Mz 的精确尺度账

定义 scaled functional

    ℳ̂_X(F(s))=M⁻² ℳ_X(F(t/M²))。

其 polynomial 与 pole assignment 为

    ℳ̂_X(s^e)=M^(−2e−2)m_e，
    ℳ̂_X((s+k²)⁻¹)=X−H_(Mk)。                        (8.1)

物理实积分密度为 `M⁻¹w_q(Mz)dz`，尾率由 `exp(−2πa₀z)` 表示。这个表达的 conductor 改善伴随着 (8.1) 在 p|M 的明确新 denominator；harmonic cutoff仍然是MJ。

令 `D̂_j(s)=Π_(k=1)^j(s+k²)`，用同样的 h,N,d 构造 ℳ̂ 的矩阵 Ĝ。逐 entry 换元给

    G_ij=M^(2d+2i+2j+12N−2J+2) Ĝ_ij。

取 determinant，利用 J=N+h，得到精确式

    det G=M^(2h(d+5N)) det Ĝ。                      (8.2)

因此 normalization 在每个 finite place 的变化为 `2h(d+5N)v_p(M)`；同时所有 Archimedean embeddings 都须乘回相同因子。若只想安全清除 scaled polynomial degree≤D 的 moments，可取 `H̃_M M^(2D+2)`。不能一边使用 scaled tail 的较快率，一边保留 unscaled moments 的原 denominator certificate。

(8.2)澄清坐标变化，不声称任何净预算改善。

## 9. 原创精确 QA 与停止点

`check_hermite_padic_exact.py` 只用 Python 标准库及原创 Q(√3) 运算。`padic-exact-checks.json` 保存完整输出。有限 QA 包括：

- M=3、4、6、12 的兼容 ball weights、所选 p 的局部整性和 moment mod p^r 收敛；M6 的1/3例保留
- good odd primes上 `binom(t,p^r)` 的真实赋值−r
- square-node 整数值 identity、polynomial Hankel 内容与 numerator 内容
- pure conductor 的 degree-independent clearing、Volkenborn polynomial identity及整数值 degree bound
- rational counterexample 的 X³ coefficient −1，以及 (8.2) 的指数一致性

这些只作实现 QA，不用有限测试证明全 n、全 p 的数学结论。一般证明在正文。

实际进展是明确且可局部使用的 polynomial finite-prime structure，以及 (7.1) 对真实 family 的保守 clearing 改进。尚未证明实际 rational determinant 的有用正内容、归一化净预算、其它实嵌入的整体连接界或原猜想。Hermite 实积分的独立审定与这些未完成的 arithmetic 箭头必须分开。
