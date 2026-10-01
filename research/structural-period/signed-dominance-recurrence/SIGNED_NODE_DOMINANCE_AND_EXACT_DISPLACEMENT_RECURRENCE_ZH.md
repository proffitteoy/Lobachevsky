# Actual signed 节点主导区与精确 displacement 递推

2026-10-01。新的本地原创推导，待独立审读。本文继续处理实际 signed determinant，没有重新用正 TV 上界替代相消问题。

## 0 新结果与严格范围

对固定原整数 q、N/h→λ>1/2、d=O(√h)，并在需要正定 envelope 时采用全部 embeddings 的共同 paid positivity 常数，证明：

1. 若 λ≥2，则所有 embeddings 的 continuous Gram 相对 negative-node |B| 指数小。对每个非零 Ξ_σ^an，实际 determinant 有渐近

       detĀ_σ=(−Ξ_σ^an)^h detB̄ ·(1+O(h e^−c h))。

   Ξ_σ^an=0 则单独保留 continuous positive Gram。两种分支均不产生此前所需的 h² cancellation
2. 更一般，任何最低 transported active Fourier index a_σ≥2 的 embedding，在整个 λ>1/2 区间都满足同样的节点主导结论
3. 因而在当前已固定算术证书下，仍可能贡献所需强相消的区域只剩 1/2<λ<2 且 a_σ=1 的非指定 embeddings。这是当前证书的研究边界，不是原猜想对所有路线的限制
4. 实际 Loewner 矩阵的 rank-two displacement 在逐个／2×2 Schur pivot 下精确保持，给出完整 determinant 和逐 finite-place 估值恒等式；它不是说原矩阵秩为2，也不是已经获得沿 h 的闭合递推或新 factorial 内容

上述第1、2项由全参数 exponent comparison 和精确有理证书证明，不来自有限数值扫描。没有估计任何真实 period 的数值。

## 1 固定对象与已有 signed 接口

沿用原 family：

    s_k=−(Mk)²，N<k≤J=N+h，
    E(t)=∏_(N<k≤J)(t−s_k)， P(t)=t^dD_N(t)^5，
    A_ij=ℳ_0(t^(i+j)P/E)，
    β_k=P(s_k)/E′(s_k)， B=Vdiag(β_k)V^T。

对 σ，真实 continuous Gram 满足

    G_σ=σ(A)+Ξ_σ^an B。

原 designated 零关系仍仅为 Ξ_id^an=0；其它 Ξ 可为零或非零，以下逐个明确分支。p-adic 常数不参与本文。

用 p_k(t)=E(t)/(t−s_k) 的 coefficient matrix C 作整数 congruence，已有 exact Loewner reduction

    H=CAC^T， CBC^T=diag(L′(s_k))，L=PE，
    detA=detH/W²，W=∏_(k<l)(s_l−s_k)，
    diag(s)H−Hdiag(s)=u1^T−1u^T。

这里 u_k=Q(s_k)，Q 由原代数 moments 精确构造；H 的对角为 Q′(s_k)−L′(s_k)H_(Mk)。全部 Vandermonde 费用仍保留。

本文绑定的完整输入及 hashes 见 `PROVENANCE.json`。尤其 signed Loewner 输入正文 SHA256 为 `0c6ee0b97c139c72aede2f8a58fa32c08a3d9c3f6b196b13c31f2ce91c3a20eb`，TV 障碍输入为 `f02fd55a0f4120c1cbf48d95b03930b23b647a630df602fc8b8174ab3b359701`。新的引用不冒充这些稿件已经完成尚未返回的独立审读。

## 2 Relative Gram 的精确 diagonal ratio

在 C basis 中，令

    D=diag(|L′(s_k)|)>0， S=diag(sign L′(s_k))，
    R_(σ,h)=D^−1/2 C G_σ C^T D^−1/2。

则

    D^−1/2 Cσ(A)C^T D^−1/2=R_(σ,h)−Ξ_σ^an S。      (2.1)

由于 sign L′(s_k)=sign β_k，S 的正、负 entries 交替；S 是正交 involution。它的范数为1。

令 G_(σ,abs) 是 continuous absolute measure 的 Gram。对实向量，绝对值比较给

    −G_(σ,abs)≤G_σ≤G_(σ,abs)。

所以

    ||R_(σ,h)||≤tr(D^−1/2 C G_(σ,abs) C^T D^−1/2)
                   =∑_(N<k≤J) r_(σ,h,k)，            (2.2)

其中每个正 diagonal ratio 精确为

    r_(σ,h,k)=
      ∫_0^∞ P(t)E(t)/(t−s_k)² ·|ρ_σ(t)|dt
                           /|P(s_k)E′(s_k)|。         (2.3)

注意 numerator 是 P·E，而不是原 weight 的 P/E；两个 Lagrange factors 的全部费用已在 (2.3) 内。

## 3 全部节点一致的 exponent bound

令 λ_h=N/h，z=k/h，x=√t/(Mh)。固定一个紧区间 1/2<ℓ≤λ_h≤Λ。已核 finite Fourier estimate 为

    |w_σ(y)|≤C_σ y e^−2πa_σy/M。

定义

    I_L(x)=∫_0^Llog(x²+y²)dy，
    J_L(z)=∫_0^Llog|z²−y²|dy，
    K_λ(x)=4I_λ(x)+I_(λ+1)(x)，
    W_λ(z)=4J_λ(z)+J_(λ+1)(z)。                    (3.1)

与前一稿相同的 uniform Riemann error

    0≤h^−1∑_(l≤n)log(x²+(l/h)²)−I_(n/h)(x)
       ≤2ε_n/h， ε_n=log(n!)−nlogn+n≤1+logn

给 numerator 的完整 product bound

    ∏_(l≤N)(x²+(l/h)²)^5∏_(N<l≤J)(x²+(l/h)²)
       ≤exp(hK_(λ_h)(x)+8ε_N+2ε_J)。               (3.2)

### 3.1 Denominator 的端点层也精确支付

定义

    γ_(h,k)=|P(s_k)E′(s_k)|/(Mh)^(2(d+5N+h−1))。

直接 factorial 乘积给

    γ_(h,k)=k^(2d−6)(k+N)!^4(J−k)!(J+k)!
             /[2(k−N−1)!^4 h^(2(d+5N+h−1))]。

写 z=k/h 后，等价于精确恒等式

    γ_(h,k)=(1/2)z^(2d−6)(z−λ_h)^4 e^(hW_(λ_h)(z))
       ·exp(4ε_(k+N)−4ε_(k−N)+ε_(J−k)+ε_(J+k))。    (3.3)

因为 z−λ_h≥1/h、k−N≤h、z∈[ℓ,Λ+1]，有固定 c>0 使

    γ_(h,k)≥c h^−8 min(1,ℓ)^(2d)e^(hW_(λ_h)(z))。 (3.4)

这包括 k=N+1 和 k=J，没有把 factorial endpoints 当作普通内部 Riemann 点。

而

    W_λ′(z)=4log((z+λ)/(z−λ))
                  +log((λ+1+z)/(λ+1−z))>0，λ<z<λ+1。

故最小值为

    W_min(λ)=W_λ(λ)
      =8λlog(2λ)+(2λ+1)log(2λ+1)−10λ−2。            (3.5)

### 3.2 尾部与 d 的费用

将 (2.3) 的分子除以 (Mh)^(2(d+5N+h−1)) 后，使用 (3.2) 与 Fourier bound，所得 normalized numerator 至多为固定常数乘

    h^10∫_0^∞ x^(2d+1)e^(hK_(λ_h)(x)−2πa_σhx)
                           /(x²+z²)² dx。

同一尺度的 denominator 正是 γ_(h,k)，所以随后可直接与 (3.4) 相除；没有额外的 (Mh) 幂被省略。这里的 h^10 来自 (3.2) 的 exp(8ε_N+2ε_J)。

由 z≥ℓ，分母可安全以下界 ℓ⁴ 处理。K_λ(x) 随 x 只按 O(log x) 增长，而 −2πa_σx 是线性负尾；与上一稿的已付 Laplace argument 一样，可选固定 R≥1，在 [0,R] 提取 R^(2d)，并在 x≥R 将 2d/h≤1 的额外 logx 连同 product tail 吸收至指数衰减。于是存在固定 C,R，使

    ||R_(σ,h)||≤C h^19(R/min(1,ℓ))^(2d)
                 exp(hΓ_(λ_h,a_σ))，                 (3.6)
    Γ_(λ,a)=sup_(x≥0){K_λ(x)−2πax}−W_min(λ)。

h^19 包括 numerator 的 h^10、denominator 的 h^8 及 h 个 diagonal terms；不是隐藏的 h² 费用。d=O(√h) 时所有 prefactors 的 log 都为 o(h)。因此

    limsup h^−1log||R_(σ,h)||≤Γ_(λ,a_σ)。           (3.7)

这个估计直接控制 signed Gram 的 operator norm，不需要在 determinant 层面取 TV。absolute measure 只用于建立相对误差的安全 norm 上界，随后将回到精确 signed identity (2.1)。

## 4 两个全参数负 exponent 区域：不用数值扫描

把 b=λ+1/5。对 L∈[λ,λ+1]，有

    ∂²I_L(x)/∂L²=2L/(x²+L²)≤2/λ。

带权 Taylor／Jensen remainder 因而给

    4I_λ(x)+I_(λ+1)(x)≤5I_b(x)+4/(5λ)。            (4.1)

这里加权 variance 为 4(1/5)²+(4/5)²=4/5，故常数准确。

对 a=1,2，令 s_a=sin(πa/5)。函数 5I_b(x)−2πax 严格凹，其最大点是 x=b cot(πa/5)，最大值为

    10b[log(b/s_a)−1]。

因此

    Γ_(λ,a)≤D_a(λ):=
      10(λ+1/5)[log((λ+1/5)/s_a)−1]+4/(5λ)−W_min(λ)。 (4.2)

且 Γ_(λ,a) 随 a 单调不增。

求导得到

    D_a′(λ)=10log((λ+1/5)/(2λs_a))
                  −2log(1+1/(2λ))−4/(5λ²)。        (4.3)

### 4.1 全部 a≥1，当 λ≥2

由 sin(π/5)>7/12，对 λ≥2，(λ+1/5)/(2λs_1)<33/35<1，所以 D_1 严格递减。又

    D_1(2)<22log(132/35)−32log2−5log5+2/5。

利用 e^(2/5)<3/2 及下面的精确有理不等式，

    (3/2)(132/35)^22/(2^32·5^5)
      =15694875837511107032853175326421948416
         /29130436842016786701977252960205078125
      <3/5，

得到

    Γ_(λ,a)≤D_1(λ)<log(3/5)<−1/2，λ≥2，a≥1。     (4.4)

sin(π/5)>7/12 可由 sin²(π/5)=(5−√5)/8 及 (41/18)²>5 验证；两个 exponential/log inequalities 则由 convex 函数 1/t 的 midpoint integral bound 给出。故没有浮点符号判断。

### 4.2 全部 λ>1/2，当 a≥2

sin(2π/5)>9/10，所以 λ≥1/2 时 (λ+1/5)/(2λs_2)<7/9<1，D_2 亦严格递减。端点给

    D_2(1/2)<7log(7/9)+8/5−2log2
               <−14/9+8/5−4/3=−58/45。

这里仅用 logx≤x−1 和 log2>2/3。因此

    Γ_(λ,a)<−58/45，λ>1/2，a≥2。                  (4.5)

当 λ_h 从2下方趋于2时，不要求有限 h 都满足 λ_h≥2；(3.7) 及 D_a 的连续性仍给同一极限负界。所有固定 λ 参数均如此处理。

## 5 回到实际 determinant：非零 period 的节点主导

固定一个满足 (4.4) 或 (4.5) 的 embedding。令 δ_h=||R_(σ,h)||。由 (3.7) 的严格负 limsup，存在 c>0，使 δ_h=O(e^−ch)；这里不声称 δ_h 存在精确指数渐近。

若 ξ=Ξ_σ^an≠0，由 (2.1) 精确有

    detσ(A)/[(-ξ)^hdetB]
        =det(I−ξ^−1 S R_(σ,h))。                   (5.1)

一旦 δ_h<|ξ|/2，singular-value bounds 给

    (1−δ_h/|ξ|)^h
       ≤ |detσ(A)|/(|ξ|^h|detB|)
       ≤(1+δ_h/|ξ|)^h。

连续缩放 R→tR，0≤t≤1，不会穿过 singularity，故 (5.1) 的实 determinant 比值为正，并进一步得到

    detσ(A)=(-ξ)^hdetB·[1+O(hδ_h/|ξ|)]。            (5.2)

congruence 和 (Mh) normalization 在该比值中精确消去，故对 Ā、B̄ 也成立。这是 actual signed asymptotic，非 TV majorant 的结论。

这里没有为未知非零 ξ 猜一个统一有效下界。有限 h 的条件明确保留 |ξ|，渐近 threshold 允许依赖该固定非零实数。若 ξ=0，完全不除以 ξ；保留 σ(A)=G_σ 的 separate branch。

## 6 全局账目：哪些 cancellation 已经被排除

选全部 embeddings 的 common paid positivity d，使 P_σ=ε_σG_σ>0，且 continuous absolute Gram 满足

    P_σ≤C_(σ,abs)≤3P_σ。

定义已缩放正 envelope

    E_σ=P_σ+|Ξ_σ^an|B_abs。

在 C basis 中，B_abs 变成 D，P_σ 的 relative norm≤δ_h。故对 ξ≠0，

    1≤detE_σ/(|ξ|^h|detB̄|)≤(1+δ_h/|ξ|)^h。

结合 (5.1)，得到 actual/envelope 的 cancellation exponent

    0≤log(detE_σ/|detĀ_σ|)
       ≤h log[(1+δ_h/|ξ|)/(1−δ_h/|ξ|)]
       =O(hδ_h/|ξ|)→0。                            (6.1)

ξ=0 时 E_σ=ε_σĀ_σ，该指数严格为0。

因此：

- λ≥2 时，全部 embeddings 的 cancellation 总量为 o(1)。各 actual determinants 最终都非零：ξ=0 用 paid positivity，ξ≠0 用节点主导。此最终非零性不需要先假定原零关系
- λ>1/2 且 a_σ≥2 时，该 embedding 的 cancellation 指数为 o(1)

当前算术 certificate 下，正 envelope 的 full norm budget 已通过 E≤TV≤3E 合法继承下界

    liminf h^−2logP_h≥gK(λ,M)>0，
    K(λ,M)=(10λ−2)logM+1+2(λ+1)log2−2logπ。

又 actual full norm 的精确账目是 logP_h 减去全部 cancellation 指数。故在 λ≥2，得到对这一当前证书的 actual signed budget 的严格正 liminf，无法产生渐近负预算。不是说原 period 非零已由此得到，也不排除提高算术内容或改换 family。

## 7 剩余低频 embeddings 的精确计数

实 Galois group (Z/MZ)^×/{±1} 在 primitive 上半圆指标上正则作用。对每个原 active index b，恰有一个 embedding 将它送到 ±1；不同 b 给不同 embedding。transport 只是带符号置换，不会把两个不同 active coefficients 合并。

因此

    #{σ:a_σ=1}=#supp(q)=m。

在原指定零关系下，id 的 period 已为0，无 cancellation。若 q_1≠0，则 id 属于上述 m 个低频 embeddings；否则 id 不在其中。因此对剩余 1/2<λ<2 区间，潜在 active cancellation groups 至多

    m_eff=m−1_(q_1≠0)。                            (7.1)

其中其它 period 恰为0的 groups 还应删去，但不预设它们为零。

由上一稿的半秩 identity，每组最多⌈h/2⌉个 relative gaps。所有高频 groups 的贡献现在已证明为 o(1)。所以若仍试图用当前 certificate 取得负 h² budget，且 m_eff>0，至少要在这些低频 embeddings 中证明某个

    |1−λ_(σ,j)|/(1+λ_(σ,j))
       ≤exp{−[2gK(λ,M)/m_eff+o(1)]h}。             (7.2)

这只是所述策略必须补出的尺度，不是已证明共振存在。m_eff=0 时不做除法；此时全部 cancellation 为 o(1)，当前 λ>1/2 渐近证书同样不能闭合。

这里保留原 q、原指定关系和原参数费用。没有把其它字母零关系当成必要条件，也没有采用“全轨道同为零”的旧强条件。

## 8 Rank-two displacement 的精确 Schur 递推

下面给实际 Loewner matrix 的可执行 recurrence，不把低 displacement rank 误当矩阵低 rank。

设当前 symmetric matrix H 的互异 nodes 为 x_i，并有 generators u,v，使

    (x_i−x_j)H_ij=u_i v_j−v_i u_j。

初始是 x_i=s_i、u_i=Q(s_i)、v_i=1。若 pivot a=H_00≠0，记 w_i=H_i0。删除 index0 后，

    H_new,ij=H_ij−w_iw_j/a，
    u_new,i=u_i−(w_i/a)u_0，
    v_new,i=v_i−(w_i/a)v_0，
    diag_new,i=H_ii−w_i²/a。                         (8.1)

直接代入并用 (x_i−x_0)w_i=u_i v_0−v_i u_0，得

    (x_i−x_j)H_new,ij
       =u_new,i v_new,j−v_new,i u_new,j，
    detH=a detH_new。                               (8.2)

因此只需更新两个 generators 与 diagonal，off-diagonal 仍可由 node differences 重建。更新后 v 不再通常等于1，不能错误地坚持原始特殊形状。

### 8.1 零 pivots 与 2×2 blocks

允许同步 permutation。若有非零 diagonal，可选1×1 pivot；若全部 diagonal 为0但存在非零 off-diagonal b，则对应2×2 block determinant 为−b²≠0，可安全使用。若全部 entries 为0，则当前 block singular，det 为0。

对任意 invertible pivot block T=H_BB，W=H_RB，精确更新为

    H_new=H_RR−WT^−1W^T，
    u_new=u_R−WT^−1u_B，
    v_new=v_R−WT^−1v_B，
    detH=detT·detH_new。                            (8.3)

将原 displacement identity 按 blocks 展开，直接得到相同 rank-two generator identity。该算法不依赖 generic nonzero-pivot 假设；对非奇异 symmetric matrix 总能按上述方式继续。

### 8.2 当前真实 finite-prime 接口与限制

在所有非零 pivot blocks 的分支上，

    Δ=∏_blocks detT / W²，
    v_𝔭(Δ)=∑_blocks v_𝔭(detT)
                       −2∑_(k<l)v_𝔭(s_l−s_k)。      (8.4)

node differences、pivot denominators 和 Vandermonde 费用全在等式中。它提供对 actual determinant 的精确递推估值接口，并不要求控制 formal F(X) 的全部 coefficients。

但 (8.1)–(8.4) 目前是固定 h 矩阵内部的 elimination，不是把 h 增至 h+1 后仍落回同一个原 q-family 的闭合 recurrence。没有已证明的 uniform pivot valuation invariant，就不能把这个算法声称为新的 factorial 内容定理。若某处 detΔ=0，估值按+∞处理，不能对零 pivot 直接除法。

## 9 原创 exact QA 与停止点

同目录 `check_dominance_and_displacement_exact.py` 仅用 Fraction 标准库，精确核验：

- 两个全参数 exponent 区域使用的有理数证书
- relative-Gram denominator 的 direct product 与 factorial identity，含两个端点层
- rank-two displacement 状态、1×1／2×2 pivot 更新及完整 determinant product，包含零 diagonals 和 singular examples

它不近似真实 periods，不计算浮点 spectral gaps，也不以有限运行证明参数范围。定理由第2–8节的一般证明承担。

本轮实际缩小了可用区：当前证书的 signed cancellation 只需继续研究低频 embeddings 在 1/2<λ<2 的部分；λ≥2 不是一个值得继续仅靠本证书优化的 asymptotic region。下一条实质性任务是对这段剩余区间的 Loewner diagonal／Schur pivots 建立新的 uniform 算术或谱结构，不能仅再报告 rank2 标签、有限检查或更紧的正 majorant。
