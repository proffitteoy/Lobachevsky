# 实际常数矩阵的平方节点内容与完整全局预算

2026-10-01。新的本地推导，待独立审读。本文先固定完整预算的对象，再对 good primes 的实际 A(0) 证明一份明确的 factorial 内容界。证明逐项支付 polynomial quotient 与剩余 simple poles 的费用，不把既有 polynomial Hankel 内容直接移到 rational family。本文不证明负净预算或原猜想。

## 0 结果与仍未完成的部分

仍用原整数 q、h≥1、N,d≥0、J=N+h，以及未归一化的输入

    R_ij(t)=t^(d+i+j)D_N(t)^6/D_J(t)，
    D_n(t)=∏_(k=1)^n(t+(Mk)²)， 0≤i,j<h。

令 A_ij=ℳ_0(R_ij)，Δ=det A，并置

    T=max{MJ，2d+4h+12N−3，1}， L_T=lcm(1,…,T)。

对每个 p∤M、每个 𝔭|p，规范 v_𝔭(p)=1，有

    v_𝔭(Δ)≥12h v_p(N!)+4Σ_(i<h)v_p(i!)
                 −h v_p((2J+1)!)−2h floor(log_p T)。    (A)

这是对实际代数常数 Δ 的结论，无需给真实 period 定义 p-adic 值。右侧可正可负；没有声称每组参数都产生正的整数内容。

结合已经独立审过的 conductor-prime 界，(A) 给出一份明确的全有限处规范化。它恰好匹配原 determinant 的 h² log h 尺度，但剩余 h² 常数尚未证明为负。全部实嵌入的 normalized determinant 主率也尚未建立；尤其只能在指定 embedding 使用原假设 Ξ_q=0，其它 embeddings 仍有 full-rank period correction。现在不能把“good-prime 内容”说成唯一剩余问题。

## 1 当前输入和精确对象

使用以下冻结稿，不修改它们：

- Hermite functional、实际 family 与 O(√h) 正定化：`../lobachevsky-hermite-weighted-poles/HERMITE_COMPATIBLE_POLES_AND_PAID_GRAM_POSITIVITY_ZH.md`，SHA256 `076fc53d8b2ea61e464196784a8e892f92ff46fb08e39e4b269bcd1ad042e10b`
- bounded measure、导数损失与统一 moment clearing：`../lobachevsky-hermite-padic/PADIC_HERMITE_MOMENTS_CONTENT_AND_POLE_BOUNDARY_ZH.md`，SHA256 `45fab2b04e1e7e885c60131fadc49c233202b51a8a11df02205227e772af948e`
- pure conductor bridge：`../lobachevsky-pure-conductor-pole-bridge/PURE_CONDUCTOR_POLE_ASSIGNMENT_AND_CONSTANT_CLEARING_ZH.md`，SHA256 `aaa29b5789b4fe967af8305772dfe51710687fd7d6562f03f784bca23915a75e`
- mixed conductor support 与 actual core：`../lobachevsky-mixed-conductor-pole-core/MIXED_CONDUCTOR_SUPPORT_AND_ACTUAL_CONSTANT_CORE_ZH.md`，SHA256 `f3cc4b17cdec3ed7ffaf2ed8f315656787a4d3ff853f5bd19f538eb072f233bb`

固定 K=Q(ζ_M+ζ_M⁻¹)、g=[K:Q]、原整数方向 q 和原 O_K 值奇周期 c(k)。定义

    ℳ_X(t^e)=m_e， ℳ_X((t+j²)^(-1))=X−H_j，
    H_j=Σ_(1≤k≤j)c(k)/k²， j∈MZ_(≥0)。

ℳ_0 的 polynomial part 在 p∤M 处有已经认证的表示

    ℳ_0(F)=∫ d/dx[xF(−x²)]dη_q， ||η_q||_𝔭≤1。

这个式子目前只用于 polynomial F。所有仍有 poles 的部分在下文通过精确 partial fractions 处理，不塞回这个积分式。

旧的安全 entry certificate 是

    H̃_M·M^(2J−2)(2J)!·L_(MJ)²，
    H̃_M=M（M为prime power），否则 H̃_M=1。

它合法但未利用 rational numerator 的 factorial 内容。下文付过 division 损失后才改善 good-prime 部分。

## 2 当前预算不能省略的各项

完整 norm 比较必须同时保留：

1. h、N、d 和原 D_n 的 normalization。正定化可取 d=O_(M,q)(√h)，但 N/h 的选择同时改变解析 kernel 和算术 factorial 比例
2. 每个 p∤M 的实际 Δ 估值。本文用 (A)，并不要求其它证明也必须使用这份充分证书
3. 每个 p|M 的实际 Δ 估值。mixed/pure bridges 有独立边界，不能把剥离掉的 conductor-factorial 内容继续免费计算
4. 所有 g 个实嵌入的 |σ(Δ)|。原实零关系只作用于指定 embedding
5. 精确 determinant 尺度 M^(2h(d+5N))，以及为了分析 h→∞ 另作的 h^(2h(d+5N)) 尺度
6. L_T 的真实费用 2h log L_T，以及 factorial、行列换基内容、conductor stripping 的全部常数

第7节把这些写成同一个精确等式；第8节才比较尺度。没有先假设某个“严格负二次预算”已经存在。

## 3 在实际 A 上做 monic 平方节点换基

将 monomials t^i 换成 D_i(t)。每个 D_i 都是 monic integer polynomial，换基矩阵 C 是 integer unitriangular，故 det C=1。

于是

    A′_ij=ℳ_0[t^d D_N(t)^6 D_i(t)D_j(t)/D_J(t)]，
    A′=CAC^T， det A′=det A。                         (3.1)

对每个 entry，记 numerator

    F_ij(t)=t^dD_N(t)^6D_i(t)D_j(t)，
    C_ij=(N!)^12(i!j!)²， E=d+6N+i+j。

平方节点恒等式

    D_n(−M²x²)/(M^(2n)(n!)²)
       =binom(n−x,n)binom(n+x,n)                     (3.2)

说明 F_ij(−M²x²)/C_ij 对每个整数 x 都是整数，且因此在 Z_p 上是整数值 polynomial。这里没有把 denominator D_J 约掉；它的代价由下一节单独支付。

## 4 连续整数节点的除法引理

### 4.1 一般引理

设 W(x) 是 degree≤D 的 polynomial，W(n)∈C Z 对所有整数 n，其中 C 是正整数。令

    P_s(x)=(x-b)_s=∏_(j=0)^(s−1)(x-b-j)， b∈Z，
    Q(x)=polynomial quotient of W(x)/P_s(x)。

若 D<s，则 Q=0。若 D≥s，Newton expansion 给

    W(x)=Σ_(k=0)^D Δ^kW(b)·(x-b)_k/k!。

Δ^kW(b)∈CZ。k<s 的项只影响 remainder；k≥s 的项含整个 P_s。因此

    Q(x)=Σ_(k=s)^D [Δ^kW(b)/(s!·binom(k,s))]
                              ·binom(x-b-s,k-s)。    (4.1)

对任意 prime p，Legendre floor formula 直接给

    v_p binom(k,s)
       =Σ_(r≥1)[floor(k/p^r)−floor(s/p^r)−floor((k-s)/p^r)]
       ≤floor(log_p k)。

所以每个 binom(k,s) 都整除 L_D。由 (4.1)，

    (s!L_D/C)Q ∈ Int(Z)，                            (4.2)
    v_p Q(x)≥v_p(C)−v_p(s!)−floor(log_p D)， x∈Z_p。

这是一项对 quotient 的明确 denominator 费用，不是假设有 poles 的 rational function 自身整数值。

### 4.2 用多乘一个 x 处理缺失的零节点

将 F=F_ij 先按 D_J 做 polynomial division：

    F(t)=D_J(t)Q_ij(t)+U_ij(t)， deg U_ij<J。

令

    W(x)=xF(−M²x²)， s=2J+1， b=−J， D=2E+1。

连续节点 divisor 是

    (x+J)_(2J+1)=x∏_(k=1)^J(x²−k²)。

由于 D_J(−M²x²)=(-1)^J M^(2J)∏_(k=1)^J(x²−k²)，W 除以这个连续 divisor 的 polynomial quotient 正好是

    (-1)^J M^(2J)Q_ij(−M²x²)。                      (4.3)

乘 x 的目的，是把原 ±1,…,±J 节点补成连续的 −J,…,J；这对 d=0 也合法，未假设 numerator 在0有额外零。

由 (3.2)，W(n)∈C_ij Z。对 p∤M，(4.2)、(4.3) 给

    v_p Q_ij(−M²x²)≥v_p(C_ij)−v_p((2J+1)!)−floor(log_p(2E+1))。

因为 M 是 p-adic 单位，x↦x/M 保持 Z_p；同一界用于 Q_ij(−x²)。

### 4.3 再付一次实际导数费用

若 deg Q_ij=r=E−J≥0，则 xQ_ij(−x²) 的 degree≤2r+1。对整数值 polynomial G、degree≤D′，Newton derivative identity 给

    v_p G′(x)≥−floor(log_p D′)， x∈Z_p。

把上一段的整数值 normalization 代入 bounded-measure derivative 表示，得到

    v_𝔭 ℳ_0(Q_ij)≥v_p(C_ij)−v_p((2J+1)!)
                −floor(log_p(2E+1))−floor(log_p(2r+1))。 (4.4)

若 r<0，quotient 为0，不发生该项。这个 safe bound 在 p=2 同样有效；没有用可能更强的偶对称消去，也没有漏掉一阶损失。

## 5 剩余 simple poles 的完整费用

在 s_k=−(Mk)²，polynomial numerator 满足由 (3.2) 直接得到的

    F_ij(s_k)∈C_ij Z。

精确 residues 为 ρ_k=F_ij(s_k)/D_J′(s_k)，其中

    D_J′(s_k)=(-1)^(k−1)M^(2J−2)(J−k)!(J+k)!/(2k²)，

它整除整数 M^(2J−2)(2J)!。所以对 p∤M，

    v_p(ρ_k)≥v_p(C_ij)−v_p((2J)!)。                 (5.1)

有限 harmonic endpoints 满足

    v_𝔭(H_(Mk))≥−2 floor(log_p(MJ))。

因此 actual constant 的 pole 部分满足

    v_𝔭(−Σ_(k≤J)ρ_k H_(Mk))
       ≥v_p(C_ij)−v_p((2J)!)−2 floor(log_p(MJ))。     (5.2)

这个估计包含所有近 pole 的 residue-class 项。它没有假设它们可以作为连续 integrands 使用，也没有依赖尚未证明的 harmonic cancellation。k≤N 或 k≤max(i,j) 的精确零只会进一步改善它。

现在才把两部分相加：

    A′_ij=ℳ_0(Q_ij)−Σ_(k≤J)ρ_k H_(Mk)。             (5.3)

所有 E≤d+6N+2h−2，故 2E+1≤T，且 2r+1≤T。将 (4.4)、(5.2) 合并为统一 safe bound：

    v_𝔭(A′_ij)≥12v_p(N!)+2v_p(i!)+2v_p(j!)
                        −v_p((2J+1)!)−2 floor(log_p T)。 (5.4)

Leibniz 展开的每个 permutation 具有相同的行、列 factorial 总额。由 det A′=det A，(5.4) 直接证明开头的 (A)。这里证明的是 actual A 的充分内容证书，不把 formal X 的所有 coefficients 估计当成原目标的必要条件。

## 6 Conductor primes 的现有账

令 r_0=d+5N−h。以下界对原 A 的 entries 成立，因而也给 det 的安全界；不需要换基后逐 entry 保持相同数值。

若 M=p^a，已审 pure-conductor 界为

    v_𝔭(A_ij)≥β_p(r_0)，
    β_p(r)=min{−a+(a−1)min(0,2r+1)，−2a+1}。       (6.1)

可以取 b_p=max(0,−hβ_p(r_0))，使 v_𝔭(Δ)≥−b_p。特别 r_0≥−1 时 b_p=(2a−1)h 足够。

若 M=p^a m、m>1，已审 mixed core 令 Q′为准确 fiber sums。Q′=0 时可用

    β_p(r)=2(a−1)min(r,0)。

Q′≠0 时 m≥3，可以用

    β_p(r)=min{2ar−v_p((2J)!)-2 floor(log_p(mJ))，
                                         2(a−1)min(r,0)}。 (6.2)

同样 b_p=max(0,−hβ_p(r_0)) 是安全选择；若有已审更强的 determinant 特例，可以替换它。

当 N/h→λ>1/2、d=O(√h)、d≥0 时，fixed mixed M 的所有 conductor primes 最终有 b_p=0；pure M 的唯一 conductor prime 仍只需 b_p=O(h)。这些是现有足够的局部 bounds，不是说其实际内容恰为零或不可能更高。

## 7 精确全 place norm ledger

定义正有理数

    S=(N!)^(12h) · ∏_(i=0)^(h−1)(i!)^4
                         /[((2J+1)!)^h L_T^(2h)]，
    S_good=S / ∏_(p|M) p^(v_p(S))，
    C_cond=∏_(p|M)p^(b_p)。                           (7.1)

S 可能小于1，S_good 也不是无条件正整数。它们是 precise rational normalizations。由 (A)、(6.1)、(6.2)，

    Z=C_cond·Δ/S_good∈O_K。                          (7.2)

当 d 取已审 paid positivity 所给的充分值、并采用该稿的整体符号约定时，原反设 Ξ_q=0 在指定实 embedding 保证 Δ>0，从而 Z≠0。于是

    0≤log|Norm_(K/Q)Z|
      =Σ_σ log|σ(Δ)|−g log S_good+g log C_cond。      (7.3)

全部 σ 都要保留。这个式子列出了一份合法 norm 证书，并不说所有证明必须先得到这种形式。

为了只将尺度与真正的解析主率分开，定义

    Ā_(σ,ij)=(Mh)^(-2(d+5N−h+i+j+1)) σ(A_ij)，
    L_(σ,h)=h^(-2)log|det Ā_σ|。

行、列缩放给出精确等式

    log|σ(Δ)|=2h(d+5N)log(Mh)+h²L_(σ,h)。            (7.4)

因此 (7.3) 的右边精确等于

    h²Σ_σ L_(σ,h)
    +g[2h(d+5N)log(Mh)
        −12h log(N!)−4Σ_(i<h)log(i!)
        +h log((2J+1)!)+2h log L_T
        +Σ_(p|M)v_p(S)log p+log C_cond]。             (7.5)

最后一行的 conductor stripping 不能省略。S 中既含好的 denominator 也含未认证于 conductor primes 的 numerator 内容；已经把这些 primes 从 S_good 剥掉，就必须在对数中完整加回它们。

## 8 h² log h 抵消后仍有哪些确定项

取 N/h→λ>1/2、d=O(√h)，在需要非零性时选用已审正定化的充分常数，并记 ψ(T)=log L_T。Stirling 及整数和的积分比较给

    log S=10(N/h)h²log h
       +h²[12λ log λ−10λ−1−2(λ+1)log(2λ+2)]
       −2hψ(T)+o(h²)。                              (8.1)

其中 N/h 可在主项保留为实际比值；这样不需要假定其收敛速度。又对每个 fixed p|M，Legendre floor formula 给

    v_p(S)=10Nh/(p−1)+O_(p)(h log h)。               (8.2)

在该参数区间，log C_cond=O_M(h)。将 (8.1)、(8.2) 放入 (7.5)，除以 h²，得到

    Σ_σ L_(σ,h)
      +g[10λ log M−12λ log λ+10λ+1
          +2(λ+1)log(2λ+2)+2ψ(T)/h
          +10λΣ_(p|M)log p/(p−1)]+o(1)。             (8.3)

这里没有把 ψ(T) 擅自换成未声明的渐近值。它是准确可计算的 elementary arithmetic term；T/h 趋于 max{M(λ+1),12λ+4}，故其费用明确依赖 M。即便采用更锋利的已知 lcm 估计，也须写清所用界，而不能忽略这项。

式 (8.3) 只说明 h²log h 已匹配。它没有给 Σ_σ L_(σ,h) 的足够负上界，更不证明整体为负。N/h 的充分选参同时进入每一个确定常数和未知解析项，不能把 conductor-prime 简化视为免费。

## 9 全部实嵌入的解析项为何仍须单独研究

对每个 σ，先定义新的实数

    Ξ_σ^an=Σ_(k≥1)σ(c(k))/k²。

这只是把代数系数逐项作用后定义的 absolutely convergent series；并不是把未知真实 period 当作 K 元素后应用 σ。只有指定 embedding 的 Ξ_id^an 是原反设中的 Ξ_q。

相应有限 Fourier weight 记为 w_σ，ρ_σ(t)=w_σ(√t)/(2√t)。已审实积分给

    σ(A_ij)=∫_0^∞ t^(d+i+j)D_N(t)^6/D_J(t)·ρ_σ(t)dt
                        −Ξ_σ^an B_ij。              (9.1)

这里 B 是同一 rational integer matrix。令 E_h=D_J/D_N，s_k=−(Mk)²，则

    B_ij=Σ_(k=N+1)^J s_k^(i+j)β_k，
    β_k=s_k^dD_N(s_k)^5/E_h′(s_k)，
    det B=(-1)^(h(h−1)/2)∏_(k=N+1)^J s_k^dD_N(s_k)^5≠0。 (9.2)

因此其它 embeddings 的 period correction 是 full-rank，不是旧 compact endpoint 家族的 rank-one atom。不能从 Ξ_id^an=0 推出其它 Ξ_σ^an=0，也不能丢掉 (9.2) 的负实节点部分。

精确地，σ(A) 是 signed measure

    dμ_(σ,h)(t)=1_(t≥0)t^dD_N(t)^6/D_J(t)·ρ_σ(t)dt
                       −Ξ_σ^anΣ_(k=N+1)^J β_k δ_(s_k)

的 h 阶 moment matrix。它的 total variation 给合法的 Heine 上界

    |σ(Δ)|≤(1/h!)∫∏_(i<j)(t_i−t_j)²
                                d|μ_(σ,h)|(t_1)…d|μ_(σ,h)|(t_h)。 (9.3)

所有 moments 都有限；连续部分指数衰减，离散部分有限。原 paid positivity 证明在指定 embedding、反设 Ξ_q=0 时保证非零，但没有自动评估 (9.3) 经 (7.4) normalization 后的 h² 主率。

所以当前仍须实际建立全体 L_(σ,h) 的上界，并和 (7.5) 或 (8.3) 的全部确定项比较。可能需要改进 good-prime lcm 损失、优化 N/h、或利用更精确的解析混合节点结构；这些都不能被一句“还差 good-prime 内容”覆盖。

## 10 近 pole 与远 pole 的边界和后续精化接口

本稿没有声称 good-prime poles 可去。实际做法是：

- 对连续整数节点做精确 Newton division，得到合法 polynomial quotient，并付 (2J+1)!·L_D 的损失
- 对真正残留的 poles 逐项付 derivative denominator 与 H_(Mk) 的费用
- 在同一个实际 A 的 monic 行列换基上汇总 factorial 内容

这种处理不需要给每个 near-pole residue class 建立未认证的积分。它也没有利用近、远类之间可能更好的相消，所以 (A) 只是一份安全界。若继续细分 p-adic near/far classes，任何改善应直接落在 (4.4) 或 (5.2) 的已支付费用上，并保留一个对实际 A 的完整等式。

## 11 原创精确 QA

同目录 `check_actual_square_basis_content.py` 仅使用 Python 标准库、Fraction 和 Q(√3) 的显式算术。它分别计算 actual polynomial quotient、finite harmonic residue tail、换基前后的 determinants、conductor stripping 后的全局整性；不是只检查猜测的渐近。

覆盖 M=3、4、6、12，包括 p=2 的 good-prime 情形、d=0、N=0、zero polynomial quotient、非平凡 quadratic coefficients。Newton quotient identity 另由 finite differences 重建，并在独立节点上 exact 比较。

有限 QA 通过不替代正文的全参数证明。准确 counts 和 binding hashes 见 `exact-checks.json` 与 `PROVENANCE.json`。
