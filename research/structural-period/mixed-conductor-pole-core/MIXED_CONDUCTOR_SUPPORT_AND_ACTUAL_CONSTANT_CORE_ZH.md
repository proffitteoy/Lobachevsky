# Mixed conductor 的精确 support 与实际常数矩阵的局部归约

2026-10-01。新的本地数学续稿，待独立审读。本文给出 mixed conductor prime 的精确余类支撑、可去 pole 的准确条件，以及不要求该条件成立的实际常数分解。所有估值均直接作用于代数常数；实 period 与局部常数保持不同对象。本文不证明全局净预算或原猜想。

## 0 本次结果

固定原整数方向 q，写 M=P m、P=p^a、(m,p)=1、m>1。把 q 反对称扩展到模 M 的 primitive residues，记为 Q_u。设

    Q′_v=Σ_(u≡v mod m) Q_u， v∈(Z/mZ)×。

已审 bounded measure η_q 在全部 poles 所在的 PZ_p 恒为零，当且仅当每个 Q′_v 都为零。这也等价于 c(Pn)=0 对所有整数 n。本文进一步给出每个 residue class 的完整 support 判据。

当 Q′=0 时，现有 derivative-measure 构造可合法延伸到全部指定 rational inputs。其 pole 值为一个独立 p-adic 常数 Y 减去原有限 harmonic endpoint H_j。无需把实零关系移给 Y。

当 Q′≠0 时，未消去的部分恰是较低 conductor m 的 good-prime 核。对同一实际输入

    R_ij(t)=t^(d+i+j)D_N^(M)(t)^6/D_J^(M)(t)， J=N+h，
    D_n^(M)(t)=∏_(k=1)^n(t+(Mk)²)， r_ij=d+i+j+5N−h，

有精确的实际常数分解

    A_ij^(M,q)=α P^(2r_ij) A_ij^(m,q′)+E_ij，       (A)
    v_𝔭(E_ij)≥2(a−1)min(r_ij,0)，                 (B)

其中 m≥3 时 α=(ζ_M^P−ζ_M^(−P))/(ζ_M−ζ_M⁻¹) 是该处单位；m=2 时 Q′自动为零，第一项直接省去。

因此 Q′=0 且 r_00≥0 时，实际 A 在这个 mixed prime 全整；若 r_00=−1，则 det A 的估值至少 −2(a−1)。不要求 Q′=0 时，可对较低 conductor 核使用已审的保守清分母，得到全参数直接界

    v_𝔭(A_ij^(M,q))≥min{2a r_ij−C_J，2(a−1)min(r_ij,0)}，
    C_J=v_p((2J)!)+2 floor(log_p(mJ))。              (C)

例如 N/h 趋于 λ 且

    λ>[a(p−1)+1]/[5a(p−1)−1]                      (D)

时，对充分大 h，该 mixed prime 的实际 A 全整。这里 d≥0 即可；已审 d=O(√h) 的正定化选择兼容此界。(D) 是保守的充分选择，不是目标问题的必要条件，调整 N/h 对其它费用的影响仍须计入。

## 1 绑定输入与定义

本文使用以下已冻结源稿的精确定义，不修改它们：

- 新 Hermite functional 与实际 family：`../lobachevsky-hermite-weighted-poles/HERMITE_COMPATIBLE_POLES_AND_PAID_GRAM_POSITIVITY_ZH.md`，SHA256 `076fc53d8b2ea61e464196784a8e892f92ff46fb08e39e4b269bcd1ad042e10b`
- 兼容 measure、导数 representation、统一 moment clearing：`../lobachevsky-hermite-padic/PADIC_HERMITE_MOMENTS_CONTENT_AND_POLE_BOUNDARY_ZH.md`，SHA256 `45fab2b04e1e7e885c60131fadc49c233202b51a8a11df02205227e772af948e`
- pure-conductor 局部桥另见 `../lobachevsky-pure-conductor-pole-bridge/PURE_CONDUCTOR_POLE_ASSIGNMENT_AND_CONSTANT_CLEARING_ZH.md`，SHA256 `aaa29b5789b4fe967af8305772dfe51710687fd7d6562f03f784bca23915a75e`

设 ζ=ζ_M、δ=ζ−ζ⁻¹、E=Q(ζ)、K=Q(ζ+ζ⁻¹)。在 primitive 上半圆下标 I 上固定原非零整数 q，定义 Q_b=q_b、Q_(M−b)=−q_b，其余 Q_u=0。于是

    c(k)=δ⁻¹Σ_(u mod M)Q_u ζ^(uk)∈O_K。

对 prime-to-p 部分阶大于1的单位根 z，已审 measure 为

    ν_z(b+p^rZ_p)=z^b/(1−z^(p^r))，
    η_q=δ⁻¹Σ_u Q_u ν_(ζ^u)， ||η_q||_𝔭≤1。

该定义不把 z^x 当成 Z_p 上的连续 character。所有下文的整数平移公式都由有限几何求和推出。

polynomial functional 为

    ℳ_(M,q),X(t^e)=m_e=(2e+1)(−1)^e μ_(2e)，
    ℳ_(M,q),X((t+j²)^(-1))=X−H_j(q)， j∈MZ_(≥0)。

写 A_(M,q)(R)=ℳ_(M,q),0(R)，B_M(R)=[X]ℳ_(M,q),X(R)。B_M 只由 rational input 的 residues 决定。对实际输入记 A_ij^(M,q)=A_(M,q)(R_ij)。这里 A 的定义从不预设真实 Ξ_q=0。

## 2 每个余类的精确支撑

取 0≤b<P，并把 b+PZ_p 拉回为 u∈Z_p。对 v∈(Z/mZ)× 置

    A_v(b)=Σ_(u≡v mod m)Q_u ζ^(ub)， ω_v=ζ^(Pv)。

从任意更细 ball 的原始 weight 直接得到

    (b+P·)^*(η_q|_(b+PZ_p))=δ⁻¹Σ_v A_v(b)ν_(ω_v)。 (2.1)

不同 ω_v 对应的 ν_(ω_v) 线性独立。证明可用其 Amice rational functions `1/[1−ω_v(1+T)]`：不同简单 poles 的残数不能相消。也可在某个 p^s≥φ(m) 的 finite partition 上，使用前 φ(m) 个 powers ω_v^x 的 Vandermonde。

所以

    η_q|_(b+PZ_p)=0 ⇔ A_v(b)=0 对所有 v。           (2.2)

在更细 ball b+Pℓ+Pp^sZ_p 中，同一组 coefficients 被分别乘上非零的 ω_v^ℓ；替换的根 ω_v^(p^s) 仍不同。因此，只要 (2.2) 不成立，这个 residue class 内没有任何更小的零开球。η 的 topological support 恰是所有未消去 residue classes 的并。

此判据可完全在整数多项式上计算。令

    F_v(Y)=Σ_(k=0)^(P−1)Q_(v+mk)Y^k。

b=0 时 A_v(0)=F_v(1)=Q′_v。若 b≠0、s=v_p(b)<a，则

    A_v(b)=ζ^(vb)F_v(ζ^(mb))，
    A_v(b)=0 ⇔ Φ_(p^(a−s))(Y) 整除 F_v(Y)。       (2.3)

因此是否消去只依赖于 v_p(b)，不是未选定的 p-adic embedding。本文虽使用统一最坏下界 a−1，但 (2.3) 允许按实际支撑的最大 valuation 进一步改善 shell 界。

### 2.1 全部 poles 所在余类

由 (2.2)，PZ_p 消去当且仅当 Q′=0。又

    c(Pn)=δ⁻¹Σ_v Q′_v ζ^(Pvn)，

有限 Fourier 反演给

    Q′=0 ⇔ c(Pn)=0 对所有 n。                       (2.4)

Q′_(−v)=−Q′_v，故 m=2 时它自动为零。m≥3 时 q′ 是 Q′ 在 lower-conductor primitive 上半圆的整数限制。这个 q′ 只是精确分解所得的 coefficients；没有把原零关系扩充为 q′ 的零关系。

例子：M=6、p=3 时 P=3、m=2，pole class 消去。M=6、p=2 时 P=2、m=3，它不消去。M=12 时，p=3 的条件为 q_1+q_5=0，p=2 的条件为 q_1−q_5=0。M=15、q_(1,2,4,7)=(1,1,1,−1) 在两个 conductor primes 3、5 都消去。

当 p∤M 时 a=0、P=1，每个 fiber 只有一个 Q_u。非零 q 使 η 支撑整个 Z_p；这个机制不能给任何 allowed pole 找到零邻域。

## 3 可去 shell 上的真实局部泛函

以下先取 a≥1，并令 Ω=Z_p\PZ_p。对指定 rational R 定义

    I_Ω(R)=∫_Ω d/dx[xR(−x²)]dη_q，
    Y=∫_Ω x^(−2)dη_q。                             (3.1)

所有 poles ±Mk 位于 PZ_p，而 Ω 中 v_p(x)≤a−1，故这些是合法的 locally analytic integrands。在 PZ_p 把它们定义为零，便得到全 Z_p 上的连续函数。bounded measure 因而可直接积分，且

    v_𝔭(Y)≥−2(a−1)。                               (3.2)

Y 是一个局部定义的 p-adic 常数，不是已知代数数；不从实 Ξ_q=0 推出 Y=0。

### 3.1 精确 translation 和 harmonic endpoint

对任意连续 f，原 measure 满足

    ∫f(x+M)dη_q−∫f(x)dη_q=−Σ_(r=0)^(M−1)c(r)f(r)。 (3.3)

证明：对 N=p^R 的有限和作平移，端点差含

    ζ^(uN)f(N+r)−f(r)。

减去 `(ζ^(uN)−1)f(r)` 后，剩余量趋于零，因为 f(N+r)→f(r)，而 `1−ζ^(uN)` 是所选处的单位。再对原有限 u 求和即得 (3.3)。这是有限根权重计算，不是对 ζ^(ux) 作连续性假设。

对 j∈MZ，令 f_j(x)=(x−j)^(-2) 在 Ω 上成立，在 PZ_p 取0。Ω 对 M 平移不变。将 (3.3) 迭代，并利用 c 的奇性与 M 周期性，得到 j≥0 时

    ∫f_j dη_q=∫f_(−j)dη_q=Y−H_j^Ω，
    H_j^Ω=Σ_(1≤k≤j, P∤k)c(k)/k²。                (3.4)

零处及 P 的倍数均使用 locally zero germ，不使用未定义的 0/0²。对 j>0，

    d/dx[x/(j²−x²)]=(f_j+f_(−j))/2 在 Ω 上，

故

    I_Ω((t+j²)^(-1))=Y−H_j^Ω。                    (3.5)

p=2 时两个积分精确相等，1/2 精确消去。j=0 时导数为 x^(-2)，仍得同一公式。

若 Q′=0，η 在 PZ_p 恒零，且 H_j^Ω=H_j。polynomial part 也与 ℳ 的已审 derivative representation 匹配。因此此时在整个 rational 定义域上 I_Ω(R)=ℳ_(M,q),Y(R)。这是合法 pole 延拓的充分且准确的 support-removal 条件。

## 4 未消去部分归约到 lower conductor

现取 m≥3，置 ζ_m=ζ^P、δ_m=ζ_m−ζ_m⁻¹、α=δ_m/δ。由于 prime-to-p 阶 m 除以 gcd(m,2) 后仍大于1，δ、δ_m 在所选 p-place 都是单位。因此

    v_𝔭(α)=0。                                      (4.1)

在 b=0 的 (2.1) 中，Q′ 的反对称性给出精确 pullback

    (P·)^*(η_q|_(PZ_p))=αη_(m,q′)。                 (4.2)

这里没有 Volkenborn 的 1/P 因子；这两个都是 bounded measures，直接比较 ball weights 就得到 (4.2)。polynomial derivative integrals 因而满足

    ℳ_(M,q),0(F)=I_Ω(F)+αℳ_(m,q′),0(F(P²t))        (4.3)

对每个 polynomial F 成立。

有限 harmonic sums 分裂为

    H_j(q)=H_j^Ω+αP^(-2)H_(j/P)(q′)。              (4.4)

于是对一般的指定 rational R，逐 polynomial 与 simple-pole basis 核对 (4.3)、(3.5)、(4.4)，得到

    A_(M,q)(R)=αA_(m,q′)(R(P²t))+I_Ω(R)−YB_M(R)。 (4.5)

这正是直接的实际常数分解。右侧末项不能省去；I_Ω 的 pole assignment 含 Y，而 A 的 formal X 已取0。虽然右侧采用 p-adic integrals，差值按 (4.5) 自动落回所选 completion 中的代数常数。没有要求任何 p-adic 常数等于真实 period。

当 Q′=0 或 m=2 时，把第一项取为0，保留其余同一等式。

## 5 实际输入的 period coefficient 具有确定的 M 次幂

对实际 R_ij，令 r=r_ij。把 t=∞ 的 Laurent expansion 写成

    R_ij(t)=t^r F(M²/t)，
    F(z)=∏_(k≤N)(1+k²z)^6/∏_(k≤J)(1+k²z)∈Z[[z]]。

B_M(R_ij) 是全部简单 residues 的和，也就是 t^(-1) coefficient。因此

    r<−1 ⇒ B_M(R_ij)=0；
    r≥−1 ⇒ B_M(R_ij)=M^(2r+2)[z^(r+1)]F(z)∈M^(2r+2)Z。 (5.1)

这个精确整数因子比“B_M 整”更强。它不涉及 q、不假设非零关系，且 r=−1 时 coefficient 恰为1。

实际 rational input 的缩放为

    R_ij^(M)(P²t)=P^(2r)R_ij^(m)(t)，
    B_M(R_ij^(M))=P^(2r+2)B_m(R_ij^(m))。          (5.2)

故 (4.5) 正好给开头的 (A)，其中

    E_ij=I_Ω(R_ij)−YB_M(R_ij)。                    (5.3)

这里所有 D products 均保持原未归一化形式；没有将尺度因子丢入未记录的 normalization。

## 6 shell 误差的直接界

在 b+PZ_p、0<b<P 上，置 v=v_p(b)≤a−1、ε=P/b、x=b(1+εu)。从每个 rational factor 提出 b²，可写成

    R_ij(−x²)=b^(2r)U_b((x−b)/b)， U_b(Z)∈O_(E,𝔭)[[Z]]。

每个 denominator 的常数项为 `(Mk/b)²−1`，是单位；其余 coefficients 整，因此 reciprocal 的 coefficients 也整。于是

    d/dx[xR_ij(−x²)]
       =b^(2r) d/dZ[(1+Z)U_b(Z)]， Z=εu。

求导仅乘整数，且 v_p(ε)≥1 保证代入收敛。bounded measure 的范数不超过1，所以

    v_𝔭(I_Ω(R_ij))≥2(a−1)min(r,0)。               (6.1)

当 r<−1，B_M=0；当 r=−1，(3.2) 控制 YB_M；当 r≥0，(5.1) 给

    v_𝔭(YB_M)≥−2(a−1)+2a(r+1)=2ar+2≥0。

这三个情形共同证明 (B)。其中没有 degree-dependent Bernstein 或 integer-valued derivative 损失：我们已经在真实无 poles 的 compact shell 上逐个 rational Taylor coefficient 证明整性。

若 Q′=0，则 A=E，故 r_00≥0 时全部 entries 整。若 r_00=−1，仅 i=j=0 可能有负界 −2(a−1)，其余 entries 整；Leibniz 展开直接给 v_𝔭(det A)≥−2(a−1)。a=1 时所有 Ω points 都是 units，(B) 对全部参数均给整性。

上述结论不表示 Q′≠0 时这些界必然失败；未消去核仍可能有其它相消。这里只对可去部分给出无遗漏的界。

## 7 未消去核的保守费用与充分选参

对 m≥3 的 lower-conductor family，p∤m。已审 certificate `H̃_m Δ_J^(m) L_(mJ)²` 在此处给

    v_𝔭(A_ij^(m,q′))≥−C_J，
    C_J=v_p((2J)!)+2 floor(log_p(mJ))。              (7.1)

因为 H̃_m 与 m 都在该处为单位，所以没有漏掉 conductor factor；certificate 的 polynomial part 已独立于 degree。对 integer q′ 的任何值均成立。

把 (7.1) 与 (A)、(B) 合并即得 (C)。特别，当

    r_00≥0， 2a r_00≥C_J                            (7.2)

时，实际 A 在该 mixed prime 全整。这是一个明确、可检查的充分条件，不要求所有 formal determinant coefficients 都有某种正内容，也不把它当成原零关系目标的必要前提。

由 v_p((2J)!)≤2J/(p−1)、floor(log_p(mJ))=O_(m,p)(log J)，若 N/h→λ、d≥0，则 (D) 使 (7.2) 对充分大 h 成立。阈值来自

    a(5λ−1)>(λ+1)/(p−1)。

这些阈值至多1/2，最大值是 a=1、p=2。因此对固定 mixed M，选择 λ>1/2 会使所有 conductor primes 的实际 A 最终全整。这只是关于这些固定 primes 的结论；增加 N 也改变实侧 rational kernel、所有其它 primes、numerator height 和完整 determinant 成本。本文没有声称这一选择对全局预算有利或最优。

同一个 Laurent 因子 (5.1) 还可在后续精化 pure-conductor 稿：r≥0 时，将其原安全 entry 下界改善为 −a；r=−1 保留 −2a+1，r<−1 保留原 Taylor 界。这里仅记录可复用接口，不重写已冻结的 pure-conductor 证明。

## 8 good-prime 边界与具体反检

p∤M 时 support 是整个 Z_p，allowed rational poles 没有零邻域。未消去的 mixed core 也正好属于这种情形。所以本稿不能把 bounded-measure 的连续函数积分直接应用于该 core 的未加权 pole，不能把第6节的 shell 整性移过去。

这不排除其它 meromorphic regularization、不同分布、或直接 algebraic partial-fraction cancellation。本文没有把“本移除机制不可用”误作“任何原目标证明都不可能”。

两个实际常数反检使用 h=1、N=d=0：

- M=3、q_1=1、p=2：A_00=−H_3=−3/4，v_2(A_00)=−2
- M=6、q_1=1、p=2：A_00=−H_6=−459/400，v_2(A_00)=−4

第二例处在 mixed conductor、a=1，但 Q′≠0。因此“a=1 时全部实际 entries 都整”的结论必须保留 Q′=0 或其它有效参数条件；它不能仅由余类补集整性推出。

本文至此只完成 precise support、合法 shell pole assignment、lower-conductor core 与直接 A 的局部费用。good primes 的更强 actual-constant 界、正内容、其它实嵌入以及最终全 place 预算仍是不同问题。

## 9 原创精确检查

同目录 `check_mixed_support_and_core_exact.py` 仅使用 Python 标准库 Fraction、整数多项式与 cyclotomic power basis。它独立计算原 measure 的有限 ball weights、有限 Fourier fibers、cyclotomic shell divisibility、harmonic sums、Bernoulli moments 和实际 rational partial fractions。

检查覆盖 mixed conductors M=6、10、12、15、18、20、24、36，也包含 M=3、6 的 good-prime 边界。含消去与不消去的 q、p=2、多重 conductor powers、m=2、q′=0 与 q′≠0；finite quadratures 还验证 polynomial decomposition 和 shell pole translation 的明确 p-adic 精度。

QA 只证明有限实现一致性。全 M、全 q、全参数陈述由正文证明；没有用数值真实 period 替代证明。精确 counts、例子及 SHA256 绑定见 `exact-checks.json` 与 `PROVENANCE.json`。
