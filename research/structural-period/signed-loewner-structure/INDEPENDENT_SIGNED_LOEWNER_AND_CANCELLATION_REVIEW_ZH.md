# 实际 Loewner 结构与半秩相消账目的独立审读

2026-10-01。结论：**绑定源稿在其明确范围内通过，无须修订。** 实际 A(0) 的 Loewner congruence、rank≤2 displacement、Vandermonde 与 normalization 费用、完整 mixed-node coefficients、交替惯性、共同付费正定化下的全实根 pencil，以及半秩 determinant identity 均成立。

尤其需要审查的连接步骤成立：源稿先证明同一归一化下 E_σ≤V_(σ,matrix)≤3E_σ，再把已有 TV 下预算转移给正 envelope。没有把 TV 下界直接转移给实际 signed determinant。末尾的指数相对谱隙只是**当前固定证书与指定渐近参数策略的必要输入**；源稿没有证明这种共振发生，也没有把它升格为原猜想对所有证明方法的必要条件。

## 1 绑定对象与独立性

被审正文：`../lobachevsky-signed-loewner-structure/ACTUAL_SIGNED_LOEWNER_AND_HALF_RANK_CANCELLATION_ZH.md`，16783 bytes，SHA256：

`0c6ee0b97c139c72aede2f8a58fa32c08a3d9c3f6b196b13c31f2ce91c3a20eb`

作者脚本 `check_signed_loewner_exact.py` 的 SHA256：

`2fb13e7b74832c4ba6614249245fa5c24b7fd0876d44b2371ee08df2fda28934`

作者结果 `exact-checks.json` 的 SHA256：

`ec27aac2be5ca7d326ab442d2eae80372dfa85bd3c22eca41f9688e102298bda`

本次完整阅读源稿、脚本、来源 manifest，逐式独立推导。此前全嵌入率稿的本地独立审稿已完成，其正文绑定为：

`../lobachevsky-all-embedding-rate-bound-audit/INDEPENDENT_ALL_EMBEDDING_RATE_AND_TV_REVIEW_ZH.md`

SHA256 `653eadba3e52ad6ec306e6f6031d48f48ad9178c371cb37f97952461770a6519`。

本次没有改动新稿中关于其成稿时来源状态的文字。旧状态说明不影响现在追加的独立审核链。所有来源文件的 byte/hash 均重新核验，作者结果逐字节复现。另写 cyclotomic power-basis、signed continuous measure、Sturm 与 reduced-matrix 精确 QA，不导入作者实现，不近似任何真实或 p-adic period。没有远端写入，没有修改冻结输入。

## 2 固定 family 与 Lagrange 换基费用

固定原 M、q、K，h≥1，N,d 为非负整数，J=N+h。写

    s_k=−(Mk)²，N<k≤J，
    E(t)=∏_(N<k≤J)(t−s_k)，
    P(t)=t^dD_N(t)^5，L(t)=P(t)E(t)。

于是 A_ij=ℳ_0(t^(i+j)P/E)，β_k=P(s_k)/E′(s_k)，B_ij=∑β_ks_k^(i+j)。所有 β_k 都非零：s_k≠0，且 s_k 不属于 D_N 的零点。

令 p_k(t)=E(t)/(t−s_k)，把其 coefficients 放在 C 的第 k 行。令 V_(i,k)=s_k^i，则

    CV=diag(E′(s_k))。

设 W=detV=∏_(k<l)(s_l−s_k)。节点顺序按 k 增加，而节点数值递减；这个符号约定须保留。逐对相乘得到

    ∏_k E′(s_k)=(−1)^(h(h−1)/2)W²，
    detC=(−1)^(h(h−1)/2)W。                         (R1)

C 的 coefficients 为整数，但一般不 unimodular。源稿没有把这次换基同先前 monic triangular 换基混淆。detC 的平方正好产生 W² 费用。

## 3 实际 Loewner 矩阵与 diagonal harmonic 项

写 L(t)=∑l_nt^n。定义

    Q(z)=ℳ_0((L(t)−L(z))/(t−z))
        =∑_(n≥1)l_n∑_(e=0)^(n−1)m_ez^(n−1−e)。      (R2)

商为 t,z 的 polynomial，故这里使用的仅是原 algebraic polynomial moments。没有引入新的 pole assignment 或 period。

### 3.1 非对角 divided difference

由于 L(s_k)=L(s_l)=0，

    [Q(s_k)−Q(s_l)]/(s_k−s_l)
      =ℳ_0(L(t)/[(t−s_k)(t−s_l)])，k≠l。

右边是 polynomial，且恰等于 ℳ_0(p_kp_lP/E)。减法顺序与分母顺序一致，因此没有多一个负号。

### 3.2 对角 correction

对 (R2) 求 z 导数，再取 z=s_k：

    Q′(s_k)=ℳ_0([L(t)−L′(s_k)(t−s_k)]/(t−s_k)²)。

分子在 s_k 有二重零，商仍为 polynomial。原 rational function 分解为

    L(t)/(t−s_k)²
      =[L(t)−L′(s_k)(t−s_k)]/(t−s_k)²
        +L′(s_k)/(t−s_k)。

最后一项的 pole 是 t+(Mk)²，原 ℳ_0 的值为 −H_(Mk)。所以对角恰为

    Q′(s_k)−L′(s_k)H_(Mk)。                          (R3)

这个符号重要：把它改成加号会改变实际 A(0)。本次以完整 actual Bernoulli moments 与 finite harmonic constants 独立计算，确认源稿的负号正确。

### 3.3 两个 congruence 与 displacement

(R2)–(R3) 合在一起给

    H=CAC^T，
    CBC^T=diag(E′(s_k)²β_k)=diag(L′(s_k))，
    detA=detH/W²。                                   (R4)

因此这确实是实际代数常数矩阵的 congruence，不是只对某个 positive surrogate 成立。

令 S=diag(s_k)、u_k=Q(s_k)。非对角相减直接给

    SH−HS=u1^T−1u^T，rank(SH−HS)≤2。                (R5)

对角 harmonic correction 与 S 对易，故不破坏此恒等式。但任意对角矩阵都与 S 对易；仅知道 rank≤2，无法控制 determinant 的大小或阻止它为0。源稿保留具体对角数据，没有把 displacement rank 当作小量定理。

## 4 归一化费用再次核对

记 c=Mh、ŝ_k=s_k/c²。Vandermonde 精确缩放为

    W=c^(h(h−1))Ŵ。

原 normalized actual matrix 满足

    detĀ_σ=c^−2h(d+5N)detσ(A)。

源稿定义 Ĥ_σ=c^−2(d+5N+h−1)σ(H)，因而

    detĤ_σ/Ŵ²
      =c^−2h(d+5N+h−1)+2h(h−1)detσ(H)/W²
      =detĀ_σ。                                     (R6)

这证明 h−1、平方以及 Mh 的次数全部正确。若以后从 detĤ_σ 估计 detĀ_σ，必须保留 Ŵ²；当前文件没有免费删除或重复支付它。

所有 P、B_±、T 与 E 的 normalized versions 都经过同一个正 scalar 和 diagonal congruence。它保留 positive-semidefinite order、惯性及 determinant ratios。相应 T^−1B_bad 变为相似矩阵，因此后面的非零谱 λ_(σ,j) 也不会因这次共同 normalization 获得虚假的“更小谱隙”。

## 5 完整 mixed-node polynomial identity

固定 σ，从 transported coefficients 重新定义 Ξ_σ^an 与 continuous measure ω_σ。真实 Gram 为

    G_σ=σ(A)+Ξ_σ^anB。

只有指定 embedding 可使用原 Ξ_id^an=0。这里没有把 σ 应用于未知 period 本身。

signed Heine identity 对 ω_σ−Ξ_σ^an∑β_kδ_(s_k) 可用：所有 moments 的绝对值可积，连续尾部指数衰减，离散部分有限。给定 subset S，m=|S|，r=h−m，选入的节点不能重复，因为重复节点使 Vandermonde 为0。

每个非重复 subset 的权为

    (−Ξ_σ^an)^m(∏_(k∈S)β_k)V(S)²。

continuous variables 与 negative nodes 之间的交叉 Vandermonde 恰为 ∏_(k∈S)(t−s_k)²，故剩余积分是 source C_(σ,S)。组合系数为

    [binom(h,m)m!]/h!=1/r!。

这已经是 r 阶 continuous determinant 的 Heine factor。因而精确得到

    detσ(A)=∑_S(−Ξ_σ^an)^|S|(∏β_k)V(S)²C_(σ,S)，
    σ(F)(X)=∑_S(X−Ξ_σ^an)^|S|(∏β_k)V(S)²C_(σ,S)。  (R7)

没有遗漏或多乘 m!。当 r=0 时 C_(σ,S)=1，符合 empty determinant。最高 X^h 系数是 (∏β_k)W²=detB≠0，因此 F 的 degree 确为 h。

右边是同一 embedding 内的真实积分 identity。左边的 coefficients 代数，并不允许逐项宣称右边每个 period expression 代数、为零或在 embeddings 间独立变换。

## 6 共同付费正定化真正控制全部 minors

对每个 σ，取 ε_σ 使 ε_σw_σ 的最低 active Fourier 首项为正。transported integer vector 仍非零；可能出现的整体 γ_σ 只是固定非零实倍数。翻转其符号后，正倍数同时缩放源 paid-positivity 证明的正、负质量，不影响所需二次型比较。

每个 embedding 的两区间证明给固定 K_σ，且统一于 N。实 embeddings 数目有限，所以可选共同

    d_h=ceil(K√h)，K≥max_σK_σ。

更大的 d 也保持该 positivity，但使用既有 h² 预算时仍须另保留 d=O(√h)。源稿后面已明确同时要求这两件事；不能只读 d≥ceil(K√h) 而允许 d 任意快增长。

令 P_+、P_- 为 ε_σω_σ 的正负部分的 h 阶 moment matrices。源 weighted-poles 证明对每个 degree<h 的 polynomial 给“负部分≤指定正区间的一半”。指定正区间质量不超过全部正部分，所以

    0≤P_-≤P_+/2。

从而

    P_σ=P_+−P_->0，
    C_(σ,abs)=P_++P_-，
    P_σ≤C_(σ,abs)≤3P_σ。                            (R8)

最后一步等价于2P_+−4P_-≥0。这里需要这项定量矩阵序，单凭 P_σ>0 不够。例如标量 P_+=1、P_-=3/4 时 P_σ=1/4>0，但 C_abs=7/4>3P_σ。独立 QA 包含这个辅助反例，用于确认 factor 3 的逻辑来源。

对 subset S 的 r 阶 modified Gram，任意非零 degree<r 的 f 乘以 ∏_(k∈S)(t−s_k)，得到非零 degree≤h−1 polynomial。因此它仍在 (R8) 控制的同一空间内。于是

    ε_σ^(h−|S|)C_(σ,S)>0。                          (R9)

这不需要额外把 degree 增加到 h+|S|，也无需逐 subset 再选择 d。它确实同时控制所有 Christoffel-modified minors。r=0 时结论为1>0。

## 7 交替惯性与二变量正 coefficients

每个 D_N(s_k) 的 N 个因子均负，因此

    signP(s_k)=(−1)^(d+5N)=(−1)^(d+N)，
    signE′(s_k)=(−1)^(k−N−1)，
    signβ_k=(−1)^(d+k+1)。                           (R10)

nodes 按 k 连续排列，符号严格交替。由 B=Vdiag(β_k)V^T 及 Sylvester 惯性律，B 的正、负惯性分别是 n_+、n_-。分拆 B=B_+−B_- 后，各 B_± 的 rank 正好等于对应节点数，因为 Vandermonde 的任何节点列子集独立。n_++n_-=h，各不超过 ceil(h/2)。

D_σ(x,y)=det(P_σ+xB_++yB_-) 的 coefficient 可逐 subset 写出。所有选入 β 的绝对值、Vandermonde² 与 (R9) 对应的 oriented minor 都严格正。每个满足 a≤n_+、b≤n_-、a+b≤h 的 monomial x^ay^b 至少有一个对应 subset，所以它的 coefficient 严格正；没有假定一般 PSD mixed coefficient 必然非零。

令 η_σ=ε_σΞ_σ^an，则

    ε_σ^hdetσ(A)=D_σ(−η_σ,η_σ)。                    (R11)

这条异号 specialization 是真实 cancellation 所在。若在 specialization 前先对所有 coefficients 取绝对值，就会重新退回正 majorant。

## 8 全 conjugate pencils 的实根结论

在共同 paid positivity 下，

    ε_σ[σ(A)+XB]
       =P_σ+ε_σ(X−Ξ_σ^an)B。

P_σ 正定，所以 K_σ=P_σ^−1/2BP_σ^−1/2 为实对称矩阵；B 可逆，故全部 eigenvalues θ_j 都非零。对应 determinant 等于非零常数乘

    ∏_j[1+ε_σ(X−Ξ_σ^an)θ_j]。

全部 h 个根因此是实数，计重数：

    X=Ξ_σ^an−ε_σ/θ_j。                              (R12)

这里没有证明 roots 简单。若 ε_σ=1，Ξ 左侧 roots 数为 n_+、右侧为 n_-；ε_σ=−1 时交换两数。没有根恰在 Ξ，因为 P_σ 可逆。以上并不提供 roots 与0或彼此之间的有效距离。

σ(F) 已是代数 coefficient polynomial，而 θ_j 由真实 Gram 构造；(R12) 是实分析表示，绝不据此把 Ξ_σ^an、θ_j 当作代数数，更不把不同 σ 的 Ξ 联系成 Galois orbit。独立 QA 另用允许重复 roots 的精确例子，防止误读“全实根”为“全部简单实根”。

## 9 半秩 cancellation 因子与 singular 分支

以下均取统一 normalized matrices。η_σ=0 时，ε_σĀ_σ=P_σ=E_σ，因子为空。η_σ≠0 时按 source 选 B_bad、B_good，置 a=|η_σ|，

    T_σ=P_σ+aB_good>0，
    ε_σĀ_σ=T_σ−aB_bad，
    E_σ=T_σ+aB_bad。

设 K=aT_σ^−1/2B_badT_σ^−1/2。它的 rank 恰为 r_σ=rankB_bad，正 eigenvalues λ_j>0 共 r_σ 个，其余为0。故

    ε_σ^hdetĀ_σ=detT_σ∏_(j≤r_σ)(1−λ_j)，
    detE_σ=detT_σ∏_(j≤r_σ)(1+λ_j)，
    |detĀ_σ|/detE_σ=∏_(j≤r_σ)|1−λ_j|/(1+λ_j)。       (R13)

r_σ≤ceil(h/2)。即使 η_σ≠0，也可能 r_σ=0，例如 h=1 时所有 B 质量位于 good 一侧；此时仍是空积1，不能假定必有 eigenvalue。

对 λ>0，τ=|1−λ|/(1+λ) 属于[0,1)。λ=1 时 τ=0，实际 determinant 为0；(R13) 仍完全成立，但不能把 logτ 当作有限数。原 Ξ_id^an=0 加共同 positivity 给 Δ≠0。由于 Δ∈K 且 embeddings 单射，全部 σ(Δ)≠0，故在这一指定非零分支中所有 active τ 都严格正，才可定义有限 R_h。

无 square roots 的实现也成立：写 B_bad=UDU^T，D 是 positive diagonal，则 aD U^T T_σ^−1U 与对称 positive-definite reduced matrix aD^1/2U^T T_σ^−1UD^1/2 相似。matrix determinant lemma 给相同的两个 reduced determinants。这避免浮点求谱，但没有把真实谱参数变成代数参数。

## 10 E 与 TV 的矩阵序必须先成立

continuous 支撑位于[0,∞)，负节点全部<0，二者不交。因而原 normalized signed measure 的完整 TV moment matrix 正好是

    V_(σ,matrix)=C_(σ,abs)+|Ξ_σ^an|(B_++B_-)。

由 (R8)，并令 a=|Ξ_σ^an|，

    E_σ=P_σ+a(B_++B_-)≤V_(σ,matrix)，
    V_(σ,matrix)≤3P_σ+a(B_++B_-)≤3E_σ。             (R14)

所以源稿没有凭空把 TV determinant 与某个任意 positive envelope 比较。通过 positive-definite congruence 或 eigenvalue 单调性，(R14) 给

    detE_σ≤V_σ,h≤3^hdetE_σ。

乘全部 g 个 embeddings 并保留同一个 C_cond、Mh 与 S_good，得到

    3^−ghB_h≤P_h≤B_h。                              (R15)

因此 logP_h 与 logB_h 之差至多 ghlog3，是 O(h)。在 N/h→λ>1/2、d 共同充分且仍 O(√h) 时，既有 TV 下预算确可合法转移为

    liminf h^−2logP_h≥gK(λ,M)>0，
    K=(10λ−2)logM+1+2(λ+1)log2−2logπ。               (R16)

lcm、conductor stripping 与全部 finite-h normalization 留在 P_h 定义内；这里只舍去已核实的额外非负渐近项。没有把 (R16) 直接移给 |detĀ_σ| 或实际 norm。

## 11 精确 ledger 与指数相对谱隙的条件性

在 Δ≠0 的分支，用 (R13) 对所有 embeddings 相乘，并代入已冻结算术 ledger，得到精确等式

    log|Norm(C_condΔ/S_good)|=logP_h−R_h，
    R_h=∑_(σ,j)log(1/τ_(σ,j))≥0。                   (R17)

ε_σ 的 determinant signs 在 absolute norm 中消失，没有额外 g、h 或2。指定 embedding 的 Ξ_id^an=0，故该组无因子；其它 zero groups 也应删除，但不能预先假定它们为零。

### 11.1 一致次指数分离的含义

若有独立证明 R_h=o(h²)，则 (R16)–(R17) 给实际完整预算的 liminf 至少 gK>0。这时当前参数族加当前 arithmetic certificate 无法通过渐近负预算得出矛盾。

例如，若存在与 σ,j 一致的非负 a_h=o(h)，使所有 active τ≥e^−a_h，则因因子总数 O(h)，

    0≤R_h≤O(h)a_h=o(h²)。

固定 C 的统一 polynomial separation τ≥h^−C 是其特例。单个 factor 的非统一 o(h) 陈述不足以交换这一步；源稿明确要求一致性，正确。

### 11.2 为负预算所需的最低 cancellation 尺度

若沿此 exact ledger 要证明严格负 h² 上界，至少必须获得 R_h 的 h² 级下界。由 (R16)，弱必要量为

    R_h≥(gK+o(1))h²。

严格负上界实际上要求超过完整 logP_h，并具有相应负 margin。超过其较弱 lower bound gKh² 本身不是充分条件。源稿已明确区分两者。

当 g>1，已知指定 embedding 不贡献因子，所以

    r_tot≤(g−1)ceil(h/2)。

若上述 h² 量成立，则 r_tot 最终非零；最大 log(1/τ) 至少是平均值。因此存在一个非指定 embedding 的 active factor，允许其指标依赖 h，满足

    log(1/τ)≥[2gK/(g−1)+o(1)]h，
    τ≤exp{−[2gK/(g−1)+o(1)]h}。                    (R18)

ceil(h/2) 的取整只影响 o(1) 部分。实际 active groups 更少时，平均值给更强要求。不能从“至少一个指数小 gap”反推出整个 R_h 足够大：它只是必要条件，绝非充分条件。

τ 是 |1−λ|/(1+λ) 的相对 gap。小 τ 确实迫使 λ 靠近1：当 τ≤δ<1 时，

    (1−δ)/(1+δ)≤λ≤(1+δ)/(1−δ)。

因此 (R18) 没有把 λ 整体趋于0或∞误当成强相消。源稿未证明实际 λ 达到这一范围。

### 11.3 g=1、空因子与反证策略

r_tot=0 时 R_h=0，不能除以 r_tot。g=1 且只有指定 embedding 时恰无其它 cancellation group，结合 (R16) 说明这份固定渐近证书不能得到负预算。

在原反设及已证整性、非零性下，Norm 本来是非零整数，所以 log|Norm|≥0。所谓“证明负预算”是反证策略所需的、将与这件事冲突的目标，并非本稿声称已经观察到一个负 norm 值。源稿 (8.2)–(8.3) 给的是该策略的最低待证输入，而不是原零关系成立必须满足的所有方法通用的限制。

## 12 独立 exact QA 的范围

同目录 `check_signed_structure_independent.py` 全部使用 Python 标准库。实际层采用15个 M，包括非平凡数域与 pure/mixed conductors；q 既有 primitive 基向量，也有交替整数方向。original moments 按 Bernoulli 定义生成，finite harmonic sums 精确计算，rational quotient 由反向 reciprocal-series 算法生成，与作者 long division 实现不同。

逐例核对：

- 整数 C 的 evaluation identity 及带符号 detC
- actual cyclotomic A 的 Loewner congruence、W² 费用与 normalized scale
- CBC^T 的完整 diagonal、rank-two displacement identity
- 全部 cyclotomic automorphisms 后的同一个 congruence
- 原 β_k 的交替符号

分析结构层另构造真正的 signed continuous measure：在[1,2] 上为 dt，在[0,1/2] 上为 −c dt。以 tr(P_+^−1N) 明确选 rational c，使 cN≤P_+/2。该选择用 PSD 相似矩阵的最大 eigenvalue 不超过 trace 来证明，不依赖浮点特征值。

在这些精确 signed continuous 例子中检查所有 modified minors、完整 determinant polynomial coefficients、二变量正 coefficient 支撑、E≤TV≤3E 的矩阵序与 determinant 界、全部半秩 reduced determinants。pencil polynomial 用 exact Newton interpolation 重建全部 coefficients；Sturm 序列独立核验实根数。另有 repeated-root、singular、Ξ=0 与 bad-rank=0 分支，以及“仅正定不足以给 factor 3”的反例。

独立检查共11900项通过，覆盖729组 actual 参数和4158个 automorphism congruences；包含372个 signed-continuous modified minors、180个 E/TV 矩阵与 determinant sandwich、60个完整 mixed-node polynomial、60个 Sturm 实根检查及108个非空半秩 factorization。作者1476项结果逐字节复现。另验证3份来源 manifest 的61条声明，涉及50个唯一绑定文件。

这些 surrogate 例子只验证通用 identity 与矩阵序推论，不冒充实际 periods 的证据。没有以 finite QA 证明 resonance、asymptotic rate 或原猜想。精确 counts 与 source integrity 结果见 JSON 回执。

复现：

    PYTHONDONTWRITEBYTECODE=1 python check_signed_structure_independent.py
    PYTHONDONTWRITEBYTECODE=1 python verify_input_integrity.py

完整输入及输出 SHA256 绑定见 `AUDIT_PROVENANCE.json` 与 `SHA256SUMS`。

## 13 审定结论与停止点

本稿确实把当前 family 从“只有一个正 majorant”推进到两条精确接口：实际代数 Loewner 数据，以及最多半秩的实谱 cancellation factors。已有 TV 障碍通过明确的3^h比较合法落到 envelope，再经精确 ledger 把需要的 cancellation 尺度单列出来。

这仍未证明 actual spectrum 的指数共振，也未给足够强的 R_h lower bound。rank-two displacement、交替惯性、全实根和指数 gap 的必要性各自都不能替代这项缺失。当前文字正确保持了这些边界，可按绑定版本通过独立审读，无须修订。
