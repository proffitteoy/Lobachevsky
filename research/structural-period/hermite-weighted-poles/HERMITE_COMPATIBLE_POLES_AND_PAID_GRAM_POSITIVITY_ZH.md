# 奇周期 L₂ 的 Hermite-compatible 平方极点泛函与付费增长次数正定化

2026-10-01。新的局部推导，待独立审读。保留原有理方向 q 的单一目标 Ξ_q；不修改旧 τ，不声称得到净算术预算或原猜想证明。

## 0. 本次得到什么

1. 明确构造不同于旧 Bernoulli extension 的平方极点泛函，其所有多项式矩及极点值都在 K[X] 中，真实 X=Ξ_q 时有同一个半直线 Cauchy/Hermite 积分实现
2. t² 乘子给出 j⁴(X−H_j) 加明确代数 correction，是真实积分恒等式，不是把 Fauzan 的 pole assignment 形式替换后假定兼容
3. 一般 q 的权仍有符号；M=12、q=(1,−2) 的新权在 0 附近为负，不能免费宣称正测度
4. 但将输入次数增加 d=ceil(K_(M,q)√h)，可以为每个 h 得到严格正定的 h×h 有理 Gram。证明是统一的两区间多项式比较，此增长次数的费用不隐藏
5. 对 J=N+h，剩余简单极点恰有 h 个，period coefficient 矩阵满秩，行列式在 X 中次数恰 h。它不再是先前 compact 端点原子的秩一情形

尚未得到同一行列式的有效归一化、全素数正内容、其它嵌入的足够精细界或严格负净预算。高秩、签名权定位和 CT 容量在既有 full-grid 工作中已有背景；本次只记录下述不同输入的精确接口。

## 1. 固定对象与与既有工作的区别

M≥3，I 为原 primitive 上半圆指标，q∈Z^I 非零，θ_a=2πa/M，K=Q(ζ_M+ζ_M⁻¹)。写

    c(k)=Σ_a q_a sin(kθ_a)/sin θ_1，
    Ξ_q=Σ_(k≥1)c(k)/k²， H_j(q)=Σ_(k=1)^j c(k)/k²。

旧 polynomial moments 记为

    μ_e=−M^e/(e+1)Σ_(r=1)^M c(r)B_(e+1)(r/M)。

已经审读的 μ_(odd)=0 与偶矩公式在此只作为明确代数数据使用。以下新泛函记为 ℳ_X，不把它写成旧 τ 的免费延拓。

已定向对照 Fauzan 迁移稿、旧 periodic-functional 稿、移动极点稿及其端点审读，以及 BROWN_ACTUAL_TOP_RANK_HANKEL、BROWN_CT_FULL_NORM_AND_CONTENT、BROWN_CT_FIBER_GRID_LOCALIZATION。后面三份处理不同的二变量 full-grid/R,V 矩阵。本稿没有把一般 Vandermonde 满秩或付费 signed localization 声称为首次出现。

## 2. 正确的半直线核

对 y>0 定义

    H_q(y)=Σ_a q_a sinh((π−θ_a)y)/sinh(πy)，
    w_q(y)=−y H_q′(y)/sin θ_1。                       (1)

H_q 在 y=0 偶解析，w_q(y)=O(y²)；在无穷远指数衰减，所以一切固定次数多项式矩绝对可积。w_q 可以有符号。

### 2.1 Fourier/Green 恒等式

对固定 y>0，函数 sinh((π−θ)y)/sinh(πy) 在 0<θ<2π 的正弦 Fourier 系数为 2k/[π(k²+y²)]。这可直接把 θ 方向二阶微分方程与 sin(kθ) 分部积分两次得到：端点值为 1、−1，边界贡献为 2k。

故在内部 θ 处，按普通 Fourier 收敛，并在 y 紧集上作可验证的逐项微分，得到

    H_q(y)=(2 sin θ_1/π)Σ_(k≥1) k c(k)/(k²+y²)，
    w_q(y)=(4y²/π)Σ_(k≥1) k c(k)/(k²+y²)²。          (2)

第二个级数局部绝对一致收敛。第一个条件收敛级数的微分可以先用周期零均值的 Dirichlet 界保证局部一致收敛，再使用第二个绝对收敛导数级数；没有对发散和直接求导。

对 j≥0 的初等积分为

    ∫_0^∞ y²/[(y²+j²)(y²+k²)²]dy = π/[4k(k+j)²]。  (3)

j>0 可从 ∫y²/[(y²+j²)(y²+k²)]dy=π/[2(j+k)] 对 k 求导；j=0 可直接积分或取极限。

由 (2)–(3)，绝对值积分后的级数由 Σ|c(k)|/(k+j)² 控制，故 Fubini 合法，并得

    ∫_0^∞ w_q(y)/(y²+j²)dy = Σ_(k≥1)c(k)/(k+j)²。    (4)

特别 j 为 M 的非负整数倍时，周期性给

    ∫ w_q(y)/(y²+j²)dy = Ξ_q−H_j(q)。               (5)

### 2.2 多项式矩也必须匹配

定义

    m_e=(2e+1)(−1)^e μ_(2e)∈K， e≥0。               (6)

则精确有 m_e=∫_0^∞y^(2e)w_q(y)dy。

证明：对 (1) 分部积分，所得积分为 (2e+1)/sin θ_1 ·∫y^(2e)H_q(y)dy。令 λ=2π/M，v(k) 为 q 在 ±a 处取 ±q_a 的 M 周期序列，则 H_q(y)=Σv(k)e^(−λky)。e≥1 时可绝对逐项积分，得到

    (2e+1)! λ^(−2e−1)/sin θ_1 ·Σv(k)/k^(2e+1)，

恰等于 (6) 的偶 Bernoulli/Fourier 公式。e=0 时使用周期 Dirichlet 收敛及 B_1 的内部点正弦 Fourier 公式，得到相同结论；c(0)=0，故未使用端点 B_1 跳跃值。

## 3. 真正不同的一变量泛函及 j⁴ 极点公式

令定义域为 K[t] 与位于 t=−j²、j∈M·Z_(≥0) 的有限简单 principal parts 的直和。按唯一 polynomial division/partial fractions 定义

    ℳ_X(t^e)=m_e，
    ℳ_X(1/(t+j²))=X−H_j(q)。                         (7)

由 (5)–(6)，对定义域中每个 R，

    ℳ_(Ξ_q)(R)=∫_0^∞R(y²)w_q(y)dy。                (8)

若包含 j=0，其极点积分在 0 仍收敛，因为 w_q(y)=O(y²)。后面的增长族只用 j≥M>0。

对 d≥0，令 ℳ_X^[d](R)=ℳ_X(t^d R)。实际 polynomial quotient 给

    ℳ_X^[d](1/(t+j²))
      =Σ_(e=0)^(d−1)(−j²)^(d−1−e)m_e
         +(−j²)^d[X−H_j(q)]。                       (9)

特别 d=2 时恰为

    j⁴[X−H_j(q)]+m_1−j²m_0。                       (10)

这保留原 Ξ_q，并带有已经匹配真实积分的显式代数 corrections。

限制 j∈MZ 是实质条件。一般整数 j 的 (4) 返回的是移位 c 的 tail，不能未经证明标成同一个 X。这里没有继承旧 τ 的单位平移公式，也没有继承 Fauzan 的全部局部算术估计。

## 4. 权有符号，但负部分可严格局限在固定紧集

取最小活跃 a_0。原齐次零关系在 q 改成 −q 后不变，所以可先令 q_(a_0)>0。置 u=e^(−λy)，

    N_q(u)=Σ_aq_a(u^a−u^(M−a))，
    H_q(y)=N_q(u)/(1−u^M)，
    F_q(u)=uN_q′(u)(1−u^M)+M u^M N_q(u)。            (11)

于是

    w_q(y)=λy F_q(u)/[sin θ_1(1−u^M)²]。            (12)

F_q 的最低非零项为 b_0u^(a_0)，b_0=a_0q_(a_0)>0。令 T 为其余系数绝对值之和，取明确有理数

    r=min(1/2,b_0/[2 max(T,1)])。

对 0<u≤r，F_q(u)≥(b_0/2)u^(a_0)。故 y≥Y=λ⁻¹log(1/r) 时 w_q(y)>0。其全部负部分局限在 0≤t=y²≤Y²。

以 ρ_q(t)=w_q(√t)/(2√t) 表示 t 上密度。选固定 A>max(Y²,0)，B>A，C>B。则 [B,C] 上

    ρ_q(t)≥δ:=λb_0 exp(−λa_0√C)/(4 sin θ_1)>0。    (13)

还可用单角权的正性给一个全局总变差上界

    ∫|w_q(y)|dy≤W_q:=Σ_a |q_a|cot(θ_a/2)/(2sin θ_1)。 (14)

单角正性由 x coth x 严格递增得到：sinh((π−θ)y)/sinh πy 严格递减。其总质量等于该角的 m_0。

**不可省略的反例。** M=12、q=(1,−2) 时，令 x=πy/6，有

    H_q(y)=[sinh(5x)−2sinh x]/sinh(6x)
           =1/2+(5/12)x²+O(x⁴)，
    w_q(y)=−5π²y²/108+O(y⁴)<0

对充分小 y>0 成立；远处则为正。下节仅证明有限 Gram 正定，不改称 (12) 为正测度。

## 5. 付费次数 d=O_(M,q)(√h) 使整块 Gram 正定

定义整数 monic 多项式

    D_j(t)=∏_(k=1)^j(t+(Mk)²)， D_0=1。

给定 h≥1、N≥0、J=N+h，使用

    R_(ij)(t)=t^(d+i+j)D_N(t)^6/D_J(t)， 0≤i,j<h，
    G_(h,N,d)(X)=(ℳ_X(R_(ij)))。                    (15)

### 5.1 统一于 N,J 的紧集比较

令 a_(N,J)(t)=D_N(t)^6/D_J(t)，把它除以正有理常数 a_(N,J)(0)，得到 f_(N,J)(t)。取 S=2/M²≥Σ_(k≥1)1/(Mk)²。对 0≤t≤C，逐因子 log(1+x)≤x 给

    exp(−CS)≤f_(N,J)(t)≤exp(6CS)。                 (16)

界与 N,J 无关。这个除法只用于符号证明；原矩阵及后续算术仍保留实际 a_(N,J)(0)，并未免费归一化行列式。

### 5.2 明确的多项式两区间界

令 L=C−B，R=2+4B/L。对任何 deg P<h，shifted Legendre 正交展开与 Cauchy–Schwarz 给

    sup_[0,A]|P|²≤[h²R^(2h−2)/L]∫_B^C P(t)²dt。    (17)

可直接核验所用界：在 z=(t−B)/L∈[−B/L,0] 上，degree-j shifted Legendre 的系数为 (−1)^(j−k)binom(j,k)binom(j+k,k)。用 binom(j+k,k)≤2^(j+k) 得其绝对值≤R^j；其平方范数为 L/(2j+1)，再求和 Σ_(j<h)(2j+1)=h² 即得 (17)。不需要未量化的 Remez 常数。

负部分位于 [0,A]，正部分至少包含 [B,C]。由 (13)–(17)，对每个非零 P，其负积分绝对值与指定正区间积分之比不超过

    K h²R^(2h−2)(A/B)^d，
    K=exp((6A+C)S)W_q/(δL)。                        (18)

利用 h²≤4^(h−1)，可固定

    κ_q=[log(4R²)+max(log(2K),0)]/log(B/A)>0，
    d_h^(linear)=ceil(κ_q h)。                      (19)

则 (18)≤1/2。因此 (19) 已给一个线性次数的正定化基线。下一节把所需次数改进为 O(√h)。

### 5.3 扩大正区间给出平方根次数

现在固定 A、B>A，而让 C_h=B+h。第 4 节的 tail 下界在全部 t≥B 成立，记

    c_0=λb_0/(4 sin θ_1)， θ_0=2πa_0/M，
    ρ_q(t)≥c_0 exp(−θ_0√t)。

对任意 t≥0，由正递减函数的积分比较，直接有

    Σ_(k≥1)log(1+t/(Mk)²)
      ≤∫_0^∞log(1+t/(Mx)²)dx=π√t/M。

最后的积分可分部积分后用 arctan 计算；无需假设无穷乘积渐近式。因此分子的归一化乘积≥1，分母给

    f_(N,J)(t)≥exp(−π√t/M)， t≥0。                 (24)

令 γ=θ_0+π/M。在 [B,C_h]，fρ≥c_0 exp(−γ√C_h)。负区间仍使用固定上界 exp(6AS)。

在 (17) 改用 sharp Legendre 外推界，得到

    sup_[0,A]|P|²≤h²R_C^(2h−2)/(C−B)·∫_B^C P²，
    R_C=(√C+√B)/(√C−√B)。                          (25)

理由是通常 Legendre 的积分表示

    P_j(x)=π⁻¹∫_0^π(x+√(x²−1)cos φ)^j dφ， x≥1，

给 |P_j(x)|≤(x+√(x²−1))^j；负 x 用奇偶性。该表示可对积分展开生成函数得到 (1−2xz+z²)^(-1/2)，故与 Legendre 多项式一致。对 t∈[0,A]，最大 |x|=(B+C)/(C−B)，恰给 (25)。

令 K_0=exp(6AS)W_q/c_0。由于 C_h−B=h，负／正积分比的对数不超过

    log(K_0h)+γ√(B+h)+2(h−1)log R_(B+h)
                       −d log(B/A)。                (26)

又有精确恒等式 log R_(B+h)=2 asinh√(B/h)，故

    2(h−1)log R_(B+h)≤4√(Bh)。

用 log h≤√h、√(B+h)≤√B+√h，可以明确取

    K_(M,q)=[γ+4√B+1+max(log(2K_0)+γ√B,0)]/log(B/A)，
    d_h=ceil(K_(M,q)√h)。                           (27)

此时 (26)≤−log 2，对全部 h≥1、N≥0 一致。故 G_(h,N,d_h)(Ξ_q) 严格正定。

这是全参数证明：没有让任意 deg P<h 的查询逃过负区间，也没有只验证有限向量。K_(M,q) 可能很大，但与 h,N,J 无关。也可对有限个真实 transported embeddings 重做 tail 定号及比较，取共同更大常数，使各个真实 Gram 定号；各自符号不必相同。


## 6. period coefficient 的真实满秩与单关系非零

记 s_k=−(Mk)²，E(t)=∏_(k=N+1)^J(t−s_k)。消去 D_N 后，(15) 的分子为 t^(d+i+j)D_N(t)^5，分母为 E，恰有 h 个未消去简单极点。

令 B=[X]G。partial fractions 直接给

    B_ij=Σ_(k=N+1)^J s_k^(i+j)·[s_k^d D_N(s_k)^5/E′(s_k)]。

故 B=V diag(b_k)V^T，V_(i,k)=s_k^i，且每个 b_k≠0。因此

    det B=(−1)^(h(h−1)/2)∏_(k=N+1)^J s_k^dD_N(s_k)^5≠0。 (20)

B 的各条目事实上为整数：它们等于相应整数 monic-denominator 有理函数在无穷远的 t⁻¹ 系数。N=d=0 时，B 在 i+j<h−1 处为零、反对角线上为 1，det B=±1，是简单的校验例。

写 G(X)=A+XB，A∈Mat_h(K)，则 det G(X)∈K[X]，次数恰 h。仅在原指定假设 Ξ_q=0 下，由第 5 节得到

    A=G(Ξ_q)>0， det A∈K×。                         (21)

没有假设其它 transported periods 为零。该 full-rank B 可视为负节点 s_k 上带权离散 bilinear Gram；其节点与权均随参数增长，不是前一稿 [0,1] 端点上的固定秩一原子。因此前一稿的端点 Christoffel 无效性结论不直接排除本族；但这本身绝不建立有效容量优势。

## 7. 次数与一个保守的全素数 certificate

原 quotient 的最大次数为

    E_max=d+2(h−1)+6N−J=d+h+5N−2。                  (22)

若该数为负则 quotient 为空；以下取 E=max(E_max,0) 作安全上界。最高需要旧 μ_(2E)。若 N=O(h)、d=d_h=O_(M,q)(√h)，总次数为 5N+h−2+O_(M,q)(√h)。正定化仅添加平方根阶次数，未改变固定 N/h 下的线性次数主项。

polynomial division 的 quotient 在 Z[t] 中。以未消去 D_J 作 residue 计算，其导数为

    D_J′(s_k)=(−1)^(k−1)M^(2J−2)(J−k)!(J+k)!/(2k²)。

它整除 Δ_J=M^(2J−2)(2J)!。因此 Δ_J 清掉全部 rational residues；H_(Mk) 由 L_(MJ)² 清分母。设 c_M=Φ_M(1)，由旧矩的已核 cyclotomic 证书，

    M c_M^(2E+1)m_e∈O_K， 0≤e≤E。

所以一个完全保守、覆盖全部素数与 conductor primes 的 entry coefficient certificate 是

    C_(h,N,d)=M c_M^(2E+1) Δ_J L_(MJ)²，
    C_(h,N,d)G(X)∈Mat_h(O_K[X])，
    C_(h,N,d)^h det G(X)∈O_K[X]。                   (23)

在 N=O(h)、d=O(√h) 时，log C=O_(M,q)(h log h)，所以此朴素 determinant 费用仍为 O_(M,q)(h²log h)。这是充分上界，不是实际最简成本；没有声称正 content 已把 factorial 项抵消。

单看 (23)，增加 d 只增加 c_M 的指数 O(d)，因为 J、residue denominator certificate 与 harmonic cutoff 不变，故对应 determinant 额外清分母费用是 O_(M,q)(h^(3/2))。在通常的 pole numerator 高度及 factorial moment 上界中，额外 d 次幂带来的 log 增量至多 O(d log h) 每行，因此相应粗 determinant majorant 的附加量为 O_(M,q)(h^(3/2)log h)=o(h²)。这是针对明示系数／factorial majorants 的账目，不能自动升格为实际最优 determinant 容量的同样增量，也不是净预算定理。

尚须为同一个实际 determinant/normalization 处理全部正负赋值、其它实嵌入和 Archimedean 主率。Fauzan 的整数值基、prime-range、低秩 correction 与常数均未自动转移。以上 (21)–(23) 不是最终反证。

## 8. 下一步的限定接口

可交给独立审读的具体对象是 (7)、(15)、(27)，连同完整 quotient 和全部 h 个未消去 poles。审读首先检查 Fourier/Hermite 实现、两区间正定性及 (20) 的满秩。

若这些接口通过，后续应研究这一实际高秩族的归一化和全地方预算；应同时比较平方根次数 localization 的实际成本与其它嵌入的负节点／离散 period 部分，不能只计算主嵌入的 positive Gram 小量。

本稿没有给数值或渐近净预算，也没有证明一般 Ξ_q≠0。所得进展是一个精确的、不同于旧 τ、可付费恢复有限 Gram 正定且保留单一原 target 的候选。
