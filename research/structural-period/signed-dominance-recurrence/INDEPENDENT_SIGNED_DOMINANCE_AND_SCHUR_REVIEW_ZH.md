# Actual signed 节点主导与 Schur 递推的独立审读

2026-10-01。结论：**两处必要局部修订已经落实，修订稿通过独立审读。** 全参数负 exponent 区域、actual signed 节点主导、低频支持计数、当前算术证书的正预算结论，以及1×1／2×2 Schur generator 递推均成立。

原稿把一个已证指数上界写成未经证明的精确指数渐近，且在展示 relative-Gram numerator 积分时没有明确同尺度 normalization 与 h^10 因子。本次指出这两点后，作者保存旧版并修正正文；主定理、h^19 费用和两个参数区域不需改变。下面的通过结论严格绑定修订后版本。

## 1 版本绑定与已完成的修复

最初送审正文 SHA256：

`cca87a64c25d6b142721a161da6e6fbe5fbf2c29d1af02405caff44b89d44d9a`

作者完整保存于：

`../lobachevsky-signed-dominance-recurrence/revisions/SIGNED_NODE_DOMINANCE_v1_cca87a64.md`

最终审定正文：

`../lobachevsky-signed-dominance-recurrence/SIGNED_NODE_DOMINANCE_AND_EXACT_DISPLACEMENT_RECURRENCE_ZH.md`

15802 bytes，SHA256：

`7394854e98decb8ea0a9b714f3cf84d1312d232b2d9a0808e9af47cda6c99c49`

两处修订为：

1. 第5节现仅写“存在 c>0，δ_h=O(e^−ch)”，并明确不声称精确指数渐近。负 limsup 足够证明这项 upper bound，却不足以单独证明 lim h^−1logδ_h 存在；后续 determinant 估计只需要 upper bound
2. 第3.2节明确先将 numerator 除以 (Mh)^(2(d+5N+h−1))，与 γ_(h,k) 同尺度比较；并在积分前显式保留由8ε_N+2ε_J给出的 h^10。该费用原本已在后面的 h^19 中列入，所以修订补齐中间公式，不改变最终有限 h 界

完整 diff 保存为 `reviewed-source-revision.diff`。本次审读没有代作者改写源文件，也没有远端写入；原稿与原 provenance 的归档 hash 均已验证。

输入链包括此前 actual-content、全嵌入率与 signed-Loewner 稿，以及它们已完成的独立审核。新稿关于其成稿时来源状态的文字不替代本次追加的审核链。详细 byte/hash 见 `input-integrity-checks.json` 和 `AUDIT_PROVENANCE.json`。

## 2 Relative Gram 的精确对象

固定 M、原非零整数 q、K，h≥1、N,d≥0 为整数，J=N+h。令

    s_k=−(Mk)²，E(t)=∏_(N<k≤J)(t−s_k)，
    P(t)=t^dD_N(t)^5，L(t)=P(t)E(t)，
    β_k=P(s_k)/E′(s_k)。

实际矩阵是 A_ij=ℳ_0(t^(i+j)P/E)，B=Vdiag(β_k)V^T。p_k=E/(t−s_k) 的整数 coefficient matrix C 满足

    CBC^T=diag(P(s_k)E′(s_k))。

正 node matrix B_abs=Vdiag(|β_k|)V^T 因而满足

    CB_absC^T=D，D=diag(|P(s_k)E′(s_k)|)>0。          (R1)

令 S=diag(sign(P(s_k)E′(s_k)))，则 S²=I、||S||=1。由真实 Gram G_σ=σ(A)+Ξ_σ^anB，得到

    D^−1/2Cσ(A)C^TD^−1/2=R_(σ,h)−Ξ_σ^anS，
    R_(σ,h)=D^−1/2CG_σC^TD^−1/2。                   (R2)

β_k 与 P(s_k)E′(s_k) 的符号相同，因为它们之比为 E′(s_k)²>0。这正是 alternating signature S 的来源。

以 absolute continuous measure 构造 G_(σ,abs)。对每个 real polynomial 的二次型，

    −G_(σ,abs)≤G_σ≤G_(σ,abs)。

正 congruence 后，operator norm 不超过对应 positive matrix 的最大 eigenvalue，进一步不超过 trace。因此 source (2.2) 合法，而 trace 的第 k 项恰为

    r_(σ,h,k)=∫_0^∞P(t)E(t)|ρ_σ(t)|/(t−s_k)²dt
                              /|P(s_k)E′(s_k)|。    (R3)

分子的 P·E 是两个 Lagrange factors 与原 P/E 相乘的结果。若在这一步仍写 P/E，将漏掉整个 basis conditioning 的费用；修订稿没有这样做。

此处仅以 absolute measure 控制误差 norm，并未在 determinant 层面丢掉实际 signed correction。

## 3 Mh 换元的完整尺度

置 c=Mh、t=c²x²、z=k/h。记分子为 N_(σ,h,k)。由于

    |ρ_σ(t)|dt=c|w_σ(cx)|dx，

P(t)E(t)/(t−s_k)² 提出的 c 次数是2(d+5N+h−2)。所以精确有

    N_(σ,h,k)/c^(2(d+5N+h−1))
      =∫_0^∞[|w_σ(cx)|/c]x^(2d)
        ·∏_(l≤N)(x²+(l/h)²)^4
        ·∏_(l≤J)(x²+(l/h)²)/(x²+z²)²dx。           (R4)

Fourier upper bound 给 |w_σ(cx)|/c≤C_σx e^−2πa_σhx。可见该 c 次数确实与 source γ denominator 完全相同，没有残留 M 或 h 的额外次幂。

对 product 的对数，用已审 uniform Riemann 误差分别乘4与1，得到

    product≤e^[hK_(λ_h)(x)+8ε_N+2ε_J]，
    K_λ=4I_λ+I_(λ+1)。

固定 1/2<ℓ≤λ_h≤Λ 后，e^(8ε_N+2ε_J)≤常数·h^10。因此修订稿第3.2节显示的 h^10 恰是正确费用。独立 QA 以有理 proxy w 对整个 Jacobian 和 normalization 作精确比较，不借助数值积分。

## 4 Denominator 与端点层

直接乘积给

    ∏_(l≤N)(k²−l²)=(k+N)!/[k(k−N−1)!]，
    ∏_(l≤J,l≠k)|k²−l²|=(J−k)!(J+k)!/(2k²)。

将 E′ 的 l≤N 因子除去，再与 P(s_k) 相乘，得到

    γ_(h,k)=|P(s_k)E′(s_k)|/c^(2(d+5N+h−1))
      =k^(2d−6)(k+N)!^4(J−k)!(J+k)!
          /[2(k−N−1)!^4h^(2(d+5N+h−1))]。            (R5)

把 (k−N−1)! 写成 (k−N)!/(k−N)，再用 n!=n^ne^−ne^ε_n，得到 source (3.3) 的精确表达式

    γ_(h,k)=(1/2)z^(2d−6)(z−λ_h)^4e^(hW_(λ_h)(z))
       ·e^[4ε_(k+N)−4ε_(k−N)+ε_(J−k)+ε_(J+k)]。

所有 h 的代数次幂完全消去。保留最不利的 −4ε_(k−N) 给 h^−4；(z−λ_h)^4≥h^−4 再给 h^−4。其余 ε 项非负，z^−6≥(Λ+1)^−6，而 z^(2d)≥min(1,ℓ)^(2d)，所以

    γ_(h,k)≥c_0 h^−8min(1,ℓ)^(2d)e^(hW_(λ_h)(z))。  (R6)

k=N+1 和 k=J 均包含在内；后一处 ε_0=0，未对0取普通对数。

W_λ=4J_λ+J_(λ+1) 在 λ<z<λ+1 有

    W_λ′(z)=4log((z+λ)/(z−λ))
                        +log((λ+1+z)/(λ+1−z))>0。

故 minimum 在左端，值为

    W_min(λ)=8λlog(2λ)+(2λ+1)log(2λ+1)−10λ−2。       (R7)

这不是只对内部 nodes 的 Riemann approximation；factorial formula 已负责端点费用。

## 5 Uniform Laplace bound 与 h^19

令 f_(λ,a)(x)=K_λ(x)−2πax，F_(λ,a)=sup_(x≥0)f_(λ,a)(x)。K_λ′′<0，且 K_λ(x)=O(logx)；因此 F 有限。对 λ 在固定 compact 区间、固定 a，所有 maxima 可限制在同一个有限区间。

下面补全 source 压缩表述的尾部证明。x≥Λ+1 时，每个 log(x²+y²)≤2logx+log2，因此

    f_(λ_h,a)(x)≤(10Λ+2)logx+(5Λ+1)log2−2πax。

目标在 x=1 有共同下界 m，因此 F_(λ_h,a)≥m。最终 2d/h≤1。可以选固定 R≥1，使所有 x≥R 满足

    f_(λ_h,a)(x)+(2d/h)logx≤m−πax。

因为左边加 πax 后至多是固定倍数 logx 减去 πax，选 R 足够大后它单调递减，此选择控制整个尾部。于是

    ∫_R^∞x^(2d+1)e^(hf_(λ_h,a)(x))dx
       ≤e^(hF_(λ_h,a))∫_R^∞x e^−πax dx。

在[0,R]上提取 R^(2d)，剩余积分不超过 R²e^(hF)/2。分母(x²+z²)²≥ℓ⁴，于是整个积分至多固定常数乘 R^(2d)e^(hF)。

结合 numerator h^10、denominator h^−8 与 h 个 diagonal ratios，得到

    ||R_(σ,h)||≤C h^19(R/min(1,ℓ))^(2d)
                      ·e^[hΓ_(λ_h,a_σ)]，
    Γ_(λ,a)=F_(λ,a)−W_min(λ)。                      (R8)

当 d=O(√h) 时 prefactor 的 log 为 O(logh+√h)=o(h)。λ↦Γ_(λ,a) 连续：I 的连续性与统一尾部约束给 supremum 的连续性，W_min 为显式连续函数。因此

    limsup h^−1log||R_(σ,h)||≤Γ_(λ,a_σ)。            (R9)

无需假定 λ_h 收敛速度，也无需最大点远离0。原稿的精确指数等式不能由 (R9) 单独推出；修订后的指数 upper bound 则足够。

## 6 Jensen 上界的常数

令 b=λ+1/5。对 L∈[λ,λ+1]，

    ∂²I_L(x)/∂L²=2L/(x²+L²)≤2/λ。

在 b 展开并乘权重4、1，线性余量4(λ−b)+(λ+1−b)=0。二次 remainder 的和为

    [4(1/5)²+(4/5)²]/λ=4/(5λ)。

所以 source 的

    K_λ(x)≤5I_b(x)+4/(5λ)

是带明确 remainder 的 upper bound；没有误用 convex Jensen 的方向。

对 a=1,2，5I_b(x)−2πax 严格凹，其 derivative 为10 arctan(b/x)−2πa，唯一 maximum 在 x=b cot(πa/5)>0。代入后含 x 的线性项精确消去，得到

    sup_x[5I_b(x)−2πax]=10b[log(b/s_a)−1]，
    s_a=sin(πa/5)。

因此 Γ_(λ,a)≤D_a(λ)，其中 source (4.2) 正确。对 a≥3 不使用此 interior-maximizer 公式，而用 Γ 随 a 单调不增；source 已作此区分。

直接求导给

    D_a′=10log((λ+1/5)/(2λs_a))
                          −2log(1+1/(2λ))−4/(5λ²)。 (R10)

W_min′ 中的常数8+2−10恰好消去；没有漏掉 derivative 常数。

## 7 两个负区域的精确证书

### 7.1 λ≥2 与全部 a≥1

sin²(π/5)=(5−√5)/8。因为 (41/18)²>5，得到 sin(π/5)>7/12。λ≥2 时

    (λ+1/5)/(2λs_1)<(6/7)(1+1/10)=33/35<1。

(R10) 的三项都严格负，故 D_1 严格递减。端点是

    D_1(2)<22log(132/35)−32log2−5log5+2/5。

严格凸函数1/t的 midpoint integral bound 给 log(3/2)>2/5，所以 e^(2/5)<3/2。再使用精确有理数

    (3/2)(132/35)^22/(2^32·5^5)
      =15694875837511107032853175326421948416
         /29130436842016786701977252960205078125
      <3/5。

于是 D_1(2)<log(3/5)。同一 midpoint bound 给 log(5/3)>1/2，故

    Γ_(λ,a)<log(3/5)<−1/2，λ≥2、a≥1。              (R11)

这些符号由精确 inequalities 给出；没有用小数或有限参数扫描。

### 7.2 λ>1/2 与全部 a≥2

sin²(2π/5)=(5+√5)/8>7/8>81/100，所以 s_2>9/10。λ≥1/2 时

    (λ+1/5)/(2λs_2)<(5/9)(1+2/5)=7/9<1。

D_2 严格递减，且

    D_2(1/2)<7log(7/9)+8/5−2log2
       <−14/9+8/5−4/3=−58/45。                     (R12)

这里用了 logx≤x−1 与 midpoint bound log2>2/3。由 Γ 对 a 的单调性，(R12) 适用于所有 a≥2。

若 λ=2 而 λ_h 从2下方趋近，无需有限 h 均落在 λ_h≥2；(R9) 与 D_1 的连续性仍给严格负 limsup。这一 boundary 处理正确。

## 8 Actual signed determinant 的节点主导

固定满足 (R11) 或 (R12) 的 embedding。由严格负 limsup，存在 c>0，使 δ_h=||R_(σ,h)||=O(e^−ch)。这里 M、q、σ 固定；Ξ_σ^an 也是不随 h 改变的固定实数。

若 ξ=Ξ_σ^an≠0，由 (R2) 与原 B 的同一 congruence 得到精确比值

    detσ(A)/[(-ξ)^hdetB]=det(I−ξ^−1SR_(σ,h))。       (R13)

因为 S 是 orthogonal involution，||ξ^−1SR||≤δ_h/|ξ|。当 δ_h<|ξ|/2 时，全部 singular values 位于[1−δ_h/|ξ|,1+δ_h/|ξ|]，给 determinant absolute value 的两侧乘积界。

该矩阵一般不对称，但无需假称它对称。沿 I−tξ^−1SR、0≤t≤1 的实连续路径，norm 条件保证始终可逆；det 从1出发不变号，所以 (R13) 本身为正。再用 hδ_h/|ξ|→0，得到

    detσ(A)=(-ξ)^hdetB[1+O(hδ_h/|ξ|)]。              (R14)

所有 C basis 和 Mh normalization 在比值中精确消去，所以同式适用于 Ā_σ 与 B̄。固定非零 ξ 的1/|ξ|可吸收入 asymptotic constant，但在 finite-h 条件中不能删除。修订稿保留了 δ_h<|ξ|/2，没有凭空给未知 period 一个统一有效下界。

若 ξ=0，不能用 (R13) 除法；应保留 σ(A)=G_σ 的独立分支。在后面的共同 paid positivity 选择下 ε_σG_σ>0，因而该分支非零且没有 envelope cancellation。对 d 仅满足 O(√h) 而未取充分常数的情况，不能免费加上此 positivity；source 第6节已经明确要求共同充分选择。

## 9 Envelope cancellation 与全局 h² 预算

取共同 paid positivity 的 d，仍保持 O(√h)。设 P_σ=ε_σG_σ>0。前一稿已证明同尺度下

    P_σ≤C_(σ,abs)≤3P_σ，
    E_σ=P_σ+|ξ|B_abs，
    detE_σ≤V_σ,h≤3^hdetE_σ。

在 C basis 再以 D normalize，B_abs 变为 I，P_σ 变为 ε_σR，其全部 eigenvalues 位于(0,δ_h]。因此 ξ≠0 时

    1≤detE_σ/(|ξ|^h|detB̄|)≤(1+δ_h/|ξ|)^h。

结合 (R13) 的 lower bound，

    0≤log(detE_σ/|detĀ_σ|)
       ≤hlog[(1+δ_h/|ξ|)/(1−δ_h/|ξ|)]
       =O(hδ_h/|ξ|)=o(1)。                          (R15)

ξ=0 时该 log 精确为0。这里 determinant/envelope 的小差是由 actual signed identity 加 relative norm 得到，不能仅从 TV 下界推出。

当 λ≥2 时，全部 embeddings 都在节点主导区域，因此全部 cancellation 的和为 o(1)。ξ=0 branches 由共同 positivity 非零，ξ≠0 branches 由 (R14) 最终非零。这个最终非零结论本身无需先假定原指定 period 为零。

当前 arithmetic normalization 的精确 norm ledger 是 logP_h 减去全部 cancellation logs，而既有 E≤TV≤3E 的比较已给

    liminf h^−2logP_h≥gK(λ,M)>0。

因此 λ≥2 时，这个实际 signed norm budget 的 liminf 严格正，当前证书不能得到渐近负预算。它不推出原 period 非零，也不排除改善算术内容、换 normalization、换 family 或采用其它参数策略。

对 λ>1/2、a_σ≥2 的单个 embedding，(R15) 同样成立；其 cancellation 贡献已是 o(1)，更不可能单独贡献所需的 h² 量。

## 10 低频支持的精确计数

原 primitive 上半圆指标集合可识别为 G=(Z/MZ)^×/{±1}。G 对自身的乘法作用是正则作用：对每个 active b，恰有一个类 a=b^−1 把 b 送到 ±1。不同 b 对应不同 a。

transport 是带符号 permutation，乘以的 γ_σ 非零。因此最低 active index 为1的 embeddings 正好是这些 m=#supp(q) 个类：

    #{σ:a_σ=1}=m。                                  (R16)

id 对应 a=1，它在此集合中当且仅当 q_1≠0。原指定零关系只消掉 id 的 period，故剩余 potential cancellation groups 的 upper count 是

    m_eff=m−1_(q_1≠0)。                              (R17)

其它 periods 若恰为0，还应删除其 groups；没有预设它们为零。q_1=0 时 id 不在低频集合，不能再无条件把 m 减1。source 正确保留了这个分支。

当 1/2<λ<2，所有高频 groups 的总贡献为 o(1)。若仍希望用当前 arithmetic certificate 获得负 h² 预算，需要在至多 m_eff·ceil(h/2) 个低频 factors 中承担至少(gK+o(1))h²的 cancellation。m_eff>0 时，平均值论证给至少一个 factor 满足

    |1−λ_(σ,j)|/(1+λ_(σ,j))
       ≤exp{−[2gK(λ,M)/m_eff+o(1)]h}。              (R18)

这是当前策略的必要待证尺度，不是实际 resonance 的证明，也不是充分条件。m_eff=0 时不得除以0；此时所有 cancellation 已为 o(1)，当前 λ>1/2 证书同样不能闭合。原 q 与原指定 relation 都保持不变，没有人为旋转目标或加入全轨道零关系。

## 11 1×1 Schur generator 更新

固定当前 symmetric H 与互异 nodes x_i，满足

    (x_i−x_j)H_ij=u_iv_j−v_iu_j。

选非零 diagonal pivot a=H_00，w_i=H_i0。Schur complement 是 H_new,ij=H_ij−w_iw_j/a。定义

    u_new,i=u_i−w_iu_0/a，
    v_new,i=v_i−w_iv_0/a。

展开新 generator exterior product，交叉项分别用

    u_iv_0−v_iu_0=(x_i−x_0)w_i，
    u_0v_j−v_0u_j=(x_0−x_j)w_j

化简，合计恰为 −(x_i−x_j)w_iw_j/a。因此同一 displacement identity 保持，diagonal 更新为 H_ii−w_i²/a，detH=a detH_new。

更新后 v 一般不再是全1向量，source 正确保留第二个 generator。若强行继续取 v=1，递推通常错误。独立 QA 从初始非恒定 v 的矩阵出发检查，避免只测试这一特殊形状。

## 12 任意 invertible block 与零 pivot

把 indices 分成 B、R，令 T=H_BB、W=H_RB。T 可逆时，source 更新

    H_new=H_RR−WT^−1W^T，
    u_new=u_R−WT^−1u_B，
    v_new=v_R−WT^−1v_B

成立。一个完整证明是把 generators 写成 U=[u,v]，J=[[0,1],[-1,0]]。原 displacement 为 XH−HX=UJU^T。其各 blocks 给

    X_R·W−W·X_B=U_RJU_B^T，
    X_BT−TX_B=U_BJU_B^T。

展开新 commutator 后，恰得到

    X_RH_new−H_newX_R
      =(U_R−WT^−1U_B)J(U_R−WT^−1U_B)^T。            (R19)

这里 X_R、X_B 表示各自 diagonal node matrices，并不是 H 的 cross block。证明不要求 T 自身与 X_B 对易；这一 internal block 项正是展开中必须保留的部分。

若有非零 diagonal，取1×1 pivot。若全部 diagonal 为0但存在非零 H_ij=b，取该2×2主 block，其 det=−b²≠0。若全部 entries 都为0，当前 block singular，不能继续除法。对于 nonsingular symmetric matrix，这个规则总能继续；同步行列 permutation 对 determinant 的符号贡献为 sign²=1。

source 没有假设所有 scalar pivots generic 非零，也没有把 displacement rank≤2误写成 matrix rank≤2。独立 QA 包括 forced 2×2、任意可逆2×2、Schur 后才出现的 singular block，以及完整零矩阵。

## 13 Finite-place 账目与未完成的 invariant

初始 actual H=CAC^T，detC²=W_original²。对全非零 pivot blocks，

    Δ=∏_blocks detT/W_original²，
    v_𝔭(Δ)=∑_blocks v_𝔭(detT)
                   −2∑_(k<l)v_𝔭(s_l−s_k)。         (R20)

此处 W_original 是原 Vandermonde，不是上一节临时使用的 cross block W。所有 pivot denominators 都包含在 v(detT) 内。因为 source 使用原未缩放 H，(R20) 不需再补 Mh normalization；若后续改用 Ĥ，必须另付其确切缩放次数。

这是一条 exact valuation identity，不是 uniform lower bound。它没有证明 pivots 的 valuations 按 h 满足某个新 invariant，也没有自动产生 factorial content。Schur 删除节点以后，generators 与 diagonal 已改变，通常不会落回 h−1 的原 q-family；因此它仅是固定 h 内部的闭合消元，不是跨 h 的 family recurrence。

若 Δ=0，v(Δ)=+∞，必须经 singular 分支处理，不能对零 block 取 inverse。source 对这个界限的说明正确。

## 14 独立精确 QA 与来源复现

本次 `check_dominance_recurrence_independent.py` 共10002项计数检查通过，包括：

- 784项 relative denominator product/factorial 与端点检查，4704项 denominator Mh 尺度
- 567项 continuous numerator Jacobian/Mh 尺度检查，明确保留修订要求的取消因子
- 45组 B_abs congruence 与 relative trace operator bound，135项 exact diagonal integral identity
- 19个 M 的66个 regular-action checks，555组全部非空支持的低频／指定 embedding 计数
- 48组保留 ξ 参数的 finite-h signed determinant/envelope inequalities，包含 ξ=10^−12 的实例；16组零 period 正定分支
- 一般矩阵的586个1×1和24个2×2 pivots、22次 singular stops、112个任意可逆2×2更新
- 原 M=3,4,6 actual Bernoulli/Hermite matrices 的135组完整消元与 Vandermonde determinant、1485项有限处 valuation 恒等式

actual rational constants 由独立 Bernoulli 与 harmonic 构造，quotient 使用 reversed reciprocal series，不导入作者程序。一般连续积分 identity 以 exact rational quadrature/proxy 验证代数换元；通用 determinant bound 使用显式有理 matrices，不冒充 actual period 的证据。

作者1288项结果逐字节复现。另核验3份来源 manifest 的76条声明，涉及64个唯一绑定文件，包括原版归档、修订版及前两轮独立审稿。所有精确 counts 与 hashes 见 JSON 回执。

复现命令：

    PYTHONDONTWRITEBYTECODE=1 python check_dominance_recurrence_independent.py
    PYTHONDONTWRITEBYTECODE=1 python verify_input_integrity.py

没有浮点谱计算，没有近似原真实或 p-adic periods。有限 QA 不能证明全参数 Laplace/Jensen 或 asymptotic statements；这些证明在第2–10节独立补全。

## 15 最终审定边界

修订后的证明足以支持两个 stated dominance 区域：λ≥2 的全部 embeddings，以及 λ>1/2 中 a_σ≥2 的 embeddings。在共同 paid positivity 和当前 arithmetic certificate 下，它们不能提供需要的 h² cancellation。

仍未被这份证明覆盖的 potential cancellation 来自原指定关系之外的低频 embeddings，以及1/2<λ<2区间。这个缩小后的区间并非保证有用；尚须证明实际谱或 pivot 的新 uniform 结构，或实质改善算术证书。rank-two、finite QA、精确消元本身都未完成该任务。

通过结论仅属于 SHA256 7394854e… 的修订稿。原稿两处缺口与修复过程已如实保留；本次不把修订后成立的结论倒签成旧稿无条件通过。
