# 连续 Hilbert 内部块的末列整性证书

2026-10-03。原 parity 冻结构造和原文件均未修改。本附录证明一个可直接用于扩大内部空间的新算术归约：固定次数多项式权的 n² 维连续双变量 Hilbert 行列式，在除去显式无权 Hilbert 因子后，完整分母及分子理想范数均只有 O(n²) 对数费用。此处没有宣称该常数足够证明 Milnor 猜想，也没有将新内部块当成原 parity 的同一 Δ。

## 1. 单列投影分母：一个中央二项式足够

令

    H_n=(1/(i+j+1))_(0≤i,j<n),
    H_n[a]=(1/(i+j+a+1))_(0≤i,j<n),
    S_a=H_n^(-1)H_n[a].

令 π_n 为 L²([0,1],dx) 向次数<n多项式空间的正交投影。S_a 第j列是 π_n x^(j+a) 的单项式坐标；因此 j+a<n 时它恰为标准列 e_(j+a)。

令 P_l(x)=P_l^Legendre(2x−1) 为整系数 shifted Legendre，c_m=binom(2m,m)，且 binom(N,−1)=0。对所有 m≥0，有整系数展开公式

    x^m = (1/c_m) Σ_(l=0)^m B_(m,l) P_l(x),
    B_(m,l)=binom(2m,m−l)−binom(2m,m−l−1) ∈ Z.             (1)

证明：由 Rodrigues 分部积分，

    (2l+1) ∫_0^1 x^m P_l(x)dx
      = (2l+1)(m!)² / [(m−l)!(m+l+1)!]
      = B_(m,l)/c_m.

P_l 两两正交且范数平方1/(2l+1)，故 (1) 成立。特别是，对 m≥n，

    π_n x^m = x^m − (1/c_m)Σ_(l=n)^m B_(m,l)P_l(x).         (2)

右边高次项精确抵消，给出次数<n的多项式。因此 π_n x^m 每一系数分母均整除同一个 c_m，而不是多个 c_l 的乘积。

## 2. 固定 d 个末列的统一 denominator

固定整数 d≥1，设 n≥d，并定义明确正整数

    L_(n,d)=c_n Π_(t=1)^(d−1) 2(2n+2t−1).                 (3)

因

    c_(n+t)/c_n = Π_(u=1)^t [2(2n+2u−1)/(n+u)],

故 c_(n+t) 整除 L_(n,d)，0≤t<d。对 0≤a≤d：

- S_a 的前 n−d 列全部为整数标准列
- 其余 d 列乘以 L_(n,d) 后全部为整数列

置 ε_j=1_(j≥n−d)，B=diag(L_(n,d)^ε_j)，则

    S_a B ∈ M_n(Z),          0≤a≤d.                       (4)

并且

    log L_(n,d)=2n log2+O_d(log(n+1)).                      (5)

这里固定 d 不在 n 的线性主系数中。也可以用 lcm(c_n,...,c_(n+d−1)) 替代 (3)，但证明和清分母不需要计算该 lcm。

## 3. 二变量固定多项式权的精确分解

令 K 为数域，O_K 为其整数环，W(t)=Σ_(a=0)^d w_a t^a∈O_K[t]。在连续内部单项式 x^i y^j, 0≤i,j<n 上，定义

    D_(ij,uv)=∫∫ x^(i+u)y^(j+v)W(xy) dxdy
             =Σ_a w_a/[(i+u+a+1)(j+v+a+1)].

置 H=H_n⊗H_n，则

    D = H Q,      Q=Σ_a w_a S_a⊗S_a,                      (6)
    detD=(detH_n)^(2n) detQ.                               (7)

令 B_2=B⊗B，即对列(i,j)乘 L^(ε_i+ε_j)。由 (4)，

    R:=Q B_2=Σ_a w_a(S_aB)⊗(S_aB)∈M_(n²)(O_K).            (8)

且

    det B_2=L^(2dn)=:E_(n,d),
    U:=detR∈O_K,
    detQ=U/E_(n,d).                                        (9)

所以固定权的 n² 维问题只在末 d 条横/竖带的列上付非整费用；交角要付 L²，精确总指数是2dn，并非对全部 n² 列清一个共同分母。

结论：

    log E_(n,d)=4d log2·n²+O_d(nlog(n+1)).                  (10)

这是完整分母证书，保留全部素数、全部分裂支、全部约消。没有以随机实验代替无限阶证明。

## 4. 完整分子理想费用也有 O(n²) 上界

若 K 全实、r=[K:Q]，且每个嵌入 σ 满足

    0<W_σ(t)≤B_σ       (0≤t≤1),

则 Rayleigh 商给出0<Q_σ≤B_σ I，理解为以H为内积的自伴正算子。因而

    0<detQ_σ≤B_σ^(n²),
    |N_(K/Q)U|≤E_(n,d)^r Π_σ B_σ^(n²).                    (11)

令 num(detQ) 为互素分式主理想中分子理想，则

    N num(detQ)≤|N U|,
    log N d_K(1/detQ)
      ≤[4rd log2+Σ_σ log B_σ]n²+O_(K,d)(nlog(n+1)).        (12)

(12) 控制倒数时真正危险的全部新分子素数，而不仅控制 detQ 原有小素数分母；它可直接接到 Schur 商的剩余边界清分母证书上。若 B_σ<1，公式仍可用；正整数范数自动限制最终上界。

对于原加法密度构造的连续新内部权，d=M、W=(1+t^h)P_q+C(1+t^h)²，已知0<W_σ≤4(2C−1)。于是 (12) 可使用统一B=4(2C−1)。该显式常数依赖 q，且扩大空间n≈Mk；它本身远不能宣称达到11.82836275…·k²门槛。

## 5. 对实际稀疏边界交叉块的投影分母

设连续内部为 (1+(xy)^h)x^iy^j, 0≤i,j<n，边界为1,x^(Ma),y^(Ma)，1≤a≤k。交叉权为

    V(t)=(1+t^h)ρ(t)=P_q(t)+C(1+t^h)∈O_K[t], degV≤h.

将交叉列除去H，即求 π_n^x π_n^y[V(xy)b(x,y)]。若 n=Mk−h+1，则每个非平凡边界 monomial b 中，至多一个变量的指数可能达到n，其最大值Mk+h=n+2h−1；另一个指数≤h<n（n>h）。因此每个交叉边界列只需乘

    L_(n,2h)

便成为O_K整列，而不用L²。常数边界列已整。此结论完全来自 (1)—(3)，不需要知道原周期的值。

## 6. 为什么此证书不能直接冒名施用于原 parity Δ

原 parity 内部使用X=x^h、Y=y^h，并非连续x,y格。P_q一般包含xy指数非h倍数的项，故在X,Y中是分数幂权。对这些项，乘一个原网格单项式不会仍落在有限次X,Y多项式空间内；(2)中“只有末a列改变”的前提不成立。

因此本文结果是父任务所提“保留原边界、扩大连续内部”路线的正向算术归约。它不是原 parity Γ/Δ 已有共同理想估计，也未证明最优 O(k²) 常数。原周期关系、正性、边界矩阵和完整 Schur 商的接口须另行核验。

## 7. 小型核验

同目录 `check_small_column_certificate.py` 只在core3做小规模恒等式核验，不搜索q，不扫描高阶。核验包括 (1)、S_a末列清分母、Kronecker精确分解和determinant总clearing。结果写 `small_column_certificate_checks.json`。

## 8. 固定矩阵权版本：内部不必依赖关系方向q

令ℓ≥1固定，取

    W(t)=Σ_(a=0)^d W_a t^a∈M_ℓ(O_K[t]),

每个W_a对称。现在空间为K^ℓ⊗span{x^i y^j:0≤i,j<n}，其矩阵Gram为

    D_vec=Σ_a W_a⊗H_n[a]⊗H_n[a],
    H_vec=I_ℓ⊗H_n⊗H_n,
    Q_vec=Σ_a W_a⊗S_a⊗S_a,
    D_vec=H_vec Q_vec.

置

    B_vec=I_ℓ⊗B⊗B,
    R_vec=Q_vec B_vec∈M_(ℓn²)(O_K),
    E_vec=detB_vec=L_(n,d)^(2ℓdn),
    U_vec=detR_vec∈O_K.

则有精确等式

    detD_vec=(detH_n)^(2ℓn) U_vec/E_vec,                    (13)
    logE_vec=4ℓdlog2·n²+O_(ℓ,d)(nlog(n+1)).                (14)

若所有实嵌入都满足对称矩阵不等式

    0<W_σ(t)≤B_σ I_ℓ,      0≤t≤1,

则Q_vec在H_vec内积下自伴正定，且

    log N d_K(1/detQ_vec)
      ≤ℓ[4rdlog2+Σ_σlogB_σ]n²+O_(K,ℓ,d)(nlog(n+1)).       (15)

这不是将矩阵权各元素分别取绝对值后误称正性；使用的是完整矩阵的Rayleigh不等式。

特别是，若ρ(t)=C I_(r+1)+Σ_i G_i(t)(E_0i+E_i0)，C只按所有源G_i选择，而关系方向q只出现在整向量v_q=(1,q_1,...,q_r)的边界列，则内部W=(1+t^h)²ρ、E_vec、U_vec及 (15) 全部独立于q。

原稀疏边界的cross投影仍只需每列一个L_(n,2h)：矩阵系数乘整向量v_q不改变分母。q的高度仅可进入边界系数的Archimedean上界，不会偷偷进入n²维内部det的权上界或清分母基数。该向量提升的实际period系数及正Schur分析由另稿核验；本节给其精确算术输入。

## 9. 内部整分子范数的精确二次主常数

本节改善 (15) 中粗糙的sup权界，仍为严格证明，不需调用一个未核验的多变量Szegő定理。对固定正定矩阵权W，定义

    μ(W)=(1/π²)∫_0^π∫_0^π
       logdet W(((1+cosθ)(1+cosφ))/4) dθ dφ.               (16)

则

    logdetQ_vec=n² μ(W)+O_W(n).                            (17)

证明步骤如下。

1. 改用orthonormal shifted Legendre基，只作相似变换，不改变detQ_vec。在该基下，一变量乘x的Jacobi算子J∞主对角元为1/2，第j个副对角元为

       a_j=j/[2sqrt(4j²−1)]=1/4+O(j^(−2)), j≥1.

   记J_n为其n阶截断，T_n为主对角1/2、副对角恒1/4的n阶矩阵。逐项分解为秩2矩阵给

       ||J_n−T_n||_1≤2Σ_(j≥1)|a_j−1/4|=O(1),

   其中||·||_1是trace norm。

2. 令A_(a,n)=P_n J∞^a P_n，是乘x^a的真正压缩。A_(a,n)−J_n^a仅支撑在最后a个坐标构成的角块，operator norm≤2，故trace norm≤2a。又幂差恒等式和||J_n||,||T_n||≤1给

       ||J_n^a−T_n^a||_1≤a||J_n−T_n||_1.

   所以对固定a≤d，||A_(a,n)−T_n^a||_1=O_d(1)。

3. 真正Q_vec在正交基下为Σ_a W_a⊗A_(a,n)⊗A_(a,n)。与

       Q_tilde=Σ_a W_a⊗T_n^a⊗T_n^a

   的trace-norm差为O_W(n)，因为||A_(a,n)||_1,||T_n^a||_1≤n，张量积trace norm可乘。

4. 固定正定权有aI≤W(t)≤bI，a>0。真正压缩Q_vec和Q_tilde都≥aI。沿二者间线段积分logdet导数，得到

       |logdetQ_vec−logdetQ_tilde|
       ≤a^(−1)||Q_vec−Q_tilde||_1=O_W(n).

5. T_n特征值是t_j=(1+cos(jπ/(n+1)))/2。因此

       logdetQ_tilde=Σ_(i,j=1)^n logdetW(t_i t_j).

   被积函数在闭正方形上光滑，二维Riemann和的总误差O_W(n)。这证明 (17)。

结合 (13)—(14)，全部实嵌入的整分子U_vec满足更尖锐的等式

    log|N U_vec|
      =[4ℓrdlog2+Σ_σ μ(W_σ)]n²+O_(W,K,ℓ,d)(nlog(n+1)).    (18)

从而右边也是log N d_K(1/detQ_vec)的上界。此式仍完整包含Δ的新素数；它并没有假装这些素数已与Γ约消。

对§8的star矩阵权，令g=1+t^h、ℓ=r+1≥2，则点态有

    detW(t)=C^(ℓ−2)g^(2ℓ−2)
            [C²g²−Σ_i P_i(t)²].                           (19)

因此 (16) 可直接用一个标量固定正多项式的log积分表达，且所有主常数仍独立q。它可作为后续优化C、选新固定矩阵密度或比较不同构造的真实算术目标；末列清分母的4ℓrdlog2费用仍须另找约消才能大幅降低。
