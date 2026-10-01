# 实际 relative-Gram 相变与保正的 Schur 多尺度归约

2026-10-01。新的本地原创推导，待独立审读。仍固定原整数 q、原 actual A(0) 和原指定实零关系；不假设必要的谱共振已发生，不删除 exact Schur correction。

## 0 新的全参数结构

本轮有四项明确进展：

1. 对最低 transported Fourier index 为1的 embeddings，严格证明 relative-Gram operator norm 的真实指数 Γ(λ)，而不只是一个上界。Γ 严格递减，Γ(1/2)>0、Γ(1)<0，故存在唯一 universal λ_c∈(1/2,1)
2. Γ>0 只说明全块的小 operator-norm 支配路线不能继续；它不等于实际 determinant 必发生相消，也不等于 signed scattering 谱很大
3. 证明一个 exact PSD Schur lemma：外块小即可保证更新后的 Gram 仍为正，并与旧内块按 quadratic-form 相对接近。不要求 cross block 的绝对值小
4. 因而核心可沿真实 phase front 收缩；统一安全宽度为≤floor(h/64)，并能在保留全部修正后重新使用半秩相消因子。临界点的核心比例趋零；但其细谱隙依然未被证明

结论仍只推进当前 family 和当前 arithmetic/envelope certificate，不是原 conjecture 的普遍必要条件或最终证明。

## 1 对象和已支付的输入

仍使用 E、P、B、actual A、整数 Lagrange congruence C 与

    D=diag(|P(s_k)E′(s_k)|)，
    R_(σ,h)=D^−1/2 C G_σ C^T D^−1/2，
    D^−1/2 Cσ(A)C^T D^−1/2=R_(σ,h)−Ξ_σ^an S，
    S=diag(signβ_k)，signβ_k=(−1)^(d+k+1)。

所有 (Mh) 因子、Vandermonde determinant 及 inverse denominators 已在绑定输入中明确；这里的 ratios 与原 normalization 相容。σ 只作用于代数 coefficients，Ξ_σ^an 始终是重新定义的真实实级数。

本稿使用：

- 修订后的 dominance 稿：SHA256 `7394854e98decb8ea0a9b714f3cf84d1312d232b2d9a0808e9af47cda6c99c49`
- Bezout／内部节点稿：SHA256 `240152c0411140ffc164ca3db07e7f4c817b2e512cd3831efdf7de18e7d45b5c`
- actual signed Loewner 稿：SHA256 `0c6ee0b97c139c72aede2f8a58fa32c08a3d9c3f6b196b13c31f2ce91c3a20eb`

完整路径及 hash 在 `PROVENANCE.json`。以下均保持 N/h→λ>1/2、d=O(√h)、d≥0。需要 PSD 时，取全部 conjugate orientations 的共同 paid positivity 常数，使

    P_h:=ε_σR_(σ,h)>0。

这里 P_h 是本节的 relative Gram，不是旧全局正预算的同名 scalar；全局预算下面单独写出。

## 2 低频1的真实 Laplace 指数

定义

    I_L(x)=∫_0^Llog(x²+y²)dy，
    J_L(z)=∫_0^Llog|z²−y²|dy，
    K_λ(x)=4I_λ(x)+I_(λ+1)(x)，
    W_λ(z)=4J_λ(z)+J_(λ+1)(z)，
    W_min(λ)=W_λ(λ)
      =8λlog(2λ)+(2λ+1)log(2λ+1)−10λ−2。

对 a_σ=1，令

    T(λ)=max_(x≥0){K_λ(x)−2πx}，
    Γ(λ)=T(λ)−W_min(λ)。                           (2.1)

K_λ′(0)=5π，K_λ′ 严格下降至0，所以最大点 x_*(λ)>0 唯一，并满足

    8 arctan(λ/x_*)+2 arctan((λ+1)/x_*)=2π。       (2.2)

### 2.1 下界确实作用于实际 signed Fourier 权

先前 uniform upper bound 已给

    limsup h^−1log||R_(σ,h)||≤Γ(λ)。

本节补上此前尚未证明的下界。取最靠内的 k=N+1。其 exact denominator factorial formula 给

    h^−1log γ_(h,N+1)→W_min(λ)，

因为端点层的 (k−N)/h=1/h、factorial remainder 及 d 次幂均只贡献 O(logh)+O(d)=o(h)。

原非零 finite Fourier sum 在 a_σ=1 处有非零首项；按尾部 orientation ε_σ，存在固定 c>0、Y>0，使

    ε_σw_σ(y)≥c y e^−2πy/M，y≥Y。

在 x_*(λ) 附近一个固定小区间，Mhx→∞，因此该下界一致适用。已支付的 product Riemann errors 为 O(logh)，x^(2d) 在此区间仅贡献 O(d)，故真实 signed numerator 的这个正部分具有任意接近 T(λ) 的下指数。

负部分只可能来自原物理变量 y≤Y，即 x≤Y/(Mh)。在该区间 K_(λ_h)(x)=K_(λ_h)(0)+O(1/h)，所以负贡献的上指数至多 K_λ(0)。而

    T(λ)>K_λ(0)

严格成立：目标函数在0的右导数是3π>0。故负紧区间无法抵消前述 positive saddle 的主指数。

因此

    lim h^−1log|R_(σ,h)[N+1,N+1]|=Γ(λ)，
    lim h^−1log||R_(σ,h)||=Γ(λ)。                  (2.3)

这是新证明的真实 norm 指数，仅在这里有完整上下界后才使用等号。它不同于上一稿因只有 limsup 而撤回的精确指数措辞。

更一般，若 k_h/h→z∈[λ,λ+1]，相同证明及 uniform denominator formula 给

    lim h^−1log|R_(σ,h)[k_h,k_h]|=T(λ)−W_λ(z)。    (2.4)

这是 diagonal 的真实指数，不自动决定 signed eigenvalues。

## 3 Γ 的全参数严格单调性与唯一临界值

令 r=(λ+1)/λ、v=λ²/x_*²。把 (2.2) 除以2并取 tangent，得到

    r=4(1−v)/(6v−v²−1)，
    rv²−(6r+4)v+r+4=0。

对 λ≥1/2，实际分支满足

    1/3≤v<5−2√5<3/5。

在 maximum 处用 envelope derivative，严格算得

    Γ′(λ)=log[(1+v)^6/(256v^5(3−v)²)]。           (3.1)

其内部 ratio 关于 v 的 log derivative 为

    [v²+10v−15]/[v(1+v)(3−v)]<0。

在 v=1/3，该 ratio 恰为3/4。因此

    Γ′(λ)≤log(3/4)<0，λ≥1/2。                     (3.2)

在 λ=1/2，x_*=√3/2，精确有

    Γ(1/2)=(3/2)log3−2log2=log(3√3/4)>0。          (3.3)

在 λ=1，x_*²=(4+√13)/3，故

    Γ(1)=log[(7+√13)^4(16+√13)²/(2^8·3^9)]。

使用 √13<11/3，右侧严格小于

    log[2^12·59²/3^15]
      =log[14258176/14348907]<0。                  (3.4)

所以存在唯一 universal λ_c∈(1/2,1)，使 Γ(λ_c)=0。无需浮点求根作证明。

- λ>λ_c：低频1的 relative Gram 指数小，已证 actual discrete dominance 适用
- λ=λ_c：norm 是 e^o(h) 尺度，不能据此说趋于0或有界
- 1/2<λ<λ_c：norm 真实指数增长，全块的小-norm 方法确实到达边界

**最后一项不等于 determinant 必然相消。** R>0 但 S 不定，SR 的谱与 ||R|| 可以截然不同；第9节给精确例子。本文把 λ_c 称为 relative-Gram 相变，不称为未证明的 determinant 相变。

## 4 Exact PSD Schur lemma：不要求 cross block 绝对小

设

    P=[[A,W],[W^T,C]]>0， S=diag(S_I,S_O)，S_O²=I，
    η≠0，δ=||C||<|η|/2。

外部 actual block T=C−ηS_O 可逆，||T⁻¹||≤1/(|η|−δ)。定义保留全部 correction 的 Gram

    A_eff=A−WT⁻¹W^T。                             (4.1)

PSD block Cauchy–Schwarz 给

    WW^T≤δA。

所以对每个 vector 的 quadratic form，

    −εA≤WT⁻¹W^T≤εA，ε=δ/(|η|−δ)，
    (1−ε)A≤A_eff≤(1+ε)A。                         (4.2)

特别 A_eff>0。这里 W 的绝对 norm 可以很大；相对控制来自 P>0，绝非 entrywise positivity。

于是 exact actual Schur core 仍是

    A_eff−ηS_I，                                  (4.3)

即一个真正正定 Gram 减去交替符号的 diagonal atoms。A_eff 依赖固定真实 η；不能把它当作独立于 period 的新 functional，或据此擅自获得跨 h 的闭合 recurrence。

### 4.1 正 envelope 同时跟踪

令 ε_0=δ/|η|，正 envelope 的 Schur core 为

    E_core=A+|η|I−W(C+|η|I)⁻¹W^T。

则

    (1−ε_0)A+|η|I≤E_core≤A+|η|I。

定义 A_eff 的自然正 envelope

    E_tilde=A_eff+|η|I。

由 (4.2)，

    (1−ε)E_core≤E_tilde
                ≤(1+ε)/(1−ε_0) E_core。           (4.4)

因此两个 core envelope 的 log determinants 至多相差 O(nδ/|η|)。外部 actual／envelope determinant 的 log ratio 为 O(hδ/|η|)。当 hδ→0 时，完整预算只损失 o(1)，不是未支付的 h² 误差。

## 5 统一 h/64 核心与恢复的半秩 cancellation

按原连续尾部 orientation 取 P=ε_σR_(σ,h)>0，η=ε_σΞ_σ^an。若 η=0，直接没有该组相消因子，不使用除以 |η| 的步骤。

对非零 η，取内层

    I_h={N<k≤N+floor(h/64)}， O_h=其余节点。

原 denominator potential 的导数下界给

    W_λ(λ+1/64)−W_min(λ)
      ≥1/16+(25/64)log2>31/96。                   (5.1)

另一方面，由 (3.2)–(3.3) 及 elementary log bounds，

    Γ(λ)≤Γ(1/2)
       <(3/2)(923/840)−2(56/81)
        =12043/45360。

这里 log3<923/840 由 2atanh(1/2) 的前三项及几何尾界得到，log2>56/81 用其正级数的前两项。于是

    limsup h⁻¹log||P_OO||
       ≤−κ_0，κ_0=31/96−12043/45360
                    =5209/90720>0。               (5.2)

应用第4节，exact A_eff 保持正定；它与原 P_II 相对接近，全部 correction 仍留在 A_eff 内。这里不要求 cross block 的绝对指数为负，因此比此前依赖 absolute cross 小量的 h/12 归约更强。

S_I 仍严格交替。按 η 的符号，将其中 good/bad projections 记为 Π_good、Π_bad。令

    H_eff=A_eff+|η|Π_good>0，
    C_eff=|η|H_eff⁻¹/²Π_badH_eff⁻¹/²≥0。

其正 eigenvalues ζ_j 共 r≤ceil(|I_h|/2) 个，精确有

    |det(A_eff−ηS_I)|/det(A_eff+|η|I)
       =∏_(j=1)^r |1−ζ_j|/(1+ζ_j)。               (5.3)

因此全部未排除的相消可放在至多约 h/128 个 factors 中，而不是简单把核心 dimension h/64 当成任意不定 matrix 后放弃已恢复的 positivity。

## 6 按真实 phase front 自适应缩小核心

对 Γ(λ)>0，W_λ(z) 严格递增，故存在唯一 θ(λ)>0 使

    W_λ(λ+θ(λ))=T(λ)。                            (6.1)

由 (5.1)，0<θ(λ)<1/64。若 Γ(λ)≤0，定义 θ(λ)=0。

对固定 r>0，W_λ(λ+r)−W_min(λ) 随 λ 严格增加，而 Γ 严格下降，所以 θ 在其正分支严格递减，并在 λ_c 降至0。它描述真实 diagonal 增长／衰减带，不只是为证明方便任取的 cutoff。

为避免假定 N/h 的收敛速度，有限 h 始终使用 λ_h=N/h。取 margin η_h=h⁻¹/⁴，保留满足

    W_(λ_h)(k/h)<T(λ_h)+η_h

的内部 nodes，消去其它 nodes。先前 uniform factorial/product errors 为 O(logh)，d 项为 O(√h)，故外部 block 满足

    ||P_OO||≤exp(−h³/⁴+O(√h)+O(logh))。

所以 h||P_OO||→0，并且对于每个固定非零真实 period，最终满足第4节条件。保留的 dimension n_h 满足

    n_h/h→θ(λ)。                                  (6.2)

这包括临界点：λ=λ_c 时 n_h=o(h)，不需要 λ_h 以 O(1/h) 收敛。

### 6.1 多轮消元为何仍可合法继续

每次 exact Schur update 均以 (4.2) 把新 Gram 与旧内块作双边 relative comparison。因此若下一层原有 node block 仍具有指数小 norm，它在更新后的 positive Gram 中仍小。有限多层或误差总和可控的多层操作均可继续，不丢 correction，也不恢复被否定的“免费归一化”。

这只是 fixed-h 内部的结构稳定性，不是原 family 跨 h 的 closed recurrence。代数 Loewner generators 仍按已有 exact rank-two displacement update 跟踪，所有 detH_OO、Schur denominator 和 Vandermonde 成本不变。

反过来，对任何固定 z<λ+θ(λ)，(2.4) 给真实 exponentially growing diagonal；在 relative error 趋零的这类 Schur 更新下，它仍增长。因此单靠“外部 norm 小”的保正消元，不能越过整个正增长带。这里有明确的停止边界；它不否定其它能直接处理大 block 的方法。

## 7 与原算术证书相接的精确 core 要求

仍令 m_eff=#supp(q)−1_(q_1≠0)，只计可能提供相消的非指定低频1 embeddings；其它零 period groups 还可删去，但不预设它们为零。高频和 Γ<0 的 groups 已证明 cancellation=o(1)。

正 envelope 的全局预算下界仍是

    gK(λ,M)h²+o(h²)，
    K(λ,M)=(10λ−2)logM+1+2(λ+1)log2−2logπ>0。

由 (4.4) 与外部 determinant comparison，完整 signed cancellation 总量等于新核心 factors 的

    ∑log[(1+ζ_j)/|1−ζ_j|]

加 o(1)。这一步确实保留了 actual Schur Gram，并未把修正当作小到可以删去。

因此若仍要靠当前 certificate 得到负 h² budget，统一 h/64 归约至少要求某个 factor 满足

    |1−ζ_j|/(1+ζ_j)
       ≤exp{−[128gK(λ,M)/m_eff+o(1)]h}，           (7.1)

当 m_eff>0。自适应 phase-front core 若 θ(λ)>0，则对应更准确的要求是

    ≤exp{−[2gK(λ,M)/(m_effθ(λ))+o(1)]h}。          (7.2)

当 θ(λ)=0 但尚无严格负 Γ（临界点），active factors 为 o(h) 个，所需最小 relative gap 至少是 exp(−ω(h)) 尺度。没有 N/h 收敛速度时，不把它擅自细化成特定 h 的幂次。

若 m_eff=0 或没有 active factors，则不使用除法公式；相消总量为 o(1)。这些都是这份特定 signed/arithmetic 框架的必要输入，不是本稿证明已存在如此强的共振。

## 8 相对 Schur 小误差仍不能决定真实 gap

一个完全精确的2×2例说明新的 PSD lemma 没有自动解决 (7.1)。取 0<δ<1/2，c=√δ/2，q=δ/[4(1+δ)]，任意 τ≥0，

    P=[[1+q+τ,c],[c,δ]]>0， S=diag(1,−1)，η=1。

外部 block 的 norm 为δ，满足第4节。actual Schur core 精确等于

    (q+τ)−c²/(1+δ)=τ。

它可以是0，也可以是任意小的正数；若删除 correction，则错误地得到 q+τ。取 δ=2⁻²h、τ=2⁻ʰ²，全部数据都可取有理数，而所需微小 gap 完全依赖被保留的 correction。

这个例子只说明 PSD、交替 S、algebraicity 及 relative Schur 小误差本身不足以给 uniform gap。它不是原 cyclotomic q 的 counterexample，也没有假装保留原 finite Fourier／periodic moment identities。下一步必须真正使用这些特有数据。

## 9 Norm 增长与 signed scattering 谱的区别

为避免将 Γ>0 误读成 determinant 结论，取 L→∞、ε=L⁻²，

    P=[[L+ε,L],[L,L+ε]]>0，S=diag(1,−1)。

则 ||P||∼2L，但

    (SP)²=ε(2L+ε)I→0。

所以 signed scattering 的 eigenvalues 反而趋于0，det(I−SP)→1。此例同样只是矩阵层面的警示，未被当作原 family 的例子。

因此本稿的真实 phase theorem 严格指 relative-Gram norm／diagonal 的相变；它给出可安全消去的 region 和该小-norm 方法的停止面，不能替代尚缺的 actual determinant cancellation analysis。

## 10 原创 exact QA 与停止点

`check_phase_and_positive_schur_exact.py` 只使用 Fraction 标准库，核验 exact phase-derivative algebra、端点及 core-width 有理证书、PSD Schur 双边矩阵序、core-envelope 比较、完整 determinant factorization，以及两组精确边界例。

有限 QA 不承担一般定理。真正的新论证是原 finite Fourier 权的 Laplace 下界、第4节的全参数 PSD Schur lemma，以及按真实 phase front 的保正归约。

原猜想仍未解决。当前剩余点已明确：在 1/2<λ≤λ_c 的低频内带，对带有全部 exact Schur correction 的代数 Loewner core，证明或排除 (7.1)／(7.2) 需要的谱共振。只继续改善正权 bounds、重复 rank2 标签、或把小 correction 删去，均没有完成这项任务。
