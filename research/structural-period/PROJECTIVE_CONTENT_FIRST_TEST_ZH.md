# 同时逼近向量的 projective content：首个形式检验

2026-10-01。只检查 formulation 与既有对象，不创建新辅助族、不运行大计算、不改变 legacy 主证明。结论区分：本稿直接证明的理想/高度恒等式；现有 Rodrigues 解析输入的系数域扩张核查；仍未证明的无限阶高度界。

## 结论

1. 用正基准周期 ξ₁ 做 projectivization 是正确的：原 ξ₁,…,ξ_r 的 Q-independence 等价于 1,ξ₂/ξ₁,…,ξ_r/ξ₁ 的 Q-independence。r=1 时只剩 {1}，没有 Catalan irrationality 问题。
2. 可在 fixed-q pairing 前对整个 algebraic approximant vector b_n 去共同 content，精确对象是 I_n=Σ_a O_K b_(n,a)。它给合法、scale-invariant 的 homogeneous norm criterion；不需要对真实周期或其比值取数域范数。
3. 这不免费节省算术成本。真实 projective chart 的完整分母是 (b_(n,1))I_n⁻¹；b_(n,1) 分子的新素数全部在内。未获得 I_n 的无限阶优势。
4. 一个**无条件、uniform-error** 的 projective-height 界仍可能过强：对现有 Rodrigues 非零余项机制，它会推出 ξ_a 在 K 上线性无关，而不仅在 Q 上。共同标量的过强结论消失了，但系数域层面的强化尚在。
5. 原仓库早已有 homogeneous N12 ratio 和 Gram-first-minimum 的 formulation。把这次归一化再变成“最短整数方向必须逃逸”，会回到那条已明确等价于原猜想的缺口。新的 content 记账是合法的 first test，不是新 arithmetic theorem。

## 1. 真正的 projectivization，不把 period division 当代数运算

固定目标向量 ξ=(ξ₁,…,ξ_r)∈R^r，ξ₁>0。这里可取旧主线的共同归一化

    ξ_a=2Λ(πa/M)/sin(2π/M).

于是对任意 q∈Q^r，

    q·ξ=0 ⇔ q₁+Σ_(a≥2)q_a(ξ_a/ξ₁)=0.                  (1)

只是在 R 中除以已知非零数；未断言 ξ₁ 或 ξ_a/ξ₁ 属于 K。

令 b_n=(b_(n,1),…,b_(n,r))∈K^r 为同一族 simultaneous algebraic approximants，K 是固定全实数域，d=[K:Q]。对原圆分主线 d=r。指定嵌入为 σ₀。假设 σ₀(b_n)→ξ，故 b_(n,1) 最终非零，代数比值

    η_(n,a)=b_(n,a)/b_(n,1)∈K

逼近真实实数 ξ_a/ξ₁。

不使用“σ(ξ_a/ξ₁)”这样的未定义表达式。其它嵌入下，η 的极限应从 σ(b_n) 的实际极限另行定义。

## 2. 精确 fractional ideal、饱和线格与 projective height

对任意非零 b∈K^r 定义

    I(b)=Σ_a O_K b_a,
    m_𝔭(b)=min_a v_𝔭(b_a),
    H_K([b])=(∏_(σ:K→R)||σb||∞)/N I(b).                (2)

这里 fractional ideal norm 取正有理值，v_𝔭(𝔭)=1；H_K 是 degree-d 的 relative multiplicative projective height。绝对高度是 H_K^(1/d)，不能遗漏这个 d 次幂。

对任何 c∈K*，I(cb)=(c)I(b)，而 ∏σ|σc|=|N_K/Q(c)|，所以

    H_K([cb])=H_K([b]).                                (3)

在 Kb⊂K^r 中的 saturated O_K-line lattice 为

    L(b)=Kb∩O_K^r=I(b)⁻¹b.                            (4)

I 未必 principal；不能声称总能除以一个全局 gcd 元素。公式(4)不要求 PID。取全实 Minkowski embedding，在相应 d 维实子空间内，其 Euclidean covolume 精确为

    covol L(b)=sqrt(|disc K|)·(∏σ||σb||₂)/N I(b).        (5)

这是 fractional ideal I⁻¹ 的 covolume 乘各嵌入线上伸缩因子；与(2)只差固定维数的 norm-comparison 因子及固定判别式。

**先去共同 content 的整数下界。** 若 q∈Z^r 且 f=q·b≠0，则 f∈I，故

    (f)I⁻¹⊂O_K,
    T_b(q):=|N(f)|/N I=N((f)I⁻¹)∈Z_(≥1).              (6)

它也是 q:L(b)→O_K 的 image ideal 的 norm。因此 saturation 并没有删掉有限处账本，而是把全部账本精确写成

    v_𝔭((f)I⁻¹)=v_𝔭(f)−m_𝔭(b)≥0.                    (7)

上述各式是本稿直接证明的代数事实，与原猜想真假无关。

## 3. 一个真正齐次的 sufficient criterion

定义指定实嵌入上的 projective distance

    e_n=max_(a,b)|b_(n,a)ξ_b−b_(n,b)ξ_a|
        /(||b_n||∞·||ξ||∞).                            (8)

式(8)只在 σ₀ 中计算。它对 b_n 或 ξ 的非零共同缩放不变。如果 ||b_n−ξ||∞≤Δ_n，则 e_n≤2Δ_n/||b_n||∞=O_ξ(Δ_n)。

若 q·ξ=0，选 |ξ_j|=||ξ||∞，由

    ξ_j(q·b_n)=Σ_a q_a(b_(n,a)ξ_j−b_(n,j)ξ_a)

得 |q·b_n|/||b_n||∞≤||q||₁e_n。其它每个嵌入只用通常三角不等式，不传播零关系。结合(2)、(6)：

    1≤T_(b_n)(q)
     =H_K([b_n])∏σ |q·σb_n|/||σb_n||∞
     ≤||q||₁^d H_K([b_n])e_n,                         (9)

前提是 q·b_n≠0。

因此，对每个固定 rational q，若在 q·ξ=0 假设下有同一无界子列上 q·b_n≠0 且 H_K e_n→0，即得矛盾。也可保留实际 fixed-q error 来得到更弱的方向性版本，不必要求所有 q 共用子列。

**与旧 additive-value exclusion 的区别。** q·ξ=c≠0 不会使 q·b_n/||b_n|| 变小，所以(9)不再排除任意 c∈K 的 affine value。r=1 时 H_K([b])=1、e_n=0；反设 qξ₁=0 已被 ξ₁>0 排除。这没有证明或要求 ξ₁ 无理。

projective height 也不具有旧 affine ideal 的固定加法平移不敏感性。例：在 Q 中，b_N=(1+1/N)(1,2) 的 projective height 恒为2；加固定向量(0,1)后，整数坐标是(N+1,3N+2)，gcd为1，高度变成3N+2。两个向量族均收敛到非零向量。

## 4. chart division 的完整 finite-place 账本

若 b₁≠0，则 η=(1,b₂/b₁,…,b_r/b₁) 的 common denominator ideal 精确为

    D_proj(b)={a∈O_K : aη∈O_K^r}
             =(b₁)I(b)⁻¹,
    v_𝔭 D_proj=v_𝔭(b₁)−min_a v_𝔭(b_a),
    N D_proj=|N(b₁)|/N I(b).                           (10)

故“除以第一个 algebraic approximant”不会让它的 numerator primes 免费消失；它们由(10)保留。也没有对真正 ξ₁ 求范数。

对旧主线，weighted equivariance 是逐项的代数恒等式：若 σ_g 由 ζ↦ζ^g 诱导，且 ν_g=sin(2πg/M)/sin(2π/M)，则

    ν_g σ_g(b_(n,a))=ε(g,a)b_(n,(ga)^+).                (11)

原 Rodrigues 的权重和共同归一化均有理，所以(11)直接由 u_ak 的定义成立。特别 σ_g(b_(n,1))→ξ_g/ν_g>0。因而所有 chart denominators 在无穷处最终 bounded away from zero，所有 conjugate ratios 有界；相应高度与 N D_proj 仅差依赖 M 的正有界因子。这里利用单个 primitive period 的正性，没有利用未知 mixed relation。

若先取公共整数 T_n>0 使 u_(n,a)=T_nb_(n,a)∈O_K，令 J_n=Σ_a O_Ku_(n,a)，则

    I_n=T_n⁻¹J_n,
    H_K([b_n])=(∏σ||σu_n||∞)/N J_n,
    D_proj=(u_(n,1))J_n⁻¹.                             (12)

这才是“在 pairing 前去 common content”的实际对象，不是某个单方向 u_n(q) 的 gcd。

与加入固定坐标1的 affine height 比较，设 I_n^+=∏_𝔭 𝔭^(max(m_𝔭(b_n),0))，则

    H_K([1:b_n])/H_K([b_n])
      = N(I_n^+)∏σ max(1,||σb_n||∞)/||σb_n||∞.          (13)

在本族的有界非零 archimedean limits 下，后一个乘积是固定上下界。故实质节约只能来自**所有坐标同时具有的正有限处 content**；单纯改写公共分母或 projective notation 不提供这种增长。现有材料没有给出 N(I_n^+) 或完整 J_n 的获胜无限阶估计。

## 5. 对本族的第二次过强性检验：Q 还是 K？

抽象(9)仅要求 rational q 的 nonzero pairing，本身不自动推出 K-independence。但 fixed-q norm argument 也适用于任何 fixed q∈K^r：先乘固定整数把 q 放进 O_K^r，各嵌入的 coefficient norm 只增加固定常数。

因此，只要某个具体 b_n 对 K-coefficient zero relations 也有 eventual nonzero，**无条件** H_K([b_n])Δ_n→0 就会排除所有 K-coefficient relations。

对现有 Rodrigues family，legacy Lemma 3 的( R6 )确实有这个扩张机制：

    ξ_q−b_m(q)
      =c_(M,q)(−1)^m m^(−s_*)4096^(−m)
        (log m+O_(M,q)(1)),     c_(M,q)≠0。             (14)

核查扩张所需的步骤：
- q↦U_q(k)、C_q、b_m(q) 及 ξ_q 都是实线性的。
- 对任意 nonzero real q，若一个完整反周期 block 的 U_q(k) 全为0，则 sine orthogonality 强迫 q=0；故 k_* 存在。
- U_q(h)=0 及 distinct Mellin exponents 的排序均不使用 q∈Q。
- 首项系数是非零 U_q(k_*) 乘固定非零 Gamma factor；所以相同推导对任意 fixed real q 有效，特别包括指定嵌入下的 K^r。

于是，在沿用(14)的解析输入时，q·ξ=0、0≠q∈K^r 也给 q·b_m≠0 eventually。无条件的 H_KΔ→0 将证明

    ξ₁,…,ξ_r 在 K 上线性无关。                         (15)

r=2 时它尤其排除 ξ₂/ξ₁∈K，而原题只要求该比值不在 Q。这是剩余的 coefficient-field strengthening；它不意味着排除 ξ₁∈K，因为真实常数1没有加回待证周期向量。

**审读边界。** 本节核查的是现有(14)的 proof 对 coefficients 的适用范围；没有重新认证全部旧 Rodrigues Mellin/Gaussian 解析推导。若不采用该 legacy 解析输入，则应保留条件性表述：projective criterion 的强度取决于其 nonzero lemma 实际覆盖的 coefficient field。仅 bilinear 文件中的“eventually Q-basis”不能被擅自升级为 K-nonzero。

若未来的 arithmetic bound 真正只由 q∈Q^r 且 q·ξ=0 推得，并没有 K-relation 版本，则不能由本节声称它会证明(15)。这与此前 translation audit 的限定方式相同。

## 6. 与 legacy工作的逐项比较

- `proof/MAIN.md` §§2–4、`proof/lemmas/02-algebraic-approximation.md`：已有 simultaneous finite algebraic approximants，随后固定 q 得 scalar b_m(q)。本稿不更换它们。
- `proof/lemmas/05-denominator-ideal.md`：已有 scalar b=u/T 的完整理想 (T,u)、Smith公式与所有 prime branches。本稿 J_n=(u_(n,1),…,u_(n,r)) 是 pairing 前的 vector content，和 (T,u_n(q)) 不同；两者没有自动有利的大小比较。
- `bisector-hermite-family/RATIO_SCHUR_IDEAL_ZH.md`：已有同一 q 的 cofactor ratio −A_N/B_N 及 denominator (B_N)/(A_N,B_N)。那是在逼近一个 ξ_q，仍有 additive algebraic-value strengthening。本稿逼近 [ξ₁:…:ξ_r]，对象和 quotient 不同，但“完整 gcd、numerator new primes 不可遗漏”的算术要求完全相同。
- `research/routes/integer-matrices.md`：早已直接针对 homogeneous target ξ 建立满秩整数行与 minors/gcd 判据，并明确

      min_(q∈Z^r\{0}) qᵀ[I+ε_n⁻² c_nc_nᵀ]q→∞
      ⇔ ξ 的坐标 Q-independent。

  对 normalized real target (1,ξ₂/ξ₁,…) 再做同一 Gram-minimum 论证，只是这个已知等价缺口的换坐标版本，不能算新机制。
- `docs/N12_PROOF_WITH_GAP.md` §§1,4,5：早已把 N12 化成一个 ratio irrationality，并区分 determinant/area growth 与第一最小值逃逸。此次不重启该 Type-I 构造。
- `research/routes/cutoff-projection.md` §4：已有 simultaneous integral-basis projection、全 embedding nonzero 与 direction gcd budget；投影误差和 gcd 增长仍未获胜。本稿不把 saturation 等同于一个免费的更小舍入误差。
- 文件名含 `PRIMITIVE_PROJECTIVE_SEPARATION` 的研究针对 differential/monodromy representation up to rank-one twist，不是这里的数值 period-vector projectivization；不能因为名称相似就视作本稿所需 height estimate 已有。

已读上述材料的现存正文。若干历史原报告链接指向此 workspace 未 materialize 的文件；没有把未读链接当作已独立核验内容。

## 7. 当前明确停点

一个合法的 homogeneous norm criterion 已经得到，公式(2)、(6)、(9)、(10)精确闭合 scale 与 finite-place 的记账。它通过“rank1不要求Catalan无理、不能自动排除 ξ_q∈K”的 first test。

但是，没有证明任何新的 common-content 增长或 projective-height 上界。无条件 uniform certificate 在该 Rodrigues nonzero lemma 下又有(15)的强化；若改成仅在 rational zero relation 下求证，则必须提供尚缺的 relation-specific arithmetic 输入。若仅将其改写成 minima escape，则重复 legacy 的等价阻塞。

因此本轮判定是：**formulation 有效、绝对尺度缺陷修复；尚无新的算术收益，且需防止相对 coefficient-field 过强性。** 不以 projectivization 本身重新启动旧辅助优化。

## 附：CDT conductor-3 theorem 的独立 primary 核查

已直接读取固定版本：Frank Calegari、Vesselin Dimitrov、Yunqing Tang，*The linear independence of 1, ζ(2), and L(2,χ₋₃)*，arXiv:2408.15403v2，2024-09-16；v1 为2024-08-27。arXiv 元数据将 v2 标为 submitted version；本文不额外宣称正式发表状态。固定 PDF 有218页，区别于作者网页此次返回的220页版本。

- 元数据：https://arxiv.org/abs/2408.15403v2
- 固定正文：https://arxiv.org/pdf/2408.15403v2

Theorem A，printed/PDF p3，明确证明 1,π²,L(2,χ₋₃) 在 Q 上线性无关。由于 ζ(2)=π²/6，与标题中的说法等价。其 normalization 是

    L(2,χ₋₃)=Σ_(n≥0)((3n+1)⁻²−(3n+2)⁻²)
             =−∫₀¹ log x/(1+x+x²) dx.

χ₋₃ 是 conductor 3 的 odd quadratic character，不是 χ₋₄；不能将其误写成 Catalan 的交错奇数平方倒数级数。

PDF p4 明列

    D(e^(πi/3))=(3√3/4)L(2,χ₋₃),
    D(e^(2πi/3))=(√3/2)L(2,χ₋₃).

所以当前 ξ normalization 在 M=3 的唯一坐标是 L，在 M=6 是 3L/2；对应 Milnor rank-one 原题早已只需正性。该 theorem 并不自动证明 √3L 无理：乘非有理代数因子不保持“与1的Q-independence”。同样，它没有给出 Catalan G 与 √3L 的 ratio irrationality，也没有覆盖任意 conductor。作者在 p4 亦明确说明该结果没有直接解决双曲体积之间的有理关系问题。

此次确认了前一 literature map 中该特定 theorem 的真实性和归一化，但没有据此给 projective content 的新高度界；本稿(2)–(15)的逻辑核查不依赖 CDT theorem。
