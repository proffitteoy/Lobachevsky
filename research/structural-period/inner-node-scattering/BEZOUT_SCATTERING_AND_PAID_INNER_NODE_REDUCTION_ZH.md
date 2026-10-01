# Bezout scattering 核与付费的内部负节点归约

2026-10-01。新的本地原创推导，待独立审读。本文继续处理原实际 signed determinant，不假设相消已发生，不把其它 embeddings 的真实 periods 置零。

## 0 本轮实际推进

1. 给出 B⁻¹ 的 exact Bezout kernel，直接实现 B⁻¹G_σ 的 finite-rank scattering operator；modular inverse、degree、sign、normalization 和 denominator 成本均明确
2. 利用负节点与 P 的零点之间的严格分离，证明符号校正后的 B⁻¹ **逐项非负**。这绝不是 PSD；B 仍有交替惯性
3. 对最低 active Fourier index a_σ=1 的剩余分支，改进真实 Laplace 最大点处的 Jensen error，将实际节点主导区从 λ≥2 推进到 λ≥5/4，使用精确有理证书
4. 在其余 λ>1/2 区间，actual signed 问题可精确 Schur 归约到最靠内的至多⌊h/12⌋个负节点。外部 determinant 与纯离散块指数接近，但内部 Schur correction 必须完整保留
5. 原负预算所需的共振转化为该小核心的明确 relative eigenvalue 条件。本文没有证明此共振；已证的 operator 小误差远大于所需谱隙，不能据“小”字删去它

所有结论仍仅约束原 family 配合当前算术证书的路线，不构成原猜想对其它方法的必要条件，也不证明或否定原 conjecture。

## 1 固定对象与修订后来源

仍取

    E(t)=∏_(k=N+1)^(N+h)(t−s_k)，s_k=−(Mk)²，
    P(t)=t^dD_N(t)^5，β_k=P(s_k)/E′(s_k)，
    B=Vdiag(β_k)V^T，V_(i,k)=s_k^i，v(t)=(1,t,…,t^(h−1))^T。

P(s_k)≠0，所以 B 可逆。实际 A∈Mat_h(K) 满足

    G_σ=σ(A)+Ξ_σ^anB，
    detσ(A)=detB·det(B⁻¹G_σ−Ξ_σ^an I)。             (1.1)

Ξ_σ^an 是从 σ(c(k)) 重新定义的实级数。σ 只作用于代数 coefficients；本文从未把这个 period 当成 K 元素或赋予 p-adic 值。只有 Ξ_id^an=0 是原指定反设。

本稿使用修订后的 dominance 输入：

`../lobachevsky-signed-dominance-recurrence/SIGNED_NODE_DOMINANCE_AND_EXACT_DISPLACEMENT_RECURRENCE_ZH.md`

SHA256 `7394854e98decb8ea0a9b714f3cf84d1312d232b2d9a0808e9af47cda6c99c49`。该版明确只证明指数上界，并保留 normalized numerator 的尺度与 h^10 费用。其旧 hash 和快照已有独立 revision record。

其它来源包括 signed Loewner 稿 `0c6ee0b97c139c72aede2f8a58fa32c08a3d9c3f6b196b13c31f2ce91c3a20eb`、全嵌入稿 `f02fd55a0f4120c1cbf48d95b03930b23b647a630df602fc8b8174ab3b359701`；完整路径和 binding 见 `PROVENANCE.json`。

## 2 B⁻¹ 的 exact Bezout kernel

### 2.1 Modular inverse 和 interpolation

存在唯一 deg U<h 的 U∈Q[t]，使

    P(t)U(t)≡1 mod E(t)。                          (2.1)

原因是 P 与 E 的零点不交。显式公式为

    U(t)=∑_k E(t)/[(t−s_k)P(s_k)E′(s_k)]，
    U(t)/E(t)=∑_k1/[P(s_k)E′(s_k)(t−s_k)]。        (2.2)

由 Lagrange evaluation basis，

    K_B(t,u):=v(t)^TB⁻¹v(u)
       =[E(u)U(t)−E(t)U(u)]/(u−t)。                (2.3)

右侧实际上是 bidegree≤h−1 的 polynomial。t=u 时取导数极限 E′(t)U(t)−E(t)U′(t)。不存在对角 pole。

对 continuous signed measure dω_σ=Pρ_σ/E·dt，定义 polynomial 空间上的 operator

    (T_σf)(t)=∫_0^∞K_B(t,u)f(u)dω_σ(u)。

它在 monomial coefficient basis 中恰为 B⁻¹G_σ。因而 (1.1) 是这个真实 finite-rank scattering operator 在标量 Ξ_σ^an 处的 characteristic determinant。不是将 Ξ 应用代数 automorphism 后得到的新 relation。

### 2.2 Inverse 的真实 denominator 成本

B 的条目是原 monic rational function 在无穷远的 t⁻¹ coefficient，所以 B∈Mat_h(Z)，且

    detB=(−1)^(h(h−1)/2)∏_k P(s_k)≠0。

(2.3) 中 t^(h−1) 的 coefficient 正好是 U(u)，故 U 的 coefficient vector 是 B⁻¹ 的最后一行。于是

    (detB)U∈Z[t]， (detB)K_B∈Z[t,u]。               (2.4)

这记录了 scattering inverse 的合法清分母。它不是新的 actual-constant 正内容；不能一边使用 B⁻¹ 的解析优势，一边丢掉 detB 的算术尺度。

### 2.3 与 (Mh) normalization 的匹配

令 c=(Mh)²，并定义

    P̄(t)=c^−(d+5N)P(ct)， Ē(t)=c^−hE(ct)，
    Ū(t)=c^(d+5N)U(ct)。

则 Ū 是 P̄ mod Ē 的唯一 degree<h inverse，且同一 Bezout 公式给 B̄⁻¹。精确 kernel 缩放为

    K_(B̄)(t,u)=c^(d+5N−h+1)K_B(ct,cu)。            (2.5)

它与原 determinant 的 c^(h(d+5N)) 尺度相容。没有新的免费坐标变换。

## 3 Newton 正系数结构：只主张 entrywise 符号

写 z_k=−s_k=(Mk)²，按 k 递增。它们全部大于 (MN)²。对 z>(MN)²，令

    f(z)=z^−d∏_(l=1)^N(z−(Ml)²)^−5>0，
    ε_P=(−1)^(d+N)。

则 1/P(−z)=ε_P f(z)。除 N=d=0 的常数情形外，f 严格 completely monotone：每阶 derivative 的符号由各 reciprocal power 的 Leibniz 展开直接给出。

令 a_m=(−1)^m f[z_(N+1),…,z_(N+m+1)]。由 divided-difference mean-value theorem，a_m>0；常数情形 a_0=1、a_m=0（m>0）。于是

    ε_P U(t)=∑_(m=0)^(h−1)a_m E_m(t)，
    E_m(t)=∏_(r=1)^m(t+z_(N+r))。                  (3.1)

这既是完整 interpolation identity，也处理了 h=1 与 N=d=0。

将 E=E_mF_m 代入 (2.3)，得到

    ε_P K_B(t,u)=∑_m a_m E_m(t)E_m(u)
                            ·[F_m(u)−F_m(t)]/(u−t)。 (3.2)

F_m 具有正 coefficients，其 divided difference 也具有非负 bivariate coefficients。故

    ε_P B⁻¹ 逐项非负。                             (3.3)

若 P 非常数，则 a_(h−1)>0，最后一个 term 已使全部 coefficients 严格为正。

**这不是 PSD。** 例如 P=1、h=2、E(t)=(t+a)(t+b) 时，

    B⁻¹=[[a+b,1],[1,0]]

逐项非负，却 determinant=−1，必有一个负 eigenvalue。一般 B 与 B⁻¹ 仍有已核交替惯性。signed ω_σ 也不因 kernel 的 entrywise 符号而变成正测度；本稿没有从 (3.3) 推出尚未证明的 spectral positivity 或 resonance。

## 4 低频1的真实最大点改进

沿用 relative Gram

    R_(σ,h)=D^−1/2 C G_σ C^TD^−1/2，D=diag(|P(s_k)E′(s_k)|)，

以及已付完整 product／factorial／tail 费用后的 exponent

    Γ_(λ,a)=sup_(x≥0){K_λ(x)−2πax}−W_min(λ)，
    K_λ(x)=4I_λ(x)+I_(λ+1)(x)，
    W_min(λ)=8λlog(2λ)+(2λ+1)log(2λ+1)−10λ−2。

这里 K_λ 与 Bezout kernel K_B 是不同对象，下标始终保留。

对 a=1，唯一 maximum x_* 满足

    8 arctan(λ/x_*)+2 arctan((λ+1)/x_*)=2π。

故 x_*≥λcot(π/5)>4λ/3。后一严格不等式由 sin²(π/5)<9/25，即 (53/25)²<5，直接证明。

对所有 L>0，∂²I_L(x)/∂L²≤1/x。在真实 maximum x_* 处作原 weighted Jensen/Taylor comparison，误差因此改进为

    K_λ(x_*)≤5I_(λ+1/5)(x_*)+2/(5x_*)
             <5I_(λ+1/5)(x_*)+3/(10λ)。

所以

    Γ_(λ,1)≤D_*(λ):=
      10(λ+1/5)[log((λ+1/5)/sin(π/5))−1]
                         +3/(10λ)−W_min(λ)。        (4.1)

这是在真实最大点处的 bound，不是对所有 x 免费替换更小 remainder。

### 4.1 全部 λ≥1/2 的 uniform upper exponent

令 t=1/λ∈[0,2]。求导后，用三个 elementary log bounds，得

    D_*′(λ)
      =−10log(2sin(π/5))+10log(1+t/5)
                            −2log(1+t/2)−3t²/10
      <−20/13+t−t²/4+(2/75)t³
      ≤−20/13+91/75=−317/975<0。                  (4.2)

这里使用 sin(π/5)>7/12、log(7/6)>2/13、log(1+y)≤y−y²/2+y³/3（0≤y≤1）及 log(1+y)≥y−y²/2。末尾 polynomial 在 [0,2] 递增。

又以 log(6/5)≤137/750、log2>56/81 得

    D_*(1/2)<7log(6/5)+3/5−2log2
       ≤10043/20250<1/2。                           (4.3)

log2 的界来自 2atanh(1/3) 的前两项，余项正。故所有 λ≥1/2、a≥1 均满足

    Γ_(λ,a)<1/2。                                  (4.4)

这只是 upper exponent，并未声称 relative Gram 真正增长到该率。

### 4.2 Actual dominance 推进到 λ≥5/4

(4.2) 表明只需检查 λ=5/4。用 sin(π/5)>7/12 及 e^(12/25)<5/3，得

    2D_*(5/4)
      <log[(5/3)(87/35)^29/((5/2)^20(7/2)^7)]<0。

最后的 exact rational ratio 为

    7884006145722225659786915980287032625080636515894346994419761152
      /9420840448582813564041143840203318404746823944151401519775390625 <1。

所以 λ≥5/4 时，全部 embeddings 的 relative Gram 仍有严格负 exponent。依照已证明的 actual signed dominance：非零 Ξ 分支由纯离散 determinant 主导；零 Ξ 分支保留 continuous positive Gram。当前算术证书不能在这个渐近区间靠 signed cancellation 产生负预算。

因此仍需研究的低频区被进一步收窄为 1/2<λ<5/4。此结论是对当前已给 certificate 的严格迭代，不是原猜想的参数必要条件。

## 5 相消只需在最内部 h/12 节点上继续处理

以下考虑任意 fixed λ>1/2；低频剩余区最需要这个结果。取 θ=1/12，并分割 negative nodes：

    I_h={k:N<k≤N+floor(h/12)}，
    O_h={N+floor(h/12)<k≤N+h}。

I_h 是靠近原 numerator zeros 的内部节点层，维数 n_h=floor(h/12)。

已核 denominator potential 满足

    W_λ′(λ+r)=4log((2λ+r)/r)
                      +log((2λ+1+r)/(1−r))。

λ≥1/2、0<r<θ 时，它至少为 4log(1/r)+log2。积分给

    W_λ(λ+θ)−W_min(λ)
      ≥4θ(1−logθ)+θlog2
       =1/3+(1/3)log3+(3/4)log2>7/6。             (5.1)

最后只用 log3>1、log2>2/3。

令 R_abs 是 continuous absolute Gram 在同一 D,C basis 下的 positive relative matrix。原 uniform diagonal proof 与 (4.4)、(5.1) 一起给

    limsup h^−1log tr(R_abs,II)≤1/2，
    limsup h^−1log tr(R_abs,OO)≤−2/3。

每个 signed cross entry 可由 absolute-measure Cauchy–Schwarz 控制，故

    ||R_IO||²≤tr(R_abs,II)tr(R_abs,OO)。

于是得到全部费用已支付的 block bounds

    limsup h^−1log||R_II||≤1/2，
    limsup h^−1log||R_OO||≤−2/3，
    limsup h^−1log||R_IO||≤−1/12。                 (5.2)

这里只写 limsup upper bounds；并未将它们改写成未经证明的精确指数等式。floor(h/12) 的处理也已包含：每个外部 node 都严格满足 k/h>λ_h+1/12。

## 6 Exact signed Schur scattering：小 correction 不准删除

固定 ξ=Ξ_σ^an≠0。S=diag(signβ_k)，原相对矩阵为 R−ξS。由 (5.2)，外部块

    A_O=R_OO−ξS_O

最终可逆，且 ||A_O⁻¹||≤2/|ξ|。精确 Schur core 为

    A_core=R_II−ξS_I−Q_h，
    Q_h=R_IO(R_OO−ξS_O)⁻¹R_OI。                    (6.1)

对每个 c<1/6，(5.2) 给 ||Q_h||=O(e^−ch)，常数可依赖固定非零 ξ。完整 determinant identity 是

    det(R−ξS)=detA_O·detA_core，
    detA_O=(-ξ)^|O_h|detS_O·[1+O(e^−c′h)]，c′<2/3。 (6.2)

这将所有尚未排除的 actual signed cancellation 精确保留在 n_h≤h/12 的 core 中。Q_h 没有被丢掉。

必须强调：所需谱隙可能是 e^−Ch，C 远大于1/6。一个 O(e^−h/6) 的 operator correction 可能完全决定这种更细尺度的 determinant。因此不能由 (6.1) 擅自用 R_II−ξS_I 代替 A_core，也不能在接近 singularity 时把 operator approximation 升格为 relative determinant approximation。

若 ξ=0，则不使用 A_O⁻¹ 的这个论证，不除以 ξ。该 embedding 在 common paid positivity 下本来没有 continuous／discrete 相消因子。

### 6.1 同时保留正 envelope 的 exact Schur core

按 common paid positivity 取 ε_σ，使 R_P=ε_σR>0，令 η=ε_σξ。正 envelope 在 relative basis 中为

    E_rel=R_P+|η|I。

其外部块 E_O=R_P,OO+|η|I>0，core 为

    E_core=R_P,II+|η|I
                     −R_P,IO E_O⁻¹R_P,OI ≥|η|I。  (6.3)

最后的不等式来自 PSD Schur/variational identity，不需要假定 P 的最小 eigenvalue 有已知下界。

用 ε_σ 版本的 actual A_O、A_core，精确相消比为

    |detĀ_σ|/detE_σ
       =(|detA_O|/detE_O)·(|detA_core|/detE_core)。  (6.4)

第一个 factor 的 log 为 O(h e^−c′h)，c′<2/3；第二个 factor 才是必须保留的小核心。令

    K_core=E_core^−1/2 A_core E_core^−1/2。

它是实 symmetric matrix，其 eigenvalues κ_(σ,j) 给出第二个 factor 的绝对 determinant。为核对其范数，先置 A_base=R_P,II−ηS_I、E_base=R_P,II+|η|I，则 ±A_base≤E_base；actual 和 envelope 的两项 Schur corrections 的 norm 均为 O(e^−ch)。再用 E_core≥|η|I，得到 ||K_core||≤1+O(e^−ch)，c<1/6。但没有证明任何 κ 远离0或靠近0。

## 7 核心仍是 actual algebraic Loewner matrix 的 Schur complement

上述 relative normalization 只用于 analytic estimates。回到不含 periods 的实际 algebraic Loewner H，按相同 I_h、O_h 分块，有

    H_core=H_II−H_IO H_OO⁻¹H_OI，
    Δ=detH_OO·detH_core/W²。                       (7.1)

H_core 与 (6.1) 的 actual relative core 通过已明确的 D、ε congruence 对应。它仍属于 K；无需给 Ξ 定义 Galois action。

在原指定零关系与 common positivity 下，指定 embedding 的 H 为定号矩阵，所以其所有 principal blocks 可逆；因 H_OO∈Mat(K)，其 determinant 非零也在全部 σ 下保持。若不采用该反设，则只在确实检查到 H_OO≠0 或应用相应渐近 dominance 后使用 (7.1)，不可任意除以零 block。

由上一稿的 exact generator update，H_core 仍有 rank-two displacement，更新的两个 generators、diagonal 和 node differences 全部保留。其 dimension 已从 h 减至 floor(h/12)。这不表示 matrix rank 为2。

有限处的真实等式仍为

    v_𝔭(Δ)=v_𝔭(detH_OO)+v_𝔭(detH_core)−2v_𝔭(W)。 (7.2)

所以不能把大外部 determinant 或 Vandermonde 成本免费删去。到目前为止，(7.2) 是 exact interface，尚未得到新 uniform pivot 内容定理。

## 8 当前预算要求的核心精度

令 m=#supp(q)。primitive Galois action 的精确计数给 #{σ:a_σ=1}=m。在原指定零关系下，潜在低频 active groups 至多

    m_eff=m−1_(q_1≠0)。

其它零 period groups 还应删去，但不预设它们为零。高频 groups 的 cancellation 已证明为 o(1)，λ≥5/4 时全部 groups 都如此。

对剩余 1/2<λ<5/4，当前 arithmetic/envelope ledger 的正下界仍为 gK(λ,M)h²，其中

    K(λ,M)=(10λ−2)logM+1+2(λ+1)log2−2logπ>0。

如果还试图利用同一精确账目证明负 h² budget，则这些小 cores 的 log-determinant deficit 必须补偿至少该正量。外部 factors 的 log=o(1)，而所有 cores 的总 dimension≤m_eff floor(h/12)。因此若 m_eff>0，至少需要证明其中某个 relative core eigenvalue 满足

    |κ_(σ,j)|≤exp{−[12gK(λ,M)/m_eff+o(1)]h}。       (8.1)

这比早先全部负节点上的半秩平均要求更集中；κ 是此处的 Schur-core relative eigenvalue，不应误认成早先的 |1−λ|/(1+λ)。m_eff=0 时不作除法；相消总量已为 o(1)。

(8.1) 依然只是这份固定策略必须补出的尺度，并非已知真实共振。特别必须使用带完整 Q_h 的核心，因为已知 Q_h 上界远不足以控制如此小的谱隙。

## 9 原创 exact QA

`check_bezout_scattering_exact.py` 只使用 Python 标准库和 Fraction：

- 240组 modular inverse identities、240组完整 Bezout inverse matrices、240组 positive Newton reconstructions
- 240组 (Mh) inverse-kernel scaling
- 33组 exact signed Schur ratio factorizations 与33组 positive Schur-envelope margins
- 7项全参数 proof 使用的 exact rational certificates
- 232项 primitive low-frequency embedding/support 计数

全部通过，结果保存在 `exact-checks.json`。没有数值 period、没有浮点 eigenvalues、没有从有限实例推断一般定理。正文的一般证明承担 uniform 参数结论。

本轮没有越过最后的相消门槛，但已将它变为一个更小、保持代数 Loewner structure、保留实际 Schur correction 和全部费用的明确问题。后续要证明的是这个小核心的真实 arithmetic／spectral 结构，而不是继续优化已经排除的正 majorant。
