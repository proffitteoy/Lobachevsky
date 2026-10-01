# 全嵌入的实际上率与当前 total-variation 证书的严格边界

2026-10-01。新的本地原创推导，待独立审读。以下给出同一实际 determinant 的可计算 h² 上率；同时证明，在 N/h→λ>1/2 的参数区间，把已审算术证书与第9节的完整 total-variation Heine majorant 配合，不能得到渐近负净预算。

**边界只针对这一个 total-variation majorant 与当前算术证书的组合。它不是实际 signed determinants 的下界，不否定原零关系、不否定整个 family，也不排除更强算术证书、保留符号抵消的解析方法或其它参数区间。**

## 0 绑定输入与主要结论

实际常数及全局预算输入：

`../lobachevsky-good-prime-actual-content/ACTUAL_SQUARE_BASIS_CONTENT_AND_GLOBAL_BUDGET_ZH.md`

SHA256 `e04a398b8d3db314a5d8fd6d8829b25088944c85ab197873feca6bbecb08cbdb`。

其独立审稿：

`../lobachevsky-good-prime-actual-content-audit/INDEPENDENT_ACTUAL_CONTENT_AND_LEDGER_REVIEW_ZH.md`

SHA256 `7cd922105755fb37152cf8066fe486aca75722c434cf2e5d47d62f90d1eab679`。

记源稿 normalized actual matrix 为 Ā_σ，N/h→λ>1/2，d=O(√h)，d≥0。只在指定 embedding id 使用原反设 Ξ_q=0。得到：

1. 对每个 σ，明确的一维严格凹优化给上率 U_σ(λ)，并证明

       limsup h^−2 log|det Ā_σ| ≤ U_σ(λ)。             (U)

   非指定 embeddings 的所有负节点/full-rank correction 均保留在 U_σ 的定义中。

2. 令 V_σ,h 为源稿 (9.3) 右端按同一 (Mh) 尺度归一化后的 **完整 total-variation moment determinant**。则 |det Ā_σ|≤V_σ,h，并且

       liminf h^−2 log V_σ,h
          ≥ C_λ(0)−2−2logπ−2logM。                   (L)

3. 把 V_σ,h 代入源稿的精确 norm 上界，记该正数上界为 B_h。则

       liminf h^−2 log B_h
          ≥ g[(10λ−2)logM+1+2(λ+1)log2−2logπ] > 0。 (O)

   这里为取得较弱但统一的下界，明确舍去的是额外非负的 lcm 及 conductor-stripping 渐近费用；它们仍在精确账目中。

(O) 是对 majorant 自身的严格障碍。因此继续仅把同一个 total-variation determinant 的上界算得更精确，不能使这份已固定证书在上述渐近区间产生负 h² 主率。下一步若沿用本 family，应直接保留 actual signed determinant 的抵消，或实质改善算术证书等其它输入。

## 1 原对象、全部实嵌入及精确尺度

M≥3，K=Q(ζ_M+ζ_M⁻¹)，g=[K:Q]，q 为原非零整数方向，c(k) 为对应的奇周期 O_K 系数。固定

    D_n(t)=∏_(k=1)^n(t+(Mk)²)，J=N+h，
    A_ij=ℳ_0(t^(d+i+j)D_N(t)^6/D_J(t))，Δ=det A，
    Ā_(σ,ij)=(Mh)^−2(d+5N−h+i+j+1)σ(A_ij)。

于是

    |σ(Δ)|=(Mh)^(2h(d+5N)) |det Ā_σ|。              (1.1)

重新定义实级数 Ξ_σ^an=∑σ(c(k))/k²。它不是对未知 period 施行 σ，而是从 transported algebraic coefficients 定义的新绝对收敛实数。只有 Ξ_id^an=0 来自原反设。

取 u=t/(Mh)²，λ_h=N/h，z_k=k/h，u_k=−z_k²，并置

    a_h(u)=∏_(l≤N)(u+(l/h)²)^6 / ∏_(l≤J)(u+(l/h)²)，
    b̃_k=u_k^d ∏_(l≤N)(u_k+(l/h)²)^5
                    /∏_(N<l≤J,l≠k)(u_k−u_l)。

则 Ā_σ 是 signed measure ν_σ,h 的 h 阶 moment matrix：

    dν_σ,h(u)=1_(u≥0) [w_σ(Mh√u)/(2Mh√u)] u^d a_h(u)du
                        −Ξ_σ^an∑_(N<k≤J)b̃_k δ_(u_k)。  (1.2)

这是直接换元后的精确式。特别整个 negative-node residue 的缩放次数为 2(d+5N−h+1)，不能少掉末尾的 +1。源稿的 B 矩阵满秩；本稿未将其降为有限固定秩，也未假设非指定 periods 为零。

定义

    V_σ,h=det(∫u^(i+j)d|ν_σ,h|(u))_(i,j<h)。

连续部分指数衰减，离散部分有限，所需绝对 moments 均有限。Heine identity 给 V_σ,h 为正的 Vandermonde² 积分，从而

    |det Ā_σ|≤V_σ,h≤∏_(i<h)∫|u|^(2i)d|ν_σ,h|(u)。  (1.3)

第二步是正 moment matrix 的 Hadamard 不等式。下文的 (U) 使用右侧易计算上界；(L)–(O) 则作用于更小、更准确的 V_σ,h 自身，不依赖 Hadamard 的粗糙程度。

## 2 Transported Fourier 权的全局上界和尾部下界

每个实 embedding 可由 ζ↦ζ^a 的延拓表示。将原 primitive 上半圆指标在乘 a 后归约回上半圆，得到带符号的非零整数向量 q_σ，且

    σ(c(k))=γ_σ ∑_b q_(σ,b)sin(2πbk/M)/sin(2π/M)，
    γ_σ=sin(2π/M)/sin(2πa/M)≠0。

其 active primitive 指标的最小值记为 a_σ；1≤a_σ<M/2。相应实权为 γ_σ 乘 q_σ 的权。置 κ_σ=2πa_σ。

对单一 0<θ<π，写

    H_θ(y)=sinh((π−θ)y)/sinh(πy)
           =e^−θy r_θ(y)，
    r_θ(y)=(1−e^−2(π−θ)y)/(1−e^−2πy)。

有 0<r_θ≤1、r_θ′≥0。后者由 x/(e^(xy)−1) 关于 x 递减推出。另一方面 H_θ′<0，可由 x coth x 严格递增证明。因此

    0≤−H_θ′(y)=e^−θy(θr_θ−r_θ′)≤θe^−θy。

故存在只依赖固定 M,q,σ 的显式 C_σ>0，使全部 y>0 满足

    |w_σ(y)|≤C_σ y exp(−κ_σ y/M)，
    C_σ=|γ_σ|∑_b |q_(σ,b)|(2πb/M)/sin(2π/M)。       (2.1)

原 finite Fourier 指标不互相重合，最低 active 项不能消失。由同一个指数表达，存在非零 L_σ，使

    w_σ(y)=L_σ y exp(−κ_σ y/M)(1+o(1))，y→∞。       (2.2)

于是对充分大 y，还存在固定 c_σ>0 使

    |w_σ(y)|≥c_σ y exp(−κ_σ y/M)。                  (2.3)

这些结论允许 w_σ 在有限区间变号。没有将整个实权改称正权；下界只用于它最终符号固定的尾部。

Ξ_σ^an 的绝对值有固定有限上界，例如 (π²/6)max_k|σ(c(k))|。它乘以 h 个原子后的固定常数贡献为 O(h)，但原子位置、权重和 Vandermonde 的 h² 贡献不能因此丢掉。

## 3 对数势及 uniform Riemann 误差

对 L>0、x≥0，定义

    I_L(x)=∫_0^L log(x²+y²)dy
           =Llog(x²+L²)−2L+2x arctan(L/x)，
    C_λ(x)=6I_λ(x)−I_(λ+1)(x)。                    (3.1)

x=0 时取连续极限。对 n≥1，定义 ε_n=log(n!)−nlogn+n，ε_0=0。积分比较给 0≤ε_n≤1+logn。

令

    R_(n,h)(x)=h^−1∑_(k=1)^nlog(x²+(k/h)²)−I_(n/h)(x)。

右端 Riemann sum 给 R≥0。对 x>0，∂_x log(x²+y²) 在 y≥0 上递减，所以 R′≤0。因而

    0≤R_(n,h)(x)≤R_(n,h)(0)=2ε_n/h，全部 x≥0。     (3.2)

这避开了 x=0 的 log singularity，也给无穷远 uniform 控制。特别

    −2ε_J≤log a_h(x²)−hC_(λ_h)(x)≤12ε_N。         (3.3)

所以误差统一为 O(log h)，而不是仅在远离0的紧集成立。

对离散节点，定义

    J_L(z)=∫_0^L log|z²−y²|dy
          =(L−z)log|L−z|+(L+z)log(L+z)−2L，
    D_λ(z)=6J_λ(z)−J_(λ+1)(z)， λ≤z≤λ+1。          (3.4)

这里 0log0=0，端点取连续值。精确 factorial 式为

    |b̃_k|=2k^(2d−4)(k+N)!^6
             /[(k−N−1)!^6(J−k)!(J+k)!]
             ·h^−2(d+5N−h+1)。                     (3.5)

等价地，v=k/h，λ_h=N/h 时，

    |b̃_k|=2v^(2d−4)(v−λ_h)^6 exp(hD_(λ_h)(v))
          ·exp(6ε_(k+N)−6ε_(k−N)−ε_(J−k)−ε_(J+k))。 (3.6)

因此全部离散节点的误差也能统一控制至端点，没有遗漏 adjacent-node 距离 1/h 或 factorial 的费用。

## 4 一维严格凹优化给实际 h² 上率

对 s≥0，定义

    F_(c,σ,λ)(s)=sup_(x≥0){C_λ(x)+4slogx−κ_σx}，
    F_(d,λ)(s)=sup_(λ≤z≤λ+1){D_λ(z)+4slogz}。       (4.1)

约定 s=0 时 4slog0=0；s>0 时 x=0 的值为−∞。这些 supremum 都有限且达到。连续部分指数尾支付了全部无穷远成本。

只在指定 embedding 使用原实零关系，定义

    F_(id,λ)(s)=F_(c,id,λ)(s)，
    F_(σ,λ)(s)=max{F_(c,σ,λ)(s),F_(d,λ)(s)}，σ≠id，
    U_σ(λ)=∫_0^1 F_(σ,λ)(s)ds。                   (4.2)

即使某个非指定 Ξ_σ^an 恰好为0，保留离散上界仍然安全；没有把这个未知事实当成前提。若以后独立知道某个 period 为0，可以删除对应离散项。

### 4.1 这是可直接计算的优化问题

对 λ>1/2，连续目标关于 x>0 的二阶导数为

    −4s/x²−12λ/(x²+λ²)+2(λ+1)/(x²+(λ+1)²)<0。

最后两项的严格负性等价于

    (5λ−1)x²+λ(λ+1)(5λ+6)>0。

s>0 时唯一最大点是

    4s/x+12 arctan(λ/x)−2 arctan((λ+1)/x)=κ_σ。     (4.3)

s=0 时若 κ_σ≥5π，最大点为0；否则仍有唯一正根。

离散目标关于 z∈(λ,λ+1) 的二阶导数为

    −4s/z²−12λ/(z²−λ²)−2(λ+1)/((λ+1)²−z²)<0。

其导数在左端趋于+∞，在右端趋于−∞，所以唯一根由

    4s/z+6log((z+λ)/(z−λ))
                    −log((λ+1+z)/(λ+1−z))=0         (4.4)

确定。因此只需一维单调根定位和 s 积分；未把一个尚未分析的多粒子容量问题命名为“答案”。

### 4.2 有限 h 上界和全部尾部费用

取固定 1/2<ℓ≤λ_h≤Λ，最终令 δ_h=d/(2h)≤1。由 (2.1)、(3.3)，第 i 个连续 diagonal moment 不超过

    C_σ exp(12ε_N)∫_0^∞x exp{h[C_(λ_h)(x)
                           +4(s_i+δ_h)logx−κ_σx]}dx，s_i=i/h。 (4.5)

这个 Laplace 积分的 prefactor 可统一取固定常数。具体地，令 t∈[0,2]，则 x≥Λ+1 时

    C_(λ_h)(x)+4tlogx−κ_σx
       ≤(12Λ+8)logx+12Λlog2−κ_σx。

在 x=1 的目标值有一个固定共同下界 m。可通过 doubling 明确选择 R≥max(Λ+1,2(12Λ+8)/κ_σ)，使对全部 x≥R 上式≤m−κ_σx/2。紧集积分≤(R²/2)e^(hF_c)，尾积分≤e^(hF_c)∫_R^∞x e^−κ_σx/2 dx。没有未支付的 tail 或依赖 h 的隐含指数常数。

故 (4.5)≤K_(c,σ)h^12 exp(hF_(c,σ,λ_h)(s_i+δ_h))。由 (3.6)，离散部分≤

    K_(d,σ)h^7(Λ+1)^(2d) exp(hF_(d,λ_h)(s_i))。      (4.6)

这里 |Ξ_σ^an| 被其固定上界吸收进 K_(d,σ)；id 时该项为0。因此存在固定 K_σ，使

    h^−2log|det Ā_σ|
       ≤h^−1∑_(i<h)max{F_(c,σ,λ_h)(s_i+δ_h),
                         F_(d,λ_h)(s_i)}
          +[12logh+2dlog(Λ+1)+logK_σ]/h，            (4.7)

id 分支删去 max 中的离散项。若 actual determinant 为0，左侧按−∞理解。

各 F 是关于 s 的有限 convex functions，并在固定 λ 紧集和 s∈[0,2] 上连续；连续最大点的 tails 已统一约束。在 s=0 可能以 x=0 为最大点的分支，可先以固定 x=ε>0 给下界，并用 x≤1 时 4slogx≤0 及最大点的统一上界 R 给上界，最后 ε↓0，证明同样的连续性。故 δ_h→0、λ_h→λ 和 Riemann sums 可合法取极限。(4.7) 的额外费用为 o(1)，得到 (U)。这也证明 d=O(√h) 的已付正定化没有在此步骤增加隐藏的 h² 成本。

## 5 与精确全局预算的直接比较

沿用已审输入的

    S=(N!)^(12h)∏_(i<h)(i!)^4 /[((2J+1)!)^h L_T^(2h)]，
    S_good=S/∏_(p|M)p^(v_p(S))， C_cond=∏_(p|M)p^(b_p)，
    T=max{MJ,2d+4h+12N−3,1}，ψ(T)=logL_T。

令

    A_0(λ,M)=10λlogM−12λlogλ+10λ+1
             +2(λ+1)log(2λ+2)
             +10λ∑_(p|M)logp/(p−1)。                 (5.1)

完整规范化后，已审精确账目及 (U) 给

    h^−2log|Norm Z|
       ≤∑_σU_σ(λ)+g[A_0(λ,M)+2ψ(T)/h]+o(1)，        (5.2)

其中 Z=C_cond Δ/S_good，d 选已审充分值后，原反设在指定 embedding 保证 Z≠0。源稿的有限 h 精确公式 (7.5) 仍是优先账目；(5.2) 只是其已支付费用后的渐近上界。

这里没有免费使用新的 normalization，没有省略其它 embeddings，没有将 ψ(T)/h 换成未经声明的极限，也没有漏掉 conductor stripping。λ 的选择同时改变 U_σ 与 (5.1)。然而更强的下一节表明：对当前 total-variation 方法，单纯优化这些正 majorants 仍不能闭合负预算。

## 6 完整 total-variation determinant 的连续区间下界

这是 majorant 的下界，而不是实际 signed determinant 的下界。

先注意 C_λ(x) 严格递增。其二阶导数在 λ>1/5 时严格负，而 C_λ′(x)→0 当 x→∞；所以 C_λ′(x)>0。特别

    C_λ(x)≥C_λ(0)
      =12λlogλ−10λ+2−2(λ+1)log(λ+1)。              (6.1)

固定 0<α<β。只取归一化连续区间

    I=[α/M²,β/M²]⊂(0,∞)。

在这个区间，Mh√u≥h√α→∞，所以 (2.3) 对全部 u∈I 一致适用。再用 (3.3)、(6.1)、λ_h→λ，以及 d/h→0，得到连续 total-variation density 的统一下界

    d|ν_(σ,h),cont|/du
       ≥exp{h[C_λ(0)−κ_σ√β/M−o(1)]}，u∈I。        (6.2)

固定的 c_σ、M、u 的有界幂和 O(log h) 的 Riemann 误差全部进入 o(1)。这里不要求连续权在0附近正，也不需要非指定 Ξ_σ^an 非零。其它正质量，包括全部负节点原子，只会增加 positive moment matrix。

设 H_h(I) 是 Lebesgue measure 在 I 上的 moment matrix。由 positive-semidefinite order，

    V_σ,h≥exp{h²[C_λ(0)−κ_σ√β/M−o(1)]}det H_h(I)。 (6.3)

也可直接在 Heine 积分中只保留 I^h，得到相同不等式。

### 6.1 Interval determinant 的精确尺度

对区间 [A,B]，monic affine basis change 给

    det H_h([A,B])=(B−A)^(h²)det H_h([0,1])，
    det H_h([0,1])=∏_(j=0)^(h−1)1/[(2j+1)binom(2j,j)²]。 (6.4)

后一式来自 Cauchy determinant det(1/(i+j+1))，也等价于 monic shifted Legendre 的 norm 乘积。Stirling 直接给

    lim h^−2logdet H_h([A,B])=log(B−A)−log4。         (6.5)

不含任何数值 capacity 猜测。

由 a_σ<M/2，κ_σ/M<π，(6.3)–(6.5) 得

    liminf h^−2logV_σ,h
       ≥C_λ(0)−π√β+log(β−α)−2logM−log4。

此式对每个固定 0<α<β 成立。先让 α↓0，再取 β=4/π²，便得到

    liminf h^−2logV_σ,h≥C_λ(0)−2−2logπ−2logM，

即 (L)。这是只使用连续尾部的下界，full-rank 离散 correction 不可能使 total-variation majorant 变小。它们仍可能与连续部分在实际 signed determinant 中相消；本证明对此不作下界主张。

## 7 当前 TV-plus-arithmetic 组合的严格渐近障碍

定义 source (9.3) 真正产生的完整 norm majorant

    B_h=C_cond^g (Mh)^(2gh(d+5N)) ∏_σV_σ,h / S_good^g。 (7.1)

这是一个正数，原反设与已审非零性只给

    1≤|Norm Z|≤B_h。

把已审精确账目及 (L) 代入，得到

    liminf h^−2logB_h
      ≥g[(10λ−2)logM+1+2(λ+1)log2−2logπ
              +10λ∑_(p|M)logp/(p−1)]，              (7.2)

并且保留 2ψ(T)/h 的 liminf 只会再增加右边。pure/mixed conductor clearing 的 O(h) 费用在这一尺度趋于0，但 stripping 的 h² 费用已保留。

舍去 (7.2) 中额外非负的 conductor 项，M≥3、λ>1/2 给

    (10λ−2)logM+1+2(λ+1)log2−2logπ
       > 1+3log3+3log2−2logπ
        =1+log(216/π²)>0。                          (7.3)

最后的正性只需 π<4。数值约为4.086，但该小数不参与证明。

所以 B_h 随 h 至少以正 h² 指数增长，无法在该参数渐近中趋于小于1。任何先用 |det Ā_σ|≤V_σ,h、然后只对同一个 V_σ,h 作更精细上估的路线，都不能让当前完整算术证书产生严格负 h² 预算。这里甚至没有利用所有原子的额外正贡献。

限定必须完整保留：

- 结论关于给定 TV majorant 加给定 arithmetic certificate，不是关于实际 |σ(Δ)| 的下界
- 不排除符号抵消、更强 actual-constant 内容、其它规范化或其它 family
- 只处理 N/h→λ>1/2、d=O(√h) 的已明示渐近区间，不排除其它参数区间或单独的有限 h 论证
- 不传播原指定实零关系，不证明或否定原猜想

## 8 原创 QA 和下一条数学接口

同目录 `check_mixed_node_rate_bound.py` 只使用 Python 标准库。其精确 Fraction 部分独立检查：

- 每个 actual normalized residue 的直接 product、factorial expression 与 (Mh) 尺度
- interval Lebesgue moment determinant 的直接消元、Hilbert product 及 affine h² 尺度
- (7.2) 的符号及 logλ、log(λ+1) 主项消去

另有少量明确标为浮点示例的一维根定位和 midpoint 积分；它们不作为任何 theorem、符号判断、全参数结论或极限交换的依据。没有计算或近似任何真实 period。

结果见 `exact-checks.json`，完整来源和 hash 见 `PROVENANCE.json`。本稿的一般定理由正文证明承担，有限 QA 只检查实现。

下一步不应重复更漂亮的正 TV bound。一个真正不同的接口是实际 signed moment determinant 的 mixed-node expansion：按选入多少负节点，将 Heine 展开为连续积分与离散 minors 的带符号有限和，并保留它们与 Ξ_σ^an 的完整幂次关系。这样才可能研究连续／离散之间及多种节点选择之间的相消，而不再被 (7.3) 的 majorant 障碍自动挡住。此接口在本稿仅作为方向提出，未声称已经完成。
