# Bezout scattering 与付费内部核心归约的独立审读

2026-10-01。结论：**绑定源稿按其明示数学范围通过，无须修改主证明。** B⁻¹ 的完整 Bezout identity、Newton 正 coefficient 结构、inverse denominator 与 Mh 费用、真实最大点处的 Jensen 改进、λ≥5/4 的节点主导，以及至多 floor(h/12) 维的 exact Schur core 均成立。

两条边界必须继续保留：entrywise 非负绝不等于 PSD；已知 Schur correction 的 operator upper bound 不足以控制所需的更细谱隙，不能据此删去 correction。这里说的是**现有控制精度不足**，并没有证明实际 correction 必然比真实谱隙大。原稿后文的明确上界表述与最终结论符合这一限定。

## 1 绑定输入和独立实现

被审正文：

`../lobachevsky-inner-node-scattering/BEZOUT_SCATTERING_AND_PAID_INNER_NODE_REDUCTION_ZH.md`

16113 bytes，SHA256：

`240152c0411140ffc164ca3db07e7f4c817b2e512cd3831efdf7de18e7d45b5c`

来源 manifest SHA256：

`77fa13f2668737c19a6b7f2fff6cb0ac99e9aacebb0166743cc92b15d8e177fa`

作者 QA 脚本 SHA256：

`41e3fc4cb14874f7692503e73fbf4c260f838b10875b5521155ffb9075f5d65c`

作者冻结结果 SHA256：

`099bc1de60517b9738485278086018a7092a4d66720a3d18f89210a785dbcb54`

本次全文审查，并复核其引用的修订后 dominance 版本7394854e…，没有重新启用旧稿未经证明的精确指数等式。独立脚本使用 extended Euclidean modular inversion、完整 bivariate coefficient identity、Newton 重建及 exact h/12 Schur blocks，不导入作者实现，不近似真实 period 或浮点 eigenvalues。

输入与输出全部 byte/hash 见回执。没有远端写入，没有改动源稿或冻结输入。

## 2 Modular inverse 与 Bezout 符号

固定原 M,N,h,d，令 E(t)=∏(t−s_k)、P=t^dD_N^5。P 与 E 的零点严格分离，所以 gcd(P,E)=1，存在唯一 degree<h 的 U∈Q[t]，满足 PU≡1 mod E。

在每个 node 上 U(s_k)=1/P(s_k)。Lagrange interpolation 给

    U(t)=∑_k E(t)/[(t−s_k)P(s_k)E′(s_k)]。

设 l_k(t)=E(t)/[(t−s_k)E′(s_k)]。由 V^−1v(t)=(l_k(t))_k，

    v(t)^TB⁻¹v(u)
      =∑_k l_k(t)l_k(u)/β_k
      =∑_k E(t)E(u)/[(t−s_k)(u−s_k)P(s_k)E′(s_k)]。

而

    [1/(t−s_k)−1/(u−s_k)]/(u−t)
       =1/[(t−s_k)(u−s_k)]。

因此 kernel 的正确方向是

    K_B(t,u)=[E(u)U(t)−E(t)U(u)]/(u−t)。             (R1)

source 的符号正确。h=1 时它返回1/P(s_1)，也与 B⁻¹吻合。

分子在 u=t 时为0，且 E 的 degree=h、U 的 degree<h；分别除以 u−t 后，两个变量的 degree 均≤h−1。对角极限为

    K_B(t,t)=E′(t)U(t)−E(t)U′(t)，

不存在残留 pole。独立 QA 比较完整 bivariate coefficient arrays，而不是只在几个非对角点作函数值测试。

## 3 Scattering operator 与逆矩阵费用

若 f(u)=v(u)^Ta，则

    ∫K_B(t,u)f(u)dω_σ(u)
      =v(t)^TB⁻¹[∫v(u)v(u)^Tdω_σ(u)]a
      =v(t)^TB⁻¹G_σa。

所以在 monomial coefficient basis 中确为 B⁻¹G_σ，不是 GB⁻¹；全部 integrals 由既有 exponential tail 绝对收敛。因此

    detσ(A)=detB·det(B⁻¹G_σ−Ξ_σ^anI)。              (R2)

Ξ_σ^an 始终是由 transported coefficients 重新定义的实 scalar，未被当作 K 元素施加 σ。

原 B_ij 是 integer monic-denominator rational function 的 t⁻¹ Laurent coefficient，所以 B∈Mat_h(Z)。Vandermonde 分解进一步给

    detB=(−1)^(h(h−1)/2)∏_kP(s_k)≠0。

在 (R1) 中取 t^(h−1) coefficient：分子最高 t^h 项为−U(u)，分母最高 t 项为−t，所以 coefficient 正好是 U(u)。因此 U coefficient vector 为 B⁻¹ 最后一行，而 adjugate identity 给

    (detB)U∈Z[t]，(detB)K_B∈Z[t,u]。                (R3)

这是合法的充分 inverse clearing。它不证明 actual A(0) 获得新内容，也不允许从 (R2) 中免费删除 detB。

## 4 Mh normalization 的精确匹配

本稿 c=(Mh)²，令 m=d+5N。原已固定 B̄ entries 为

    B̄_ij=c^−(m−h+1+i+j)B_ij。

若 T=diag(c^−i)，则 B̄=c^−(m−h+1)TBT。因此

    B̄⁻¹=c^(m−h+1)T^−1B⁻¹T^−1，
    K_(B̄)(t,u)=c^(m−h+1)K_B(ct,cu)。               (R4)

同时 P̄=c^−mP(ct)、Ē=c^−hE(ct)、Ū=c^mU(ct)，所以 P̄Ū≡1 mod Ē 且 degree Ū<h。把它们直接代入 (R1)，得到同一缩放式。

detB̄=c^−hm detB，与 actual determinant 的既有 c^(hm) 尺度一致。原始整性结论 (R3) 属于未缩放 B；normalized coefficients 的 c 次幂不能自动继续当作整数单位。本稿将该尺度列明，未作此误用。

## 5 Newton 结构只给 entrywise 符号

令 z_k=−s_k>(MN)²、ε_P=(−1)^(d+N)。有

    1/P(−z)=ε_P f(z)，
    f(z)=z^−d∏_(l≤N)(z−(Ml)²)^−5。

在所有 poles 右侧，每个 reciprocal-power factor 的 derivatives 符号交替。Leibniz 展开的同阶项都具有同一符号，因此非恒定 f 满足 (−1)^mf^(m)(z)>0。唯一恒定情形是 N=d=0，此时 f=1。

Newton divided differences 与 mean-value theorem 给

    a_m=(−1)^mf[z_(N+1),…,z_(N+m+1)]>0

在非恒定情形成立；恒定情形为 a_0=1，其余0。把 z=−t 代入 Newton interpolation，product 的 (−1)^m 与 divided difference 的符号抵消，得到

    ε_PU(t)=∑_(m<h)a_mE_m(t)，
    E_m(t)=∏_(r≤m)(t+z_(N+r))。                    (R5)

将 E=E_mF_m 代入 Bezout formula，便得到 source (3.2)。E_m(t)、E_m(u) 的 coefficients 为正；F_m degree≥1 且 coefficients 为正，其 divided difference 的 bivariate coefficients 非负。所以 ε_PB⁻¹ 逐项非负。

非恒定时，m=h−1 项中的 F_m 为一次 polynomial，其 divided difference 为1。a_(h−1)E_(h−1)(t)E_(h−1)(u) 已在所有0≤i,j<h位置给出严格正 coefficient，所以 corrected inverse 的每个 entry 都严格正。

这不改变惯性。例如 P=1、h=2 时

    B⁻¹=[[a+b,1],[1,0]]，a,b>0，
    detB⁻¹=−1。

它具有正负 eigenvalues。源稿没有从 entrywise positivity 推出 PSD，也没有让原 signed ω_σ 变成正测度。独立 QA 验证了负 quadratic-form 向量作为明确反例。

## 6 真实最大点处的 Jensen 改进

沿用 K_λ(x)=4I_λ(x)+I_(λ+1)(x)，其二阶 x 导数严格负。a=1 的目标 K_λ(x)−2πx 在0的右 derivative 为3π>0，在无穷远趋于−∞，所以唯一 maximum x_*>0 由 source 的 arctan equation 确定。

因为 arctan((λ+1)/x_*)>arctan(λ/x_*)，

    2π>10 arctan(λ/x_*)，
    x_*>λcot(π/5)>4λ/3。

最后的 cot bound 来自 sin²(π/5)=(5−√5)/8<9/25，等价于 √5>53/25；(53/25)²<5 是精确有理证书。

对 L>0，

    ∂²I_L(x)/∂L²=2L/(x²+L²)≤1/x。

在 x=x_* 处，以 weights 4、1 围绕 b=λ+1/5 作 Taylor comparison。加权 variance 为4/5，余项为 variance·(1/x_*)/2=2/(5x_*)<3/(10λ)。因此

    K_λ(x_*)<5I_b(x_*)+3/(10λ)。

再对5I_b(x)−2πx取 supremum，给 Γ_(λ,1)≤D_*(λ)。这一步只在真实 maximum 使用更小的 remainder；没有把3/(10λ)冒充所有 x 的 uniform Jensen bound。source 保持了该区别。

## 7 两个新数值门槛的有理证明

令 t=1/λ∈[0,2]。直接求导得到

    D_*′=−10log(2sin(π/5))+10log(1+t/5)
                                  −2log(1+t/2)−3t²/10。

用已审 sin(π/5)>7/12，strict midpoint integral 给 log(7/6)>2/13。又

    log(1+y)≤y−y²/2+y³/3，
    log(1+y)≥y−y²/2，y≥0

在所需区间有效。合并 coefficients 后准确得到

    D_*′<−20/13+t−t²/4+(2/75)t³。

末尾 cubic 在[0,2]的 derivative 为1−t/2+(2/25)t²>0，因此其最大值为91/75。这给 D_*′<−317/975<0。source 的各系数和严格号正确。

### 7.1 所有 λ≥1/2 的上率小于1/2

端点 λ=1/2 的表达式简化为

    D_*(1/2)<7log(6/5)+3/5−2log2。

三阶 log upper polynomial 给 log(6/5)≤137/750；2atanh(1/3) 的前两项给 log2>56/81。因此

    D_*(1/2)<10043/20250<1/2。

再用 D_* 递减与 Γ 对 a 单调不增，得到 Γ_(λ,a)<1/2，适用于 λ≥1/2、a≥1。这只是 upper exponent，不是 actual growth rate。

### 7.2 λ≥5/4 的严格负 exponent

在 λ=5/4，展开 W_min 并乘2后，常数项为12/25，其余为

    29log((29/20)/sin(π/5))−20log(5/2)−7log(7/2)。

sin(π/5)>7/12 给(29/20)/sin(π/5)<87/35。midpoint bound log(5/3)>1/2>12/25，因此 e^(12/25)<5/3。最终 exact ratio 为

    (5/3)(87/35)^29/[(5/2)^20(7/2)^7]
      =7884006145722225659786915980287032625080636515894346994419761152
       /9420840448582813564041143840203318404746823944151401519775390625
      <1。

故 D_*(5/4)<0，结合单调性证明全部 λ≥5/4、全部 a≥1 的 negative relative-Gram exponent。fixed λ=5/4 若由 λ_h 从下方趋近，使用已审 exponent 连续性即可，不要求每个 finite h 均满足 λ_h≥5/4。

由既有 signed dominance，固定非零 ξ 的 threshold 仍依赖 δ_h<|ξ|/2；零 ξ 的 positivity 分支仍须共同 paid d=O(√h)。这些条件没有因改进 λ threshold 而消失。

## 8 外节点 potential gap 与真正的 floor 划分

设 θ=1/12，λ≥1/2，0<r<θ。因为2λ+r≥1、(2λ+1+r)/(1−r)≥2，

    W_λ′(λ+r)≥4log(1/r)+log2。

积分得到

    W_λ(λ+θ)−W_min(λ)
      ≥4θ(1−logθ)+θlog2
       =1/3+(1/3)log3+(3/4)log2>7/6。

严格号只使用 log3>1、log2>2/3，均由 strict midpoint integral 得到。

I_h 有 n_h=floor(h/12) 个 nodes。最早的外 node 满足

    (k−N)/h≥(floor(h/12)+1)/h>1/12。

因此在 finite h 层面已确实位于 potential gap 右侧，不能把 floor 简单替换成 h/12 后忽略最靠近边界的 node。source 的处理正确。

沿用已付 h^19、O(√h) 与 endpoint costs 的 diagonal estimate，inner trace rate≤1/2，outer trace rate≤1/2−7/6=−2/3。对 signed cross entries，absolute-measure Cauchy–Schwarz 给

    |R_ij|²≤(R_abs)_ii(R_abs)_jj。

先对 i∈I、j∈O 求和控制 Frobenius norm，再用 operator norm≤Frobenius norm，得到

    ||R_IO||²≤tr(R_abs,II)tr(R_abs,OO)。

所以其 upper rate 为−1/12。这里不需要把 signed R 当作 PSD，也没有遗漏交叉 block 的维数因素；它们已包含在两个 trace 中。

## 9 Signed Schur core 与不能删除的 correction

固定 ξ≠0。outer norm 指数小，故 A_O=R_OO−ξS_O 最终可逆，inverse norm≤2/|ξ|。由 cross bound，

    Q_h=R_IO A_O⁻¹R_OI，
    ||Q_h||=O(e^−ch)，对每个0<c<1/6。

没有声称端点 c=1/6 的 O bound 或精确指数极限。完整 identity 为

    det(R−ξS)=detA_O·det(R_II−ξS_I−Q_h)。            (R6)

outer determinant 的 relative error 原先为 O(h||R_OO||/|ξ|)；将 polynomial h 吸收到任意较小 exponential rate，得到 source 对 c′<2/3 的写法，正确。

已知 Q_h upper bound 的控制精度比目标 e^−Ch 弱，不能保证它小于目标 gap。也不能从这个 upper bound 反推实际 Q_h 必然很大；它可能更小甚至精确消失。source 的谨慎结论是必须保留它，除非有额外证明。

### 9.1 一个精确的不可删除反例

令 e>0、ξ=1、S=diag(1,−1)，取 positive matrix

    R=[[1+e²/(1+e²),e],[e,e²]]。

它的 determinant 为 e^4/(1+e²)>0。outer block 为1+e²，naive inner block 为 e²/(1+e²)，correction 也恰为 e²/(1+e²)。所以 exact core 为0，而删除 correction 会得到非零 core。

反过来，R=[[1,e],[e,2e²]] 也 positive；其 naive core 为0，而 exact core 为−e²/(1+2e²)≠0。两例都允许 e 任意小。

独立 QA 将这些2×2机制嵌入 h=12、inner dimension=1 的 exact 分块，附加未耦合 positive outer diagonals。它们不是原 actual family 的实例，但精确说明 operator-smallness 本身不能保证相对 determinant 或 singularity 不变。

ξ=0 时不使用上述 inverse argument；在共同 paid positivity 下，该 embedding 已无 continuous/discrete cancellation。h<12 时 inner core 为空，empty determinant=1，同样须单独解释而非创建虚假 eigenvalue。

## 10 Positive envelope core 与 paid metric

共同 positivity 给 R_P=ε_σR>0，η=ε_σξ、a=|η|。正 envelope 是 E_rel=R_P+aI。其 exact Schur core满足

    E_core=R_P,II+aI−R_P,IO(R_P,OO+aI)⁻¹R_P,OI≥aI。

例如对任意 inner vector x，Schur variational identity 给

    x^TE_corex=min_y (x,y)^T(R_P+aI)(x,y)≥a||x||²。

因此无需已知 R_P 的最小 eigenvalue。这项 margin 正是把 operator correction 转成 relative core norm bound 的付费保护。

actual 与 envelope 的 Schur identities 相除，给 source (6.4)。注意 actual core 在这一式中采用 ε_σ oriented version；它与前节未定向 core 只差同一 ε_σ，absolute determinant 不变。

设 A_base=R_P,II−ηS_I、E_base=R_P,II+aI，则 ±A_base≤E_base。actual correction Q_A 与 envelope correction Q_E 的 norms 均为 O(e^−ch)，c<1/6。由于 E_core=E_base−Q_E≥aI，

    ±E_core^−1/2A_coreE_core^−1/2
       ≤[1+(||Q_A||+||Q_E||)/a]I。

所以 K_core symmetric，且 ||K_core||≤1+O(e^−ch)。这个论证没有假定每个 |κ|≤1 精确成立，也没有提供 κ 的有效零点分离。unknown nonzero a 仍留在常数中，未获得统一有效 period lower bound。

outer absolute ratio的 log=o(1)，而 core ratio为|detK_core|。因此需要研究的仍是完整 core 的真实小 eigenvalues，不能只研究 R_II−ξS_I。

## 11 返回 actual algebraic Loewner core

先由 C 把 actual matrix 变为 H，再以相对 I,O partition 为 block diagonal 的 D^−1/2 作 relative congruence。其 Schur complement同样按 inner D congruence 变换。因此不含 periods 的 actual matrix满足

    H_core=H_II−H_IOH_OO⁻¹H_OI∈Mat_(n_h)(K)，
    Δ=detH_OO·detH_core/W²。

在原指定 Ξ_id^an=0 与共同 paid positivity 下，id(H) 为定号矩阵；全部 principal blocks 非奇异。因此 detH_OO∈K 非零，在每个 σ 下也非零。detΔ 同理非零，故最终预算中 core eigenvalues 可取有限 log。

若没有这些假设，就必须先确认 H_OO 可逆；对 ξ≠0 的 fixed embedding，outer dominance 只给最终可逆，不授权任意 finite-h 除法。若 exact core singular，则 determinant identity仍成立，但不能将 log|κ| 当作有限数。source 区分了这些分支。

此前已审 block generator update 适用于此 H_core，仍给 rank≤2 displacement。维数变为 floor(h/12)，不意味着矩阵 rank 为2。finite-place identity完整保留

    v_𝔭(Δ)=v_𝔭(detH_OO)+v_𝔭(detH_core)−2v_𝔭(W)。

outer determinant 与 Vandermonde 都不能免费删除；尚无新 uniform pivot-content theorem。

## 12 h² 预算与12倍核心精度

在原指定关系下，潜在低频非指定 groups 至多 m_eff=#supp(q)−1_(q_1≠0)。其余高频 groups 已由前稿证明 cancellation=o(1)；λ≥5/4 时全部 groups 都如此。

对1/2<λ<5/4，当前 envelope/arithmetic lower budget仍为(gK+o(1))h²。若要沿同一 exact ledger取得严格负 h² upper budget，剩余 cores 的 deficit 至少要补偿该正量；实际需要超过完整 logP_h，而不仅是这个较弱 lower bound。

outer log ratios是o(1)。所有 low-frequency cores的总维数≤m_eff floor(h/12)，故当 m_eff>0且所需 aggregate deficit成立时，至少一个 factor满足

    log(1/|κ|)≥[12gK/m_eff+o(1)]h。

这就是 source (8.1)。即使某些 |κ|略大于1，最大值仍至少为平均值；更强的 paid metric bound还说明所有可能的负 deficit总量为o(1)。

κ 是此次 exact Schur core 在 E_core metric 下的 eigenvalue，不是先前半秩 factor τ=|1−λ|/(1+λ)。两者不能在未证额外 identity 时互换。m_eff=0时没有除法，全部 cancellation 已是o(1)。

这一必要尺度只属于当前 arithmetic certificate、当前 family与当前参数策略。source未证明真实 κ 发生如此强的 resonance，也未证明原 conjecture。

## 13 独立 exact QA 与结论

独立 QA 共4300项计数检查通过，包含：

- 432组 extended-Euclidean inverse、完整 Bezout bivariate coefficients 与最后一行 identity
- 432组 inverse integer denominator cost，432组正 Newton reconstruction，432组 Mh inverse/determinant scaling
- 1296个 diagonal无 pole恒等式，432组 scattering operator方向和 characteristic determinant
- 27组真实 floor(h/12) 分块，覆盖 h=1,5,11,12,13,23,24,25,36；包括 ξ=10^−12 surrogate、empty core与positive envelope margin
- 18组 paid-metric core norm inequalities，12个小 correction改变奇异性的 exact反例
- 300组 floor外节点阈值／dimension averaging检查及16项 refined exponent rational certificates

作者1265项结果逐字节复现。3份来源 manifest 的91条声明及77个唯一文件全部匹配；来源 integrity逐项核对及完整计数见 JSON回执。所有 surrogate只测试通用代数与matrix-order implications，不冒充原 periods证据。全参数 Laplace/Jensen与预算推论由上述数学证明承担。

复现：

    PYTHONDONTWRITEBYTECODE=1 python check_inner_scattering_independent.py
    PYTHONDONTWRITEBYTECODE=1 python verify_input_integrity.py

完整独立审稿、脚本、结果与 hash receipt均在本目录。审定停止点明确：source已给一个保留全部 correction和费用的较小实际核心；其需要的 arithmetic／spectral resonance仍未证明。绑定版本可通过。
