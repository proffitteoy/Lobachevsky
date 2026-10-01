# 全嵌入实际上率与总变差证书障碍的独立审读

2026-10-01。审定结论：**绑定源稿在其明示范围内通过，无须修改。** 它给出的全部实嵌入实际归一化行列式的 h² 上率成立；完整 total-variation moment determinant 加当前算术证书的正 h² 预算障碍也成立。审读未发现漏算归一化、尾部、满秩原子、端点或 conductor stripping 的费用。

**这不是实际 signed determinant 的下界，也不是原零关系、整个 family 或全部证明路线的不可能性结论。** 下面独立重建关键等式与极限步骤，并给出精确有理反例说明为什么这一边界不可删除。有限 QA 只检查有限实例与代数恒等式；全参数分析由正文证明承担。

## 1 绑定版本与审读方式

被审正文为 `../lobachevsky-all-embedding-rate-bound/ALL_EMBEDDING_UPPER_RATE_AND_TV_CERTIFICATE_OBSTRUCTION_ZH.md`，16864 bytes，SHA256：

`f02fd55a0f4120c1cbf48d95b03930b23b647a630df602fc8b8174ab3b359701`

作者脚本 `check_mixed_node_rate_bound.py` 的 SHA256 为：

`140aecb8d9fa6d11324ebedeed00386062a1f85fc74633253021e240a205689a`

作者冻结结果 `exact-checks.json` 的 SHA256 为：

`bff948a76337664823fbd1c064b8af9b5b08af0be5f8049771cc9f82db748bc1`

本次完整阅读源稿、作者脚本、实际常数 good-prime 账目及其独立审稿，并复核 Hermite 权与 pure/mixed conductor 接口。逐项重算指定来源 manifest 的文件大小与 SHA256；作者脚本输出逐字节复现。另写标准库 Fraction 与 cyclotomic quotient-ring 算术，不导入作者实现，不计算任何真实或 p-adic period。输入绑定、精确计数及输出 hash 见同目录 JSON 回执。

任务给定的主线参考为 `e8b55fceefe99048df25f5205fcb5c6c8bef873f`。这是上游提供的版本背景，不冒充本次独立获取的远端状态；本次可直接认证的是列明 hash 的本地冻结输入。没有远端写入，没有修改冻结输入。

## 2 同一个实际矩阵及尺度

固定 M≥3、K=Q(ζ_M+ζ_M⁻¹)、g=[K:Q]、原非零整数方向 q，以及原 O_K 值奇周期 c(k)。h≥1，N,d 是非负整数，J=N+h。沿用

    D_n(t)=∏_(k=1)^n(t+(Mk)²)，
    A_ij=ℳ_0(t^(d+i+j)D_N(t)^6/D_J(t))，0≤i,j<h。

分析区间是 N/h→λ>1/2、d=O(√h)。涉及非零性时，d 还须按已审 paid positivity 取足够值；上界本身无需先假设实际行列式非零。

令 r=d+5N−h。源稿归一化为

    Ā_(σ,ij)=(Mh)^−2(r+i+j+1)σ(A_ij)。

对任意 permutation π，缩放指数之和是

    ∑_(i<h)2(r+i+π(i)+1)
       =2h(r+1)+2h(h−1)=2h(d+5N)。

所以 det 的精确尺度为

    σ(det A)=(Mh)^(2h(d+5N))det Ā_σ。                (R1)

指数中的 +1 不可删。它来自 moment measure 的整体缩放，与行列单项次数一起影响 h² 账目。

### 2.1 连续密度的换元

上游已认证

    σ(A_ij)=∫_0^∞t^(d+i+j)D_N(t)^6/D_J(t)
                         ·w_σ(√t)/(2√t)dt−Ξ_σ^an B_ij。

取 t=(Mh)²u。rational function 提出 (Mh)^(2r+2i+2j)，而 dt/(2√t) 提出 Mh。再除以 (R1) 对应的 entry 尺度，连续密度恰为

    [w_σ(Mh√u)/(2Mh√u)]u^d a_h(u)du，
    a_h(u)=∏_(l≤N)(u+(l/h)²)^6/∏_(l≤J)(u+(l/h)²)。

这里不是 w/(2√u)，也不是 w/(2M²h²√u)。源稿 (1.2) 正确。

### 2.2 全部负节点与精确 residue

设 u_k=−(k/h)²，N<k≤J。未消去 denominator 有 h 个简单零，故其 normalized residue 为

    b̃_k=u_k^d∏_(l≤N)(u_k+(l/h)²)^5
                        /∏_(N<l≤J,l≠k)(u_k−u_l)。

原 residue β_k 与它满足 β_k=(Mh)^(2(r+1))b̃_k。连续部分与离散部分因此属于同一个 signed measure

    ν_σ,h=ν_(σ,h),cont−Ξ_σ^an∑_(N<k≤J)b̃_kδ_(u_k)。 (R2)

每个 b̃_k 非零。Vandermonde 分解证明这块 correction 满秩 h，不能用固定秩端点扰动替代。原关系只在指定 embedding 给 Ξ_id^an=0；源稿从未把它传播给其它 embeddings。

## 3 Transported coefficients 与非零尾部

ζ↦ζ^a 是实 embedding 的一个 cyclotomic 延拓。对任意 k，直接作用于代数正弦比得到

    σ(c(k))=∑_b q_b sin(2πabk/M)/sin(2πa/M)。

把 ab mod M 折回 0<b<M/2，得到原 primitive 指标的带符号 permutation q_σ。因此 q_σ 仍是非零整数向量，指标不合并、不丢失。写

    γ_σ=sin(2π/M)/sin(2πa/M)，
    σ(c(k))=γ_σ∑_bq_(σ,b)sin(2πbk/M)/sin(2π/M)。

分母非零。换另一个延拓 a↦−a 时，γ_σ 与 q_σ 同时变号，实际权不变。这里定义的是从 transported algebraic coefficients 新构造的实级数 Ξ_σ^an；没有对未知 period 当作数域元素使用 σ。

对 0<θ<π，设 H_θ=e^−θy r_θ，其中

    r_θ=(1−e^−2(π−θ)y)/(1−e^−2πy)。

0<r_θ≤1。又

    (log r_θ)′=2(π−θ)/(e^(2(π−θ)y)−1)
                        −2π/(e^(2πy)−1)>0，

因为 x/(e^(xy)−1) 严格递减。另一方面 x coth x 严格递增，给 H_θ′<0。因此

    0<−H_θ′=e^−θy(θr_θ−r_θ′)≤θe^−θy。

乘以原 −y/sin(2π/M) 的权定义及 γ_σ，恰给源稿 (2.1) 的 C_σ，没有缺失 π、M 或2。

令 a_σ 为最小 active primitive 指标，κ_σ=2πa_σ。有限指数展开给更明确的首项

    w_σ(y)=L_σ y e^−κ_σy/M(1+o(1))，
    L_σ=γ_σ q_(σ,a_σ)(2πa_σ/M)/sin(2π/M)≠0。        (R3)

理由是每个 H_θ 的首项指数为 θ，反向项指数 2π−θ>π，而所有 active θ<π；其余同向项也严格大于最小 active θ。故首项不可能被抵消。源稿允许紧集内变号，而 |w_σ| 在尾部有固定正下界常数。这正是后面 TV 下界需要的事实；无需宣称 w_σ 在整个半轴为正。

此外 |Ξ_σ^an|≤(π²/6)max_k|σ(c(k))|。这是固定 M,q,σ 的有限常数；它只在每个离散 moment 的 prefactor 中出现。原子位置、权重和 Vandermonde 的 h² 贡献仍完整保留。

## 4 连续与离散势的 uniform 误差

### 4.1 连续 Riemann 误差

I_L(x)=∫_0^Llog(x²+y²)dy 的给定原函数正确，包括 x=0 的连续极限。对 n≥1，ε_n=log(n!)−nlog n+n，积分比较给 0≤ε_n≤1+log n。

令 R_(n,h) 为源稿 (3.2) 的右端 Riemann 误差。y↦log(x²+y²) 递增，故 R≥0。x>0 时，其 x 导数的被积函数 2x/(x²+y²) 对 y 递减，所以 R′≤0。于是

    0≤R_(n,h)(x)≤R_(n,h)(0)=2ε_n/h。

这是真正覆盖全部 x≥0 的界，并非紧集界。特别

    −2ε_J≤log a_h(x²)−hC_(λ_h)(x)≤12ε_N，
    C_λ=6I_λ−I_(λ+1)，λ_h=N/h。                    (R4)

当 n=0 时相应和与积分均为0，另定 ε_0=0 即可。所有 asymptotic 参数最终 N≥1。

### 4.2 离散 factorial 与端点

独立计算两组乘积：

    ∏_(l=1)^N(k²−l²)=(k+N)!/[k(k−N−1)!]，
    ∏_(l=1,l≠k)^J|k²−l²|=(J−k)!(J+k)!/(2k²)。

从全 denominator 中消去 l≤N 的因子后，便得到

    |b̃_k|=2k^(2d−4)(k+N)!^6
           /[(k−N−1)!^6(J−k)!(J+k)!]
           ·h^−2(d+5N−h+1)。                         (R5)

其符号还可明确写为 (−1)^(d+5N+k−N−1)，与直接 product 一致。

将 (k−N−1)! 改写为 (k−N)!/(k−N)，再用 n!=n^n e^−n e^ε_n，正好得到源稿 (3.6) 的

    2v^(2d−4)(v−λ_h)^6 e^(hD_(λ_h)(v))
       ·e^[6ε_(k+N)−6ε_(k−N)−ε_(J−k)−ε_(J+k)]。

所有 h 的剩余幂精确抵消。k=N+1 时 v−λ_h=1/h 已显式出现；k=J 时 ε_(J−k)=ε_0=0。故没有遗漏 adjacent-node 或终端 factorial 的费用。离散势 J_L 的原函数与端点 0log0 约定正确。

## 5 严格凹性与单变量求极值

连续目标为 f_c=C_λ(x)+4slog x−κ_σx。对 x>0，

    f_c″=−4s/x²−12λ/(x²+λ²)+2(λ+1)/(x²+(λ+1)²)。

后两项的负值等于

    −2[(5λ−1)x²+λ(λ+1)(5λ+6)]
           /[(x²+λ²)(x²+(λ+1)²)]。

λ>1/2 足以使它严格负，事实上 λ>1/5 已足够。f_c 在无穷远趋于 −∞；s>0 时在0也趋于 −∞，所以有唯一 interior maximum，由源稿 (4.3) 的单调根确定。s=0 时 f_c′(0+)=5π−κ_σ，故 κ_σ≥5π 时最大点为0，含等号；其余情形仍有唯一正根。

对 λ<z<λ+1，离散目标 f_d=D_λ(z)+4slog z 满足

    f_d″=−4s/z²−12λ/(z²−λ²)
                          −2(λ+1)/((λ+1)²−z²)<0。

f_d′ 在左端趋于 +∞、右端趋于 −∞，所以源稿 (4.4) 给唯一 maximum。端点势有限；对数导数的发散无损最大值存在性。两个势的 supremum 都是已经解析控制的一维问题，不依赖未知多粒子容量极限。

## 6 有限 h Hadamard 上界及全部费用

以 |ν_σ,h| 定义的 h 阶 moment matrix 为正定矩阵：其连续尾部在一个非退化区间具有正密度。signed Heine identity 与三角不等式给

    |det Ā_σ|≤V_σ,h，
    V_σ,h≤∏_(i<h)∫|u|^(2i)d|ν_σ,h|。                (R6)

Heine 的1/h!包含在 determinant identity 中，没有额外遗失。所有绝对 moments 有限：连续尾部指数衰减，0附近的原 Fourier 权为 O(y²)，而离散部分有限。

### 6.1 连续 moment

令 u=x²。由第2节密度、(R3) 的全局上界和 (R4)，第 i 个连续 diagonal moment 不超过

    C_σe^(12ε_N)∫_0^∞x e^[h(C_(λ_h)(x)
                      +4(s_i+δ_h)logx−κ_σx)]dx，
    s_i=i/h，δ_h=d/(2h)。                            (R7)

这里 4δ_hh=2d，准确支付 u^d=x^(2d)。x 的 prefactor 来自 w≤C(Mh)x e^−κhx，不能错写成无 prefactor 的积分。

固定 1/2<ℓ≤λ_h≤Λ。最终 0≤s_i+δ_h≤2。x≥Λ+1 时有统一上界

    (12Λ+8)logx+12Λlog2−κ_σx。

所有目标在 x=1 处有共同有限下界 m。选择 R 足够大，使该上界在 x≥R 小于 m−κ_σx/2；一旦 R≥2(12Λ+8)/κ_σ，余下比较函数单调递减，故 doubling 搜索确实可终止并覆盖整个尾部。由于 F_c≥m，紧集积分与尾积分分别受

    (R²/2)e^(hF_c)，
    e^(hF_c)∫_R^∞x e^−κ_σx/2 dx

控制，prefactor 与 h、i、λ_h 无关。e^(12ε_N)≤常数·h^12，得到源稿 K_c h^12 e^(hF_c)。这里没有未支付的 Laplace tail，也没有假定最大点始终远离0。

### 6.2 离散 moment

在 (R5) 的 ε 形式中，只保留可能为正的6ε_(k+N)，它贡献至多常数·h^6。又 v≥ℓ、v≤Λ+1、0<v−λ_h≤1，故

    v^(2d−4)(v−λ_h)^6≤ℓ^−4(Λ+1)^(2d)。

h 个节点求和再增加 h，得到源稿 K_d h^7(Λ+1)^(2d)e^(hF_d)。|Ξ_σ^an| 只进入固定 K_d。指定 embedding 原假设下该项确为0；非指定 embedding 即使偶然 period 为0，保留这项仍是安全上界。

合并两部分、乘 h 个 diagonal moments 并除以 h²，便得到源稿 (4.7)，包括

    [12logh+2dlog(Λ+1)+logK_σ]/h。

d=O(√h) 使这些费用趋于0。

### 6.3 取极限是否合法

F_c、F_d 对 s 是 affine functions 的 supremum，因而 convex。F_d 的 compact domain 与连续势直接给联合连续性。F_c 的最大点由上述统一尾部限制在固定 compact 区间；唯一需要单独处理的是 s=0、最大点为 x=0 的情形。

对该情形，固定 ε>0 的测试点给 liminf；当 x≤1 时 4slogx≤0，当1≤x≤R 时增加量≤4slogR，因此得到匹配的 limsup。最后 ε↓0。这同时适用于 λ 在固定 compact 区间内变化。故 λ_h→λ、δ_h→0 的误差可统一趋于0，最后的 s Riemann sums 合法。

因此全部实嵌入均有

    limsup h^−2log|det Ā_σ|≤U_σ(λ)。                 (R8)

零 determinant 按 −∞ 理解即可。本式是实际 determinant 的上界；它不是精确主率，也没有声称 Hadamard 必然 sharp。

## 7 完整 TV determinant 的下界

连续势有 C_λ″<0 且 C_λ′(∞)=0，因此 C_λ′>0。其最小值为

    C_λ(0)=12λlogλ−10λ+2−2(λ+1)log(λ+1)。            (R9)

固定 0<α<β，只取 I=[α/M²,β/M²]。在此区间，Mh√u≥h√α→∞，所以尾部下界对所有 u∈I 一致成立。第2节精确密度进一步给

    d|ν_(σ,h),cont|/du
      ≥(c_σ/2)e^−κ_σh√u · u^d
                         ·e^[hC_(λ_h)(√u)−2ε_J]
      ≥e^[h(C_λ(0)−κ_σ√β/M−o(1))]。                 (R10)

固定区间上的 dlogu/h 趋于0，ε_J/h 趋于0，C_(λ_h)(0)→C_λ(0)；所有误差确实 uniform。这里必须先固定 α>0 取 h 极限，不能把 α 暗中改成随 h 快速趋于0的量。源稿遵守了这个顺序。

正 moment matrix 的 Loewner order 因而给

    V_σ,h≥e^[h²(C_λ(0)−κ_σ√β/M−o(1))]det H_h(I)。  (R11)

证明可写成 H_h(I)^−1/2 的 congruence，所得矩阵全部 eigenvalues 至少为同一正数；也可在正 Heine 积分中只取 I^h。所有其它正质量，包括负节点原子，都只能增大这一个 TV determinant。

## 8 Hilbert 与 Legendre 的尺度和常数

对任何非退化实区间 [A,B]，t=A+(B−A)v 的 monic basis change 给

    det H_h([A,B])=(B−A)^(h²)det H_h([0,1])。        (R12)

其中 h 次来自 measure 缩放，两侧 basis 的 degree 总额为2∑_(j<h)j=h(h−1)，合计 h²。区间位置 A 不影响 determinant。

shifted Legendre L_j(v) 的 leading coefficient 为 binom(2j,j)，平方范数为1/(2j+1)。换成 monic polynomial 后，正交 Gram determinant 即

    det H_h([0,1])=∏_(j=0)^(h−1)
                              1/[(2j+1)binom(2j,j)²]。

独立 QA 从 Rodrigues 展开 coefficients 验证 orthogonality 与 norm，再同有理 Gaussian elimination 对照，并非只把作者公式再代入一次。

Stirling 给 log binom(2j,j)=jlog4+O(log(j+1))，所以

    logdet H_h([0,1])=−h²log4+O(hlogh)，
    lim h^−2logdet H_h([A,B])=log(B−A)−log4。         (R13)

因此没有漏掉4或区间长度的平方。用 κ_σ/M<π，(R11)–(R13) 得

    liminf h^−2logV_σ,h
      ≥C_λ(0)−π√β+log(β−α)−2logM−log4。

这对每个固定 α,β 都成立；先 α↓0，再选 β=4/π²，精确得到

    liminf h^−2logV_σ,h
      ≥C_λ(0)−2−2logπ−2logM。                       (R14)

源稿的 uniform 下界正确。它只用了连续尾部；无需任何非指定 Ξ_σ^an 非零。保留真实 κ_σ 可给更强 embedding-dependent 常数，但不是源结论所需的修复。

## 9 算术接口与正预算的完整消去

源稿使用已经审定的

    S=(N!)^(12h)∏_(i<h)(i!)^4
                       /[((2J+1)!)^h L_T^(2h)]，
    S_good=S/∏_(p|M)p^(v_p(S))，
    C_cond=∏_(p|M)p^(b_p)。

good-prime 内容、pure/mixed conductor 界及指定 embedding 下的已付非零性给 Z=C_cond det A/S_good∈O_K∖{0}。S 与 S_good 是正有理数，不能擅自称为整数。

再次独立展开 factorial 项，得到

    logS=10Nhlogh
       +h²[12λlogλ−10λ−1−2(λ+1)log(2λ+2)]
       −2hψ(T)+o(h²)。

首项保留实际 N，而非直接写成10λh²logh，避免要求 λ_h 的额外收敛速度。固定 p|M 时，Legendre formula 给

    v_p(S)=10Nh/(p−1)+O_p(hlogh)。

在本区间，mixed conductor 的充分阈值至多1/2，所以最终 b_p=0；pure conductor 只需 b_p=O(h)。这与两个冻结 bridges 一致。因此 logC_cond=o(h²)，而 conductor stripping 的 h² 主项不能删除。

完整正数 majorant 为

    B_h=C_cond^g(Mh)^(2gh(d+5N))∏_σV_σ,h/S_good^g。

它严格满足 1≤|Norm Z|≤B_h。其确定账目除以 h² 后为

    g[A_0(λ,M)+2ψ(T)/h]+o(1)，
    A_0=10λlogM−12λlogλ+10λ+1
         +2(λ+1)log(2λ+2)+10λ∑_(p|M)logp/(p−1)。

d=O(√h) 所增的 2hdlog(Mh)=o(h²) 已付。没有采用 prime number theorem 或 ψ(T)∼T；ψ(T)≥0 足以用于此处下界。

将 (R14) 与 A_0 相加，各 logλ、log(λ+1) 及 ±10λ 主项精确消去，得

    liminf h^−2logB_h
      ≥g[(10λ−2)logM+1+2(λ+1)log2−2logπ
                         +10λ∑_(p|M)logp/(p−1)]。   (R15)

conductor stripping 在 finite h 未必每项正，但这里舍去的是它已经计算出的非负渐近主项，源稿没有在精确账目中错删它。lcm 项2ψ(T)/h逐项非负，也可安全舍去。

M≥3、λ>1/2 进一步给严格界

    (10λ−2)logM+1+2(λ+1)log2−2logπ
       >1+3log3+3log2−2logπ
        =1+log(216/π²)>0。                          (R16)

最后 π<4 已足以证明正性，约4.085818636只是说明用小数，不参与证明。这说明 B_h 最终以正 h² 指数增长。任何仍以同一 V_σ,h 为上界对象、仍使用同一固定算术证书的合法上估，也不能得到负 h² 预算。

## 10 不得转移给实际 signed determinant

(R11)、(R14)、(R15) 的下界全部针对正 TV 对象。它们没有逆转 (R6) 的方向。signed measure 的正负贡献可以在 determinant 中抵消；full-rank correction 也不例外。

为把这个逻辑边界落实到一个精确例子，取

    ν=Lebesgue_[0,1]−δ_(−1)/28，h=2。

其连续 Gram 为 [[1,1/2],[1/2,1/3]]，负原子 Gram 为 (1/28)[[1,−1],[−1,1]]。直接计算给

    det moment(ν)=0，
    det moment(|ν|)=1/6>0。

所以即使具有连续正区间和负节点、所有 moments 都有限，TV 的严格正下界也不蕴含 signed determinant 非零。这只是清楚展示逻辑不转移的辅助例子，不声称它是原 actual family 的一个实例。

源稿的限定正确且必须保留：

- 障碍只针对完整 TV majorant 与当前算术证书的组合
- 不排除 actual signed cancellation、更强实际内容证书、其它 normalization 或其它 family
- 只处理 λ>1/2、d=O(√h) 的指定 asymptotic 区间
- 不排除其它参数区间或个别 finite-h 论证
- 不把 Ξ_id^an=0 推给其它 embeddings，也不把实 period 与 p-adic 常数混同
- 不证明或否定原猜想

## 11 独立 QA 与可复现回执

`check_all_embedding_independent.py` 仅使用 Python 标准库。它独立检查：

1. signed normalized residues、factorial 表达式及其精确符号，包含 N=0、d=0、h=1 与两个离散端点
2. M=3,5,8,12,15,30 的完整 (Mh) residue 缩放、连续密度 Jacobian 的独立精确检查，以及 determinant 各 permutation 的指数
3. 满秩 period matrix、带符号离散 Heine 展开与 Vandermonde 公式
4. shifted Legendre 从 coefficients 出发的 exact orthogonality、norm 和 leading coefficient
5. Hilbert determinant 与正负平移区间的 h² affine scaling
6. 独立 rational signed measures 的 Heine、TV、Hadamard 与正 Gram 增广
7. 上节 continuous-plus-negative-atom 的精确不转移反例
8. 18个 M 的全部 cyclotomic automorphisms 与多种 primitive q，验证 transported coefficients 的精确恒等式、signed permutation 及 tail 首项非零
9. 以 formal polynomial coefficients 而非选几个 λ 的方式检查预算主项消去和连续凹性 numerator

共25260项计数检查通过：其中784项 signed residue、4704项 residue 尺度、540项连续密度尺度、4340项 determinant permutation 尺度、196组满秩矩阵、12940项 transported coefficient 恒等式，以及674组 signed permutation 和674组非零 tail 首项。其余 Hilbert、Legendre、Heine、正增广、反例与 formal polynomial 检查的分项计数均列于回执。没有近似任何真实 period。完整精确计数保存在 `independent-exact-checks.json`。`verify_input_integrity.py` 逐项验证7份来源 manifest 的62条声明，涉及36个唯一绑定文件，并逐字节复现作者输出。其结果保存在 `input-integrity-checks.json` 与 `author-qa-rerun.json`。

复现命令：

    PYTHONDONTWRITEBYTECODE=1 python check_all_embedding_independent.py
    PYTHONDONTWRITEBYTECODE=1 python verify_input_integrity.py

这些 finite checks 不负责证明全参数尾部估计、uniform 极限或 liminf 交换；其证明已在第3–9节明确给出。所有输入与本次输出的 byte/hash receipt 见 `AUDIT_PROVENANCE.json`。

## 12 审定结论与下一步的准确边界

这份新稿完成了先前账目所缺的一项：同一实际 normalized determinant 在全部实 embeddings 的明确、可计算、已付费 h² 上率。与此同时，它对本次选定的正 TV 方法建立了严格障碍；因此不能再把“提高同一个 TV majorant 的上估精度”说成足以闭合当前证书的办法。

源稿没有声称已经完成 signed mixed-node cancellation 分析。真正不同的下一接口应直接保留实际 Heine 展开的符号和 Ξ_σ^an 幂次，或改进算术证书等实质输入。该方向仍是待证任务；本次审读不把它写成既成结果。当前稿在上述精确范围内通过，无须源稿修订。
