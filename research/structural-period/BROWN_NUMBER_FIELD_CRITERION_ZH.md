# Brown 型 determinant 方法的原数域单关系准则

2026-10-01。已通过独立审读，见 [BROWN_NUMBER_FIELD_CRITERION_REVIEW_ZH.md](BROWN_NUMBER_FIELD_CRITERION_REVIEW_ZH.md)。对象是原实圆分域 K 的一个指定方向 Ξ_q，不假设其它方向或其它嵌入的 period 有理或为零。本文给可直接核验的充分条件、真正 coefficient lattice 与所有共轭的矩阵界；没有证明这些条件已在一般 M,q 达到严格阈值。

## 0. 可用结论

假设同一实际矩阵在每个实嵌入都有精确分解

G_σ=σ(A)+Ξ_σ σ(B)， A,B∈Mat_N(K)，

其中 G_id 是实际 signed Gram，Ξ_id=Ξ_q。若在反设 Ξ_q=0 下 G_id 非退化，则 detA≠0。令

Λ={c∈O_K^N:Ac∈O_K^N，Bc∈O_K^N}， I=[O_K^N:Λ]。

那么

I·|Norm_(K/Q)detA|=[O_K^N:AΛ]∈Z_(≥1)。             (0.1)

因此一个真正的单关系反证充分条件是

I·U_id·∏_(σ≠id)U_σ<1，                            (0.2)

其中 U_id≥|detG_id|，而 U_σ≥|det(G_σ−Ξ_σσ(B))|。其它 Ξ_σ 必须保留。这不是把 Brown 的标量 irrationality 定理直接改名为线性独立结论。

对当前 full-grid H_L 两参数构造，B 为整数矩阵，Λ 中 B 条件自动成立。该族与 primitive W^nS_n 不同，其容量、basis shift 和有限处格均须独立计账。

## 1. 一手阅读及一个局部表述问题

已读 Francis Brown, *Mellin transforms, transfinite diameter and rational approximations of integrals* 的 arXiv:2604.20741v1 §§3、7、8，并对照 Oxford ORA 的正式发表于2026-08-19版本：

- https://arxiv.org/abs/2604.20741
- https://doi.org/10.1080/10586458.2026.2695605
- https://ora.ox.ac.uk/objects/uuid:15b46bec-e678-4996-92a0-31740741c2d3

两版的 Lemma7.8 均已按原 PDF 页面核对；正式发表版本可由 Oxford ORA 的公开存档取得。

本文实际使用的输入是 §3 的 Gram/Andréief 结构、§7.2 的清分母矩阵与非零小线性形式框架，以及 §8 对正性之外非退化的单独要求。§8.2 的 de Rham determinant 是可追踪分母的形式对象；单独对另一实或 p-adic realization 求值，不会让原未知实数关系自动在该 realization 成立。

### 1.1 Lemma7.8 的字面条件不能单独引用

arXiv v1 印刷p23与正式版印刷p24（PDF文件第25页）均只写 d_N|detQ_N|→0 的条件。作为其显示的一般矩阵陈述，这不足以推出 period span 的维数大于1：取 ξ=1/2、Q_N=ξI_N、d_N=1，则 detQ_N=2^(−N)，且 detQ_N∈Z[ξ]，但 ξ 的 Q-span 仍为一维；也可把1加入 period 列表。

准确缺项是**评价多项式的次数与假想有理 period 的固定分母**。若 detQ_N 在固定 periods 中的总次数≤D_N，而所有这些 periods 的共同有理分母为 q，则真正非零整数是

q^(D_N)d_N detQ_N。

因而需证明该量趋零。在线性 entries 情形 D_N≤N，一个与未知固定 q 无关的充分条件是 (d_N|detQ_N|)^(1/N)→0。若矩阵 entries 允许任意增长次数，则必须按实际 D_N 计，不能统一用 N 代替。

上述次数修正直接排除的是“全部 ξ_i 都有理”。若要进一步推出 dim_Q span{ξ_i}>1，还须 period 列表包含1，或至少包含一个已知非零有理 period；无此条件，维数1也可能表示全部 ξ_i 是同一个无理常数的有理倍数。本文不把这两种结论无条件等同。

这只是该单独引理的局部简写不足。本文没有由此否定 Brown 的主 transfinite-diameter 条件、Theorem7.2 或其具体 ζ(2) 应用；在 e_N/N→∞ 等实际增长条件下，严格的指数净负量能吸收固定 q^N。以下证明完全不依赖 Lemma7.8。

## 2. 同一关系闭合必须先于 determinant

固定 totally real K，r=[K:Q]，并指定一个实嵌入 id。要求先在原几何评价中证明

G_id=B_id Ξ_q+A_id， A,B∈Mat_N(K)。               (2.1)

这里矩阵每一 entry 都必须只含同一个 Ξ_q。仅知道每一 entry 是若干原 periods 的线性形式不够；它们若还含其它未控制 directions，反设 Ξ_q=0 后不一定落入 K。

对 σ≠id，另由对应几何角、权和代数系数的运输定义真实实数 Ξ_σ 及 G_σ，并验证

σ(A)=G_σ−Ξ_σσ(B)。                                (2.2)

(2.2) 是对代数余项 A 的嵌入恒等式。记号 Ξ_σ 不表示给未知 transcendental period 指派一个代数 Galois 共轭，更不能由 Ξ_id=0 推 Ξ_σ=0。

实际 signed Gram 的非退化只证明反设下 detA≠0，并不单独否定反设。B≠0 确认 entries 仍带目标；下一节给对称定号情形更强的 determinant 保留命题，但它仍不能代替 (0.2)。

## 3. 真正的 coefficient lattice 和范数整数

由于 A,B 的 entries 在 K，Λ 含某个整数 d 的 dO_K^N，故是有限指数满格。不要求 Λ 在 O_K 上自由；使用其 Z 格即可。

反设 Ξ_q=0，若 G_id 非退化，则 detA≠0，因此 AΛ 也是满格且包含于 O_K^N。Minkowski 实空间的实线性变换 A 的 determinant 为 Norm_(K/Q)detA。比较 Λ 与 O_K^N 的 covolumes，得到 (0.1)。O_K 的 discriminant 因子在同一空间的比值中精确抵消，不能无故再付或省略一份变化的格。

若 B∈Mat_N(O_K)，令 dA=C∈Mat_N(O_K)，取 O_K 的整数基把 C 表成 rN×rN 的整数乘法矩阵 ρ(C)。设其整数 Smith factors 为 s_i，则

I=∏_(i=1)^(rN) d/gcd(d,s_i)，                     (3.1)

约定 gcd(d,0)=d。这是模 d 映射的像大小；等价于 Λ 是该映射的核。它与所选 common denominator、整数基无关。若 B 也需条件，改用堆叠矩阵 (dA;dB) 的模 d 核，不能忽略 B。

因此单个 N 只要取得 (0.2) 就足以矛盾。对增长族，令 e_N>0，要求非退化在无限子列成立，并在该子列证明

limsup [log I_N+log U_id,N+Σ_(σ≠id)log U_σ,N]/e_N<0。  (3.2)

没有任何“其它 periods 都有理”的假设，也没有未知有理 period 的 q^N 因子，因为反设是精确零，代数余项 A 本来已在 K；方向 q 的固定系数分母则仍须在 Λ 中保留。

### 3.1 determinant-only 的另一合法格

若只取得一个 integral ideal 𝔡_N，使 𝔡_N detA_N⊂O_K，则

Norm(𝔡_N)|Norm(detA_N)|≥1。

可用其代替 I_N，但两者是不同的清分母对象，不应无证相等。左右矩阵清分母 LAR∈Mat_N(O_K) 也给 |Norm(detL·detR·detA)|≥1；它未必达到 coefficient lattice 或 determinant ideal 的最优费用。

## 4. 指定嵌入的 signed Andréief 与非退化

设实际 G_ij=∫f_i f_j dμ_q，μ_q 为有限实 signed measure。只需有关积可积，Andréief 的展开仍给

 detG=(1/N!)∫ det(f_i(z_j))² dμ_q(z₁)…dμ_q(z_N)。

由 total variation 而非 signed 总质量，取得

|detG|≤||μ_q||^N/N! · t_M(supp|μ_q|)²，            (4.1)

t_M(K)=sup_(z₁,…,z_N∈K)|det(f_i(z_j))|。

若 μ_q 混合符号，函数代数独立、image 有开集或全 moment pairing 非零，均不自动推出所选有限矩阵非退化。例 μ=x dx 在 [−1,1]、基{1}时 Gram=0，而 μ不为零。

同目标 full-grid signed Gram 构造提供了更强的可检验路线：一个仅含 q 支持中最小角的 V 外条带；在其 regular image 小矩形上，推前 signed density 有固定同号正下界；整数 Legendre tensor basis 给全部系数向量的统一 L²下界；再以 V^J、J=KD+J₀ 压制其它角。需要完整保留 image 独占性、次数控制、basis 高度及 J 的容量/分母成本。这些条件须对具体构造逐项验证；本节不以一般正性定理代替独占条带与全向量 L² 的证明。

### 4.1 对称定号时，determinant 确实保留目标变量

一个可直接使用的小引理：若 G=A+ΞB 是实对称定号矩阵，B 实对称且非零，则 det(A+TB) 是非恒定实多项式，次数恰 rank B。

证明：先将 G、A、B 同乘整体符号，使 G 正定；G^(-1)B 与对称矩阵 G^(-1/2)BG^(-1/2) 相似。后者可对角化，其非零特征值数量等于 rank B。于是

 det(A+TB)=detG·∏_(j=1)^N[1+(T−Ξ)λ_j]，

非零最高项恰由全部非零 λ_j 产生。负定情形相同。没有定号/对称假设时 B≠0 不够，例如 I+T[[0,1],[0,0]] 的 determinant 恒为1。

本引理确认 determinant 没有意外完全失去目标变量；它不说明 Ξ=0 不可能。反设后的 detA 仍须经过全部嵌入及有限处分母的 (0.2)。

## 5. 其它嵌入必须控制完整 correction matrix

令 C_σ=G_σ−Ξ_σσ(B)。仅用 |detG_σ|+|Ξ_σ|^N|detσ(B)| 不是合法上界，因为漏掉所有混合 minors。

一个始终合法的粗界是

|detC_σ|≤∏_(i=1)^N (||row_iG_σ||₂+|Ξ_σ|·||row_iσ(B)||₂)。 (5.1)

也可用 operator norm 的 N 次幂。若要保留更强的几何小量，必须控制完整展开

 det(G−ξB)=Σ_(k=0)^N (−ξ)^k Σ_(|I|=|J|=k)
 (−1)^(ΣI+ΣJ)detB[I,J]·detG[I^c,J^c]。             (5.2)

这是逐行选择加 Laplace 展开的恒等式，不含遗漏的组合系数。对每个 G minor 可以再用相应双 Vandermonde / Andréief 界，或在 B 具有独立积分表示时处理完整混合测度；任何方法均需明确包含 k=1,…,N−1。

Ξ_σ 是固定 M,q 的有限实常数，可以用原 period 的统一绝对值界显式控制。即使其常数 log 在 N=o(e_N) 时属较低阶，σ(B) 的 binomial/basis 高度仍随 N 增长，不能一起丢掉。

## 6. 当前 full-grid 矩阵的同对象接口

同目标 full-grid 构造取 R=x²+y²、V=4H_L²/(1−R)²；每个 monomial integral 的 period 系数为整数

β(i,j)=binom(2j,j)binom(Lj+i,2j)。

因对所有角相同，乘法闭合给 G_q=BΞ_q+A_q，B∈Mat_N(Z)。它与 primitive 的 Hermite 消去器不同，不能移植旧 primitive 的 denominator ideal 或真实指数率。

对其固定整数基（包括 V^J shift），§3 的 Λ 恰与该稿 §5相同；§5的 Smith formula 与 norm index 可直接适用。基在其它嵌入不变，但 signed cycle 和权 ν_a 必須全部运输，故该稿 §6 的式子正是 (2.2)，其中 B无需σ。

眼下缺少的是 I_N 的全参数渐近，以及包含全部 correction terms 的 U_σ。没有这些输入，本报告只给严格 sufficient criterion，没有任何 M,q 的新独立性证明。
