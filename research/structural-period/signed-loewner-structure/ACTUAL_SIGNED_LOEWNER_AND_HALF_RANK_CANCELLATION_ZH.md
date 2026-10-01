# 实际 signed determinant 的 Loewner 结构与半秩相消账目

2026-10-01。新的本地原创推导，待独立审读。这里直接保留 continuous／discrete cancellation，不再尝试靠更精细的正 total-variation 上界绕过上一稿已证明的障碍。

## 0 本稿完成的具体结构

对原 Hermite rational family，得到以下全参数恒等式和限定结论：

1. 实际代数常数矩阵 A(0) 经明确的整数 polynomial basis congruence，变为对称 Loewner 型矩阵 H。它的 displacement rank≤2；对角 harmonic correction 和 Vandermonde determinant 费用全部保留
2. signed Heine 逐负节点展开为完整的有限混合节点和。共同付费正定化后，每个 Christoffel-modified continuous minor 的符号明确，不能任意删掉交叉项
3. B 的节点权严格交替，正、负惯性各约 h/2。每个实际 determinant 可精确分解为一个正 determinant 乘至多⌈h/2⌉个相消因子，而不是重新取 TV
4. 该正 envelope 与完整 TV moment determinant 之间有已证明的 3^h 双边比较，因此上一稿的正预算下界可以合法转移，仅损失 O(h)
5. 若还用当前算术证书取得负 h² 预算，必须证明非指定 embeddings 中足够强的相消。精确条件是一个谱隙对数总和，而不只是说“可能有 cancellation”；统一次指数分离不够，至少需出现 exp(−c h) 尺度的相对谱隙

本稿没有证明这种谱共振确实发生，没有得到负净预算，也没有证明或排除原猜想。末项只是给定 envelope／算术框架内的必要输入，不是原目标对所有方法的必要条件。

## 1 绑定对象和来源范围

实际常数定义及全地方证书使用：

`../lobachevsky-good-prime-actual-content/ACTUAL_SQUARE_BASIS_CONTENT_AND_GLOBAL_BUDGET_ZH.md`

SHA256 `e04a398b8d3db314a5d8fd6d8829b25088944c85ab197873feca6bbecb08cbdb`。

上一稿的 TV-plus-arithmetic 障碍使用：

`../lobachevsky-all-embedding-rate-bound/ALL_EMBEDDING_UPPER_RATE_AND_TV_CERTIFICATE_OBSTRUCTION_ZH.md`

SHA256 `f02fd55a0f4120c1cbf48d95b03930b23b647a630df602fc8b8174ab3b359701`。本稿保留其“原始推导待独立审读”的来源状态，不把新的引用写成已经完成另一轮独立审定。

付费正定化使用已冻结 weighted-poles 稿第5节，特别负／正区间二次型比≤1/2 的实际证明。也检查过旧移动单极点的 rank-one endpoint 审稿：其低秩结论属于另一 family，本稿没有搬用它的多项式 Christoffel 增长或无条件指数结论。

固定 M≥3、原非零整数 q、K=Q(ζ_M+ζ_M⁻¹)，h≥1，N,d≥0，J=N+h。置

    s_k=−(Mk)²，N<k≤J，
    E(t)=∏_(k=N+1)^J(t−s_k)=D_J(t)/D_N(t)，
    P(t)=t^dD_N(t)^5， L(t)=P(t)E(t)。

实际矩阵及 period coefficient 为

    A_ij=ℳ_0(t^(i+j)P(t)/E(t))，
    B_ij=∑_(N<k≤J)β_k s_k^(i+j)，
    β_k=P(s_k)/E′(s_k)≠0。

F(X)=det(A+XB)∈K[X] 的次数为 h。对每个 σ，重新定义 Ξ_σ^an，记 G_σ 为真实 continuous Gram，则

    G_σ=σ(A)+Ξ_σ^an B。                             (1.1)

仅在指定 embedding 使用 Ξ_id^an=0。不存在对其它 periods 的零关系或 real／p-adic identification。

## 2 直接作用于 A(0) 的整数 Loewner congruence

### 2.1 未归一化 Lagrange polynomials

令

    p_k(t)=E(t)/(t−s_k)∈Z[t]，N<k≤J。

把这些 degree h−1 polynomials 的 monomial coefficient vectors 作成 h×h 矩阵 C。其 evaluation matrix 满足

    CV=diag(E′(s_k))，V_(i,k)=s_k^i。

因此 C 可逆，但一般不是 unimodular。记

    W=det V=∏_(k<l)(s_l−s_k)。

由 ∏E′(s_k)=(−1)^(h(h−1)/2)W²，精确有

    det C=(−1)^(h(h−1)/2)W。                        (2.1)

这一换基费用不能省略。

### 2.2 完全由代数 moments 构造的 Q

写 L(t)=∑_(n=0)^D l_n t^n，定义 polynomial

    Q(z)=∑_(n=1)^D l_n∑_(e=0)^(n−1)m_e z^(n−1−e)∈K[z]。

等价地，对 polynomial part 的原 moment functional，

    Q(z)=ℳ_0((L(t)−L(z))/(t−z))。                  (2.2)

商是 t,z 的 polynomial，所以这里不引入新 poles，也不涉及 period。

对不同 nodes s_k、s_l，由 L(s_k)=L(s_l)=0，

    [Q(s_k)−Q(s_l)]/(s_k−s_l)
      =ℳ_0(L(t)/[(t−s_k)(t−s_l)])。

右侧是 polynomial functional。对角则由直接对 (2.2) 求导得

    Q′(s_k)=ℳ_0([L(t)−L′(s_k)(t−s_k)]/(t−s_k)²)。

商仍为 polynomial，因为 numerator 在 s_k 有二重零。剩余 principal part 的 residue 为 L′(s_k)，故原 ℳ_0 pole assignment 给出

    H_(k,l)=
       [Q(s_k)−Q(s_l)]/(s_k−s_l)，k≠l；
       Q′(s_k)−L′(s_k)H_(Mk)，k=l。                (2.3)

这里 H_(Mk)=∑_(r≤Mk)c(r)/r² 是原有限 harmonic sum。用 H 表示矩阵时，下标区分该有限和。

由同一个 functional 的线性，完整恒等式为

    H=CAC^T，
    CBC^T=diag(L′(s_k))，
    det A=det H/W²。                               (2.4)

所有元素都是 K 中的明确代数数。continuous／discrete 的 period cancellation 已在 (2.3) 对角项内精确发生，不是用数值减法猜测。

### 2.3 Rank-two displacement 与精确尺度

令 S=diag(s_k)，u_k=Q(s_k)，1 为全1向量，则

    SH−HS=u1^T−1u^T，rank(SH−HS)≤2。               (2.5)

finite harmonic 对角 correction 与 S 对易，所以不破坏这个实际结构。相同恒等式在每个 σ 下成立，σ 仅作用于代数 Q 与 finite sums。

归一化节点为 ŝ_k=s_k/(Mh)²，Ŵ=∏_(k<l)(ŝ_l−ŝ_k)，并定义

    Ĥ_σ=(Mh)^−2(d+5N+h−1)σ(H)。

原已固定 Ā_σ 满足

    det Ā_σ=det Ĥ_σ/Ŵ²。                           (2.6)

这是 (2.4) 与 source normalization 的精确匹配。若以后估计 det Ĥ，不得把 Ŵ² 当作免费 normalization 或重复计算其内容。

Rank-two displacement 本身不保证任何小量：任意对角改动都保持 (2.5)，却可以改变 determinant。后续必须使用 (2.3) 里具体的 Q′−L′H 数据。本文不把一般 Loewner／Cauchy-like 线性代数恒等式声称为新定理；新增接口是它们在当前实际 A(0) 上的完整代数实现和费用。

## 3 Signed mixed-node 展开，逐 subset 保留符号

固定 σ。定义 continuous signed measure

    dω_σ(t)=1_(t≥0)P(t)ρ_σ(t)/E(t)dt。

则 G_σ 是其 h 阶 moment matrix，且 σ(A) 是 dω_σ−Ξ_σ^an∑β_kδ_(s_k) 的 moment matrix。对 S⊂{N+1,…,J}，记 m=|S|、r=h−m，

    V(S)=∏_(k<l,k,l∈S)(s_l−s_k)，
    C_(σ,S)=det(∫t^(i+j)∏_(k∈S)(t−s_k)²dω_σ(t))_(0≤i,j<r)，
    C_(σ,S)=1，当 r=0。

把 signed Heine 积分按选入的不同负节点展开，得到精确恒等式

    det σ(A)=∑_S (−Ξ_σ^an)^|S| (∏_(k∈S)β_k)V(S)² C_(σ,S)。 (3.1)

重复负节点的 Vandermonde 为0。选位的 binomial factor、m! 种节点顺序及 Heine 的 1/h! 恰合成剩余 continuous determinant 的 1/r!，所以 (3.1) 没有额外 m!。

更一般，作为完整 polynomial identity，

    σ(F)(X)=∑_S(X−Ξ_σ^an)^|S|(∏β_k)V(S)²C_(σ,S)。 (3.2)

不能从代数左侧推断每个右侧 period term 分别代数或为零。这个表达只在同一个 σ 内由真实积分构造，不在 embeddings 之间传播零关系。

## 4 全部 embeddings 的共同 paid positivity 与 minor 符号

对每个 σ，令 ε_σ∈{±1} 使 ε_σw_σ 的最终 Fourier 首项为正。分别应用 weighted-poles 的两区间证明，得到固定 K_σ；选

    d_h≥ceil((max_σ K_σ)√h)。                       (4.1)

这是原 d=O(√h) 预算中的一个充分选择，常数依赖全部 transported directions。它不是无成本假设，也不要求 ε_σ 相同。

令 P_(σ,+)、P_(σ,−) 分别为 ε_σdω_σ 的正、负部分的 h 阶 moment matrices。源稿实际证明负／指定正区间的 quadratic-form 比≤1/2，因此对每个 degree<h 的 polynomial 成立矩阵序

    0≤P_(σ,−)≤(1/2)P_(σ,+)。                      (4.2)

定义

    P_σ=ε_σG_σ=P_(σ,+)−P_(σ,−)>0，
    C_(σ,abs)=P_(σ,+)+P_(σ,−)。

于是

    P_σ≤C_(σ,abs)≤3P_σ。                           (4.3)

这些关系在正的 (Mh) diagonal congruence 后仍成立。

对 (3.1) 的 subset S，任意 degree<r 的非零 f 与 ∏_(k∈S)(t−s_k) 相乘后次数≤h−1。故它仍落在 (4.2) 覆盖的 polynomial 空间。因此

    ε_σ^(h−|S|) C_(σ,S)>0。                        (4.4)

这同时处理 continuous weight 变号与全部 Christoffel minors，而不是只知道整块 determinant 的符号。

## 5 负节点惯性、正系数二变量表达与全实根性质

对 k>N，P(s_k) 的符号为 (−1)^(d+N)，E′(s_k) 的符号为 (−1)^(k−N−1)。所以

    sign β_k=(−1)^(d+k+1)。                        (5.1)

令 B_+、B_− 分别由 β_k>0、β_k<0 的节点构造：

    B=B_+−B_−，
    B_±=∑_(±β_k>0)|β_k|v(s_k)v(s_k)^T≥0。

由于 h 个 nodes 不同，B_+、B_− 的 ranks 正好是对应节点数 n_+、n_−。两者之和为 h，各不超过⌈h/2⌉，奇 h 的差为1。该惯性不依赖 σ，也不因 normalization 改变。

在 common paid positivity 下，定义

    D_σ(x,y)=det(P_σ+xB_++yB_−)。

用 (3.1) 和 (4.4) 或 PSD mixed minors 展开，每个可行 monomial x^a y^b 的 coefficient 都严格为正：a≤n_+，b≤n_−，a+b≤h。实际 determinant 对应

    ε_σ^hdetσ(A)=D_σ(−η_σ,η_σ)，η_σ=ε_σΞ_σ^an。  (5.2)

所以它是一个正系数二变量 determinant polynomial 在异号直线上的精确相消；不能在这个 specialization 前逐 coefficient 取绝对值而仍声称保留了目标机制。

此外，全部 σ(F)(X) 都只有实根。证明是

    ε_σ[σ(A)+XB]=P_σ+ε_σ(X−Ξ_σ^an)B。

将 P_σ 正定平方根提出，P_σ^−1/2BP_σ^−1/2 是实对称可逆矩阵。设其 eigenvalues 为 θ_j≠0，则根为

    X=Ξ_σ^an−ε_σ/θ_j。                            (5.3)

这不是说 Ξ_σ^an 是代数数；左侧 polynomial 本已有代数 coefficients，而 θ_j 依赖真实 Gram。该结论给出以 Ξ_σ^an 为参照、左右根数由 B 惯性决定的 definite-pencil 结构，未提供根距0或彼此分离的有效小量。

## 6 半秩相消的精确 determinant 因子

以下可在未缩放或已缩放矩阵上使用；为配合全局账目，取同一 Ā_σ normalization。将 P_σ、B_± 理解为已缩放矩阵，记

    E_σ=P_σ+|Ξ_σ^an|(B_++B_−)>0。                 (6.1)

当 η_σ=0 时，ε_σĀ_σ=P_σ=E_σ，没有任何相消因子。

当 η_σ≠0，若 η_σ>0，取 B_bad=B_+、B_good=B_−；若 η_σ<0，交换两者。置

    T_σ=P_σ+|η_σ|B_good>0，
    K_(σ,sp)=|η_σ|T_σ^−1/2 B_bad T_σ^−1/2≥0。

K_(σ,sp) 的正 eigenvalues λ_(σ,j)>0 共 r_σ=rank B_bad≤⌈h/2⌉ 个，其余为0。则

    ε_σ^hdetĀ_σ=detT_σ ∏_(j=1)^(r_σ)(1−λ_(σ,j))，
    detE_σ=detT_σ ∏_(j=1)^(r_σ)(1+λ_(σ,j))。        (6.2)

从而精确有

    |detĀ_σ|/detE_σ
       =∏_(j=1)^(r_σ) τ_(σ,j)，
    τ_(σ,j)=|1−λ_(σ,j)|/(1+λ_(σ,j))∈[0,1)。       (6.3)

这保留全部真实符号，不是一条 TV 上界。λ=1 对应实际 determinant 为0，不能默默取其对数。在原指定零关系及 common positivity 的条件下，Δ≠0；代数 embedding 单射给所有 σ(Δ)≠0，所以此分支全部 τ>0。

谱量不被当作代数数或 p-adic 数。若只需精确验证 determinant lemma，也可用不含平方根的 r_σ×r_σ reduced matrix，它与 K_(σ,sp) 的非零谱相似。

## 7 正 envelope 与 TV 下预算的合法连接

原 normalized measure 的负 nodes 与 [0,∞) 连续支撑不交，所以完整 TV moment matrix 恰为

    V_(σ,matrix)=C_(σ,abs)+|Ξ_σ^an|(B_++B_−)。

由已证明的 (4.3)，

    E_σ≤V_(σ,matrix)≤3E_σ，
    detE_σ≤V_σ,h≤3^hdetE_σ。                       (7.1)

因此不能直接把 TV 的下界凭空移给任意正 envelope；本稿只在上述 common positivity 与明确 factor 3^h 下进行转移。两者的 h² 主率一致，损失至多 hlog3。

沿用已审 S_good、C_cond，定义两个正的全局 quantities：

    B_h=C_cond^g(Mh)^(2gh(d+5N))∏_σV_σ,h/S_good^g，
    P_h=C_cond^g(Mh)^(2gh(d+5N))∏_σdetE_σ/S_good^g。

则

    3^−gh B_h≤P_h≤B_h。                            (7.2)

当 N/h→λ>1/2、d 满足 common (4.1) 且仍 O(√h)，上一稿的严格 lower bound 因而给

    liminf h^−2logP_h ≥ g K(λ,M)>0，
    K(λ,M)=(10λ−2)logM+1+2(λ+1)log2−2logπ。        (7.3)

完整 conductor stripping 和 lcm 项仍在 P_h 的精确定义中；(7.3) 只是舍去其额外非负渐近贡献后的较弱统一界。

## 8 精确 cancellation ledger 与必须补上的谱尺度

在 Δ≠0 的分支定义

    R_h=∑_σ∑_(j=1)^(r_σ)log[(1+λ_(σ,j))/|1−λ_(σ,j)|]≥0。

由 (6.3) 和原全局 normalization 得到精确等式

    log|Norm_(K/Q)(C_condΔ/S_good)|=logP_h−R_h。      (8.1)

这把曾被 total variation 抹掉的相消量明确分离出来，没有把它藏入 O(h²) 或未定义的“连接常数”。在指定 embedding，Ξ_id^an=0，所以 r_id=0；其它 Ξ 若也恰为0，同样没有该组因子，但绝不预设这一点。

### 8.1 一个限定且严格的无效性判据

若某种独立 spectral analysis 证明

    R_h=o(h²)，

则 (7.3)、(8.1) 给实际完整预算的 liminf 至少 gK(λ,M)>0。这时当前 determinant 与当前算术证书无法提供渐近负预算。

一个足够的此类分离条件是：全部非零 groups 满足 τ_(σ,j)≥e^−o(h)，其中 o(h) 对最多 O(h) 个 eigenvalues 一致。多项式下界 τ≥h^−C 尤其满足。此结论只针对这份明确 certificate 和参数族；不构成原零关系的普遍必要条件。

### 8.2 若要负预算，至少需要多强的相消

反过来，若要沿此精确账目证明严格负 h² 上界，必须补上 R_h 对 logP_h 的足够大下界。仅就 (7.3) 而言，至少需要

    R_h≥(gK(λ,M)+o(1))h²                           (8.2)

级别的相消；真正严格负预算还需超过完整的 logP_h，而不只是超过这个较弱 lower bound。

设 g>1，且只有原指定零关系已知。总的 active cancellation factors 数至多

    r_tot≤(g−1)ceil(h/2)。

若 (8.2) 成立，由最大的一个 log(1/τ) 至少等于平均值，必有某个非指定 embedding 的 factor 满足

    τ_(σ,j)≤exp{−[2gK(λ,M)/(g−1)+o(1)]h}。          (8.3)

若实际 active groups 更少，可用实际 r_tot 得到更强要求。这里 τ 是相对谱隙 |1−λ|/(1+λ)，不是误将 λ 的整体缩放当成谱逼近。

(8.2)–(8.3) 是实现所述负预算策略需要证明的尺度，**不是本稿已经证明实际 eigenvalues 具有这种共振**。若 r_tot=0，则 R_h=0，不应用除以 r_tot 的步骤。特别 g=1 时，在原指定零关系及 common positivity 下，这一已固定渐近证书没有其它 embedding 的 cancellation mechanism，故由 (7.3) 不能产生渐近负预算。

## 9 原创精确 QA

`check_signed_loewner_exact.py` 仅使用 Python 标准库，分开验证两个层次：

1. 原 M=3,4,6 的实际 Bernoulli moments 与有限 harmonic constants：108组原参数，逐项核验 actual Loewner congruence、Vandermonde determinant 费用、rank-two displacement、B 的对角化与 (Mh) 规范化
2. 独立有限正测度上的一般代数 identity：比较完整 formal determinant polynomial 的全部 coefficients，逐 subset 验证 mixed-node 展开和 Christoffel minors，并精确核验半秩 determinant ratios

计数见 `exact-checks.json`：540个 actual 结构检查、180个节点惯性符号、540个正 modified minors、72个完整 signed polynomial identity、144个 cancellation factorization，全部通过。有限正测度例只测试通用 determinant identity，绝不冒充原 Ξ_q 的证据。

没有近似原真实 periods，没有使用浮点 eigenvalues 推断 resonance，没有以有限检查替代全参数证明。来源与完整文件 hash 见 `PROVENANCE.json`。

## 10 可继续推进的实际接口

本稿把下一步缩小为两类明确数据：

- 代数侧：实际 Loewner diagonal Q′(s_k)−L′(s_k)H_(Mk)，以及其 displacement-rank-two 消元中的精确 pivots；必须保留 (2.4)、(2.6) 的全部尺度
- 实侧：半秩谱问题 (6.2) 中 λ≈1 的强度与数量，或等价的正系数二变量 determinant 在 (−η,η) 上的 cancellation；(8.1) 给出需要支付／赢得的准确总量

仅有 all-real roots、交替惯性、Loewner rank2 或“可能发生相消”均不足以宣布负预算。当前进展是 exact signed structure 与已支付尺度下的定量研究门槛，原猜想仍未解决。
