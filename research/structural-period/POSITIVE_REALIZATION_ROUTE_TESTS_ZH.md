# 正性实现路线检验：双曲流形与 Mahler measure

2026-10-01。单一研究线的 first-principles test。本文不使用旧辅助矩阵的解析或算术估计，也不声称证明 Milnor 猜想。

## 结论先行

一个看起来可以绕开超越数论的办法是：把任意非零 cyclotomic Bloch class（允许整体换号、乘正整数）实现成同一指定嵌入下若干**定向一致、完备、有限体积双曲三流形**的正有理组合，再用体积正性排除零值。

这个 universal realization lemma **是假的**，不是尚待优化的构造问题。volume rigidity 迫使这种正组合的指定 regulator 坐标支配所有其它坐标；但 M=12 的单个本原类 [ζ₁₂⁵] 就违反这个条件。反例不依赖数值实验。

把“流形”放宽成一般 scissors classes 后，上述支配不等式不再适用。不过此时借用“零 Dehn invariant 加零体积必为零类”，就引入了范围更广的双曲 Dehn-invariant-sufficiency 猜想；限制到本题 cyclotomic 子空间时，恰好是原 fixed-M 猜想。因此也不能把它当作一个已知几何定理。

Mahler measure 的对应捷径也没有通过首个测试：signed sums 自然给 rational quotients，失去 integer-polynomial 的零值分类；直接 cyclotomic-product construction 则改变了积分 endpoints，未保持原 period。

这些结论只淘汰所列捷径。它们不排除所有 positive-polyhedron / ideal-tetrahedron 构造或所有可能的 Mahler inverse realizations；事实上 [ζ₁₂⁵] 自己就是一个正体积理想四面体。

## 1. 对象与归一化

固定 M≥3，F=Q(ζ_M) 按 ζ_M=e^(2πi/M) 嵌入 C。令

    V_F = B(F)⊗Q,
    A_M = {a : 0<a<M/2, gcd(a,M)=1},
    v_q = Σ_(a∈A_M) q_a[ζ_M^a],
    λ_σ(v) = D(σv).

其中 D 为 Bloch–Wigner dilogarithm。在单位圆上

    D(e^(2iθ)) = 2Λ(θ),
    λ_id(v_q) = 2Σ_a q_aΛ(πa/M).

这里 [ζ_M^a] 应理解为 rationalized class。由于 ζ_M^a 是 torsion，ζ_M^a∧(1−ζ_M^a) 在 tensor Q 后消失，故它确实属于 V_F。各种 integral Bloch-group 定义的 torsion 差别在此不影响陈述。

Milnor 原 Conjecture B 明确在 fixed M 上要求这些指定实值 Q-independent，见原文 printed p159 / PDF p5。Neumann–Yang §4 在讨论 Milnor 猜想时给出 primitive cyclotomic classes 的 rational Bloch basis 解释。这里只保留已证的**formal class independence**，不把它误当成指定数值坐标单射。

来源：
- Milnor, Thurston 第7章，printed pp158–159；https://library.slmath.org/nonmsri/gt3m/PDF/7.pdf
- Neumann–Yang, *Rationality problems for K-theory and Chern–Simons invariants of hyperbolic 3-manifolds*, §4；https://www.math.columbia.edu/department/neumann/preprints/cs2.pdf

## 2. 精确的 manifold-cone lemma

令 C_man(F,id)⊂V_F 为如下类的有限正有理组合构成的锥：β(N)，其中 N 是完备、定向、有限体积双曲三流形，其 concrete invariant trace field k(N) 是 F 的子域，定向取成

    λ_id(β(N)) = Vol(N)>0.

β(N) 通过 B(k(N))⊗Q→B(F)⊗Q 视为 V_F 中的类。不要把所有 β∈V_F 都假定为某个流形的类。

**Lemma.** 对所有 v∈C_man(F,id) 及所有 σ:F→C，

    |λ_σ(v)| ≤ λ_id(v).                                  (1)

因此

    v∈C_man(F,id)∪(−C_man(F,id))
        ⇒ |λ_σ(v)| ≤ |λ_id(v)|  对所有 σ。                 (2)

**证明。** 对单个 β(N)，Galois-conjugated holonomy 是 π₁(N) 的另一个 PSL₂(C) 表示，其表示体积为 λ_σ(β(N))。必要时先在一个有限扩域中定义 holonomy，再延拓 σ；结果由 invariant trace field 的 Bloch class 给出。表示体积的 rigidity bound 是

    |Vol(ρ)| ≤ Vol(N).

于是单个 β(N) 满足(1)。若 v=Σ_j c_jβ(N_j)，c_j≥0，则

    |λ_σ(v)|
      ≤ Σ_j c_j|λ_σ(β(N_j))|
      ≤ Σ_j c_jVol(N_j)
      = λ_id(v).

整体换号给(2)。证毕。

**主要文献定位。**
- Bucher–Burger–Iozzi, *A Dual Interpretation of the Gromov–Thurston Proof of Mostow Rigidity and Volume Rigidity for Representations of Hyperbolic Lattices*, Theorem 1，PDF p4：对 n≥3 的 lattice embedding i 和任意 representation ρ，|Vol(ρ)|≤|Vol(i)|。有限 covolume 情形包含 cusps。https://arxiv.org/pdf/1205.1018
- Neumann, *Realizing arithmetic invariants of hyperbolic 3-manifolds*, §2.4，PDF/printed p7，Theorem 2.7 后、Question 2.8 前，直接陈述 geometric embedding 的 Borel coordinate 绝对值最大，并指出 manifold classes 受到相应 cone restriction。Theorem 2.7：cusped β(N) 定义在 B(k(N))；closed 2β(N) 定义在那里，所以本文的 tensor Q 覆盖两种情形。https://www.math.columbia.edu/department/neumann/preprints/realize1.2.pdf#page=7

(1)是一个**真正的类级别限制**，没有把未知数值零关系共轭。每个 λ_σ 本来就是已定义在 formal Bloch class 上的独立坐标。

## 3. M=12 的 exact first test

令 ζ=e^(πi/6)，F=Q(ζ)，σ₅(ζ)=ζ⁵。置

    A = D(ζ)=Cl₂(π/6),
    B = D(ζ⁵)=Cl₂(5π/6).

两点都在上半平面，因此 A,B>0。Milnor 的 duplication identity 给

    Cl₂(θ)−Cl₂(π−θ) = (1/2)Cl₂(2θ),
    A−B = (1/2)D(e^(πi/3)) > 0.                          (3)

这是恒等式加理想四面体体积正性，不是小数比较。

取原题允许的 primitive class

    v=[ζ⁵].

则 σ₅(v)=[ζ²⁵]=[ζ]，从而

    λ_id(v)=B < A=λ_σ₅(v).                               (4)

由(2)，无论整体换号或乘任意非零有理数，v 都不能成为上述同向正流形组合。

这个测试甚至不用 formal basis theorem 来知道 v≠0，因为 λ_id(v)=B>0 已经足够。

### 同一障碍也覆盖一个 full-support mixed-sign 区域

对 v=x[ζ]+y[ζ⁵]，两个 regulator 坐标是

    (Ax+By, Bx+Ay).

直接相减平方：

    λ_id(v)²−λ_σ₅(v)² = (A²−B²)(x²−y²).                 (5)

A>B>0，故任何 |y|>|x| 的有理方向均违反(2)。例如 q=(1,−2) 是完整 support 的 mixed-sign 例子，且

    (B−2A)²−(A−2B)² = 3(A²−B²)>0.

这没有断言 A−2B 是否为0；不需要解该问题，已经排除了 positive-manifold realization。真正的 manifold cone 至多包含在 x≥|y| 的 wedge 中；这里只给必要包含，不声称这个 wedge 里每个类都能实现。

### 扩域不能修复这个反例

若允许有限数域 E⊃F 中的流形类，在 E 中声称相同正组合恒等式，则延拓 σ₅ 到 E→C。每个流形仍满足(1)，而 v 的两个坐标仍是 B 和 A，所以同样矛盾。

若声称的是 B(C)⊗Q 中有限个代数流形类的恒等式，可先取包含所有相关数域的有限 compositum。number-field Bloch group 到 B(C) 的 rational inclusion 是 injective，故也不能通过忘记系数域绕过(4)。这一自然包含见 Neumann–Yang, *Bloch invariants of hyperbolic 3-manifolds*, PDF p2；https://www.math.columbia.edu/department/neumann/preprints/bloch9.pdf

## 4. 为什么 signed spanning、直化与刚性不足

Neumann 在上述 Question 2.8 问的是 manifold Bloch invariants 是否生成 B(k) 或 B(k)⊗Q。这是 spanning 问题，不是 positive realization；即使它被解决，允许正负系数后只能得到

    |λ_σ(Σ_j c_jβ(N_j))| ≤ Σ_j |c_j|Vol(N_j),

右侧并不是 |Σ_j c_jVol(N_j)|。所以 λ_id(v)=0 不会迫使其它 λ_σ(v)=0。

同样，几何直化、形式三维 cycles、一般 representations 或 signed tetrahedra 并不自动给定向一致的完备双曲流形。volume rigidity 控制几何 lattice representation 的最大值，不能把任意 Bloch class 都变成这种最大值的实现者。

五项关系若保持 v 不变，也保持它的全部 regulator 坐标。因此仅通过五项关系重写，不能把(4)的类送进满足(1)的 manifold cone。

重要边界：上面的反例本身是正体积理想四面体。单个 tetrahedron、未满足完整 gluing/completeness 条件的 polyhedron、一般 scissors class 不受流形的(1)限制。本文不否定这些更广对象的 positive representations。

## 5. 放宽成 scissors congruence，缺失的究竟是什么

令 P(H³) 为通常双曲 scissors group，δ_H 为 Dehn invariant，记

    D(H³)=ker δ_H.

“零体积且零 Dehn invariant 的类为零”正是

    Vol : D(H³)→R injective。                            (DS)

这不是 Euclidean Sydler theorem 的一个可直接迁移的版本。Neumann, *Hilbert’s 3rd Problem and Invariants of 3-manifolds*, Conjecture 1.3，printed p386 / PDF p4，将它列为双曲 Dehn Invariant Sufficiency；§1.1 明确指出 Milnor roots-of-unity 问题是其特殊情形。Theorem 2.4 与 Proposition/Definition 2.5 给出 P(H³) 的 conjugation-negative scissors description 和 complex Dehn invariant。https://msp.org/gtm/1998/01/gtm-1998-01-019p.pdf

这里可以逐步看到该 implication，而不只引用名称：

1. [ζ^a] 的 complex Dehn invariant 在 tensor Q 后为0。
2. complex conjugation c 满足 c[ζ^a]=[ζ^(−a)]=−[ζ^a]，所以这些类在 negative eigenspace。
3. B(F)⊗Q→B(C)⊗Q 是 rational injection；P(H³) 是 P(C) 的 negative 部分。因此 cyclotomic space 映入 D(H³)，且该 restriction 不把非零 cyclotomic Bloch class 杀掉。
4. 对应 scissors volume 正好为 λ_id(v_q)。
5. 若(DS)成立，则 λ_id(v_q)=0⇒v_q=0；primitive basis 随即给 q=0。

所以，(DS) 的完整陈述在范围上远比本题广；本文不主张已证明其与全部 fixed-M 猜想之间的逻辑严格不等价。把(DS)仅限制到这一个 cyclotomic 子空间，则恰好是原 fixed-M 单坐标 injectivity，并没有留下一个已知较弱桥梁。

较新的 Campbell–Zakharevich, *Hilbert’s third problem and a conjecture of Goncharov*，引言、Theorem A / Theorem 5.3，是 scissors / group-homology / Cheeger–Chern–Simons 的结构性比较；它仍明确以 regulator injectivity 为额外条件，没有证明这里需要的(DS)。https://arxiv.org/pdf/1910.07112

## 6. Mahler measure：正性成立，但直接构造保留的不是原 period

这是同一个“把 signed period 变成正性证书”的另一种具体实现，不新开辅助估计路线。

### 6.1 已证的 forward formula 与适用条件

对非零整数 Laurent polynomial P，logarithmic Mahler measure m(P)≥0；m(P)=0 的多变量 Kronecker 分类是：P 为带符号 Laurent monomial 与 cyclotomic polynomials evaluated at Laurent monomials 的乘积。整数系数和精确 normalization 必须保留。可核对 Boyd 的原 Theorem 1（1981），以及 Smyth, *Closed sets of Mahler measures*, Proposition 5，PDF pp4–5；https://arxiv.org/pdf/1606.04338 。本文不需要 Lehmer 型正下界。

Boyd–Rodriguez-Villegas, *Mahler’s Measure and the Dilogarithm (I)*, Proposition 1，printed p470 / PDF p3，给出的具体 construction 是：p,Q 为互素 cyclotomic integer polynomials，r=Q/p，则

    m(p(x)y−Q(x)) = (1/2π)∫₀²π log⁺|r(e^(it))| dt.       (6)

其 dilogarithm formula 的 endpoints 是 |r(α)|=1 的**全部 unit-circle crossing points**，按圆周顺序带交替符号；一般不是任意指定的 roots of unity。该 paper §5 的例子 p=(x+1)⁴、Q=x⁴+1，真正 crossing polynomial 是 2x²+3x+2，其单位圆根并非 roots of unity。

https://frvillegas.github.io/pdf/frv-mahlers-measure-and-the-dilogarithm-i.pdf

因此，这是从指定 polynomial 计算 period 的 forward theorem；它没有断言任意原 q 都能反向实现为一个具有精确同一 period 的整数 polynomial。

### 6.2 对原 q 的一个自然 exact construction，及其失败点

取 d>0 使 b_a=d·a·q_a 都是整数，并构造 cyclotomic rational function

    r_q(x)=∏_(a∈A_M)(1−x^a)^(b_a)=Q_q(x)/p_q(x).

约去公因子后 p_q,Q_q 仍为 integer cyclotomic polynomials。设 θ₀=2π/M。由 D(e^(it)) 的导数直接得到

    d·λ_id(v_q) = −∫₀^θ₀ log|r_q(e^(it))| dt.             (7)

(7)中的导数推导是合法函数恒等式，并没有把一次数值零关系微分；在 0<t≤θ₀ 上所有 0<at<π，无额外 branch 选择。

但将 r_q 输入(6)，输出的是 full-circle **positive-part integral**，不是(7)的 fixed-arc signed integral。把 log 换成 log⁺ 改变了目标数。

**最小 exact test。** M=12、q=(1,0)、d=1 时 r_q=1−x，生成的整数 polynomial 是 x+y−1。由(6)在 t=π/3,5π/3 的 crossing 计算，

    πm(x+y−1)=D(e^(πi/3)),
    λ_id(v_q)=D(e^(πi/6)).

二者严格不等：在 0<t<π/3，dD(e^(it))/dt=−log(2sin(t/2))>0。故这个最自然的 inverse attempt 连单项测试都不保持原值。这里没有使用数值近似，也没有断言所有可能 inverse constructions 不存在。

还可看见一个 structural warning：r_(−q)=1/r_q，而 m(r_q)=0，因为 numerator 和 denominator 都是 cyclotomic。因此(6)对 q 和 −q 给相同值；原(7)却换号。即使再取 absolute value，integral of absolute value 也不等于 absolute value of the signed arc integral，不能免费修复。

### 6.3 signed combination / 清分母不能调用 Kronecker

即使已经有若干有效 identities λ(v_j)=πm(P_j)，把 arbitrary rational q 清成整数 n_j 后，自然只能得到

    Σ_j n_jλ(v_j) = πm(R),
    R=∏_j P_j^(n_j)=P_+/P_-。                           (8)

R 是 rational function，m(R) 可正、可负或为零。对它不成立 integer-polynomial 的 Kronecker zero classification。

**精确反例：**

    R(x)=(x−2)/(2x−1),
    m(x−2)=log2=m(2x−1),
    m(R)=0.

分子、分母互素且均非 cyclotomic；在 |x|=1 上甚至 |x−2|=|2x−1|，所以这不是积分收敛或精度问题。它只反驳 rational-function 版 Kronecker 推论，不是 Milnor 猜想的反例。

乘回分母只将 m(R)=0 变成 m(P_+)=m(P_-)，没有得到某个非 cyclotomic integer polynomial 的 zero measure。若 polynomial 只有 rational/algebraic coefficients，也不能忽略 scale：m(x−1/2)=0，但清分母得到 m(2x−1)=log2。一般 m(cP)=log|c|+m(P)。

若用 algebraic 参数调节 crossing endpoint，还必须处理新的 logarithm terms。例如 Lalín, *Mahler measure and volumes in hyperbolic space*, Proposition 2，PDF p4，公式(9)对 t(x^m−1)y−(x^n−1) 明确包含 log|t| 及 log|t|·arg α_k；不能将它们删掉后声称 homogeneous Clausen identity。https://arxiv.org/pdf/math/0401010

### 6.4 真正有用的 inverse-realization lemma 必须说什么

若要借用这条零值分类，一个足够且可核查的 certificate 是：从同一个 q 给出具体整数 Laurent polynomial P_q、已证非零 scalar κ_q，并证明（可取 rational κ_q，但不是必要限制）

    πm(P_q)=κ_q λ_id(v_q),
    P_q 不是 generalized cyclotomic。                   (9)

两项都须不依赖待证 λ_id(v_q)≠0，且没有遗漏 scale logarithms、其它 crossing periods 或其它 embeddings。κ_q 的符号可以依赖构造；单纯将它定义成原未知值的符号并不提供证明。

满足(9)确实是 sufficient certificate：Kronecker 给 m(P_q)>0。但(9)不是本次文献已证的 lemma，也不能因为它会解决原题，就把它命名为一个“待构造正 polynomial”并宣称有新路线。已读 forward identities 没有提供(9)，上述直接 construction 也未通过第一个 exact test。

结论：Mahler 路线保留为**未获得独立机制的 inverse-realization 缺口**，不启动 polynomial 搜索；不声称所有这类未来构造都不可能。

## 7. 本轮应如何改变研究判断

- 不应开始“为 arbitrary q 自动拼出正完备双曲流形”的构造或搜索：exact M=12 test 已否定所需 universal lemma。
- 若未来某个几何方案输出完整流形的正组合，先检查所有 embedding 的 domination；这是必要条件，有限精度实验没有必要。
- 若输出的是一般 positive tetrahedra / scissors representative，要另行证明该转换，并明确保留 signed class；不得套用 manifold rigidity，也不得直接借用未证(DS)。
- Mahler measure 的 signed quotient 不具有所需 positivity/zero classification；natural cyclotomic-product construction 还存在已证 endpoint mismatch。只有先证明(9)的全部要求，才值得继续该路线。
- 这次得到的是两项具体 route tests，以及一个更广猜想的 reduction。没有找到通过首个关键测试的结构性新候选，没有得到 arbitrary fixed q 的新 homogeneous nonvanishing theorem，没有重启 auxiliary-unit 优化，也不把排除路线计作原猜想已接近完成。

本文的 cone extension、M=12 反例、fixed-subspace reduction 及 Mahler 的 exact tests 是上述已读 theorem / elementary identities 的直接推论；完整推导已列出，已作独立代数复核及关键原始定理核对；这些路线检验不构成原猜想的证明。
