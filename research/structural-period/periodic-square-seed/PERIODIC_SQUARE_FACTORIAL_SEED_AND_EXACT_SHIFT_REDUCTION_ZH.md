# 原周期系数的平方阶乘种子与实际有理泛函的精确差分返回

2026-10-01。新的本地原创推导，待独立审稿。全部定义沿用原 Hermite auxiliary family；只在指定实嵌入使用原关系 Ξ=0。

## 0 本轮得到的结构

本稿不再调整 h/64 或相位常数。直接利用原有限 Fourier／周期系数，得到三个一般结论。

1. 在实际整数平方阶乘基 D_n(t)=∏_{k=1}^n(t+(Mk)²) 上，原 Hermite 泛函有一个固定阶、跨 n 的精确种子。若 a_n=ℳ(D_n)/(M^{2n}(2n+1)!)，则

       Σ_{n≥0}a_n z^n
        =−2θ/sin²(2θ) ·Σ_{r=1}^{M−1}c(r)sin(2rθ/M)，
       z=4sin²θ。

   它还等于一个明确代数函数乘 log w。由此给出维数至多 4M 的 K(z) 微分系统，以及 a_n 的固定阶 P-recursive 结论。这是种子序列的真正跨参数闭合；没有把固定 h 的 Schur 消元叫作这种闭合。

2. 对全部允许的有理输入 R，d[xR(−x²)]/dx 的唯一 M-shift 离散 residue 类恰是 aug(R)/x²。删去它后有显式有理反差分 G_R，实际常数严格等于一个周期内的有限边界和：

       ℳ₀(R)=−Σ_{r=1}^{M−1}c(r)G_R(r)。

   这把实际 period coefficient 与理性求和的唯一障碍直接对应起来，不依赖泛用 PSD 或 Loewner 假设。

3. 纯 period-preserving Kubert 提升 c^{[r]}(k)=r²1_{r|k}c(k/r)，在 conductor 从 M 改为 Mr 后，使整条实际归一化矩阵 pencil 完全不变。相应 determinant 的全部有限处变化只是一个显示的有理幂。因此纯提升不能制造新的归一化核心相消。有限个标量提升的混合另有精确首频规则，但并未证明它们无法改变真正的小谱隙。

这些结果提供原有限周期数据独有的递推输入和一个明确的无增益子协议。尚未把 growing-degree quotient／pole 数据闭合成 actual determinant 的固定阶递推，尚未证明所需 exp(−ch) 或更细的核心谱隙，也没有取得新的负范数预算或原猜想证明。

## 1 对象和来源

固定 M≥3，原整数 primitive 方向 q≠0，K=Q(ζ_M+ζ_M⁻¹)，并令

    c(k)=Σ_a q_a sin(2πak/M)/sin(2π/M)，
    Ξ=Σ_{k≥1}c(k)/k²，H_j=Σ_{k=1}^j c(k)/k²。

c 是 O_K 值、M 周期奇序列，c(0)=0。以下代数恒等式实际上对任何 K 值 M 周期奇序列成立，因此可在各个代数 embedding 下逐项使用。真实 Ξ_σ 始终重新由 σ(c(k)) 的绝对收敛级数定义。

定义

    μ_e=−M^e/(e+1) Σ_{r=1}^{M−1}c(r)B_{e+1}(r/M)，
    Λ(x^e)=μ_e，m_e=(2e+1)(−1)^eμ_{2e}。

Bernoulli 规范为 B₁=−1/2。奇性给 μ_{2e+1}=0。原泛函为

    ℳ_X(t^e)=m_e，
    ℳ_X((t+(Mk)²)⁻¹)=X−H_{Mk}，k≥0。

k=0 时 H_0=0。主要实际族只用 k≥1。

令 N,d≥0，h≥1，J=N+h，P=t^dD_N^5，E=D_J/D_N。原实际矩阵和 period coefficient 是

    A_{ij}=ℳ₀(t^{i+j}P/E)，
    B_{ij}=Σ_{k=N+1}^J P(s_k)s_k^{i+j}/E′(s_k)，s_k=−(Mk)²。

正文依赖的冻结来源包括 Hermite weighted-poles 稿、actual-content 稿、signed-Loewner 稿、inner-node scattering 稿和新的 phase-front 稿；全部路径、字节数和 SHA256 写入 PROVENANCE.json。另重读已审 periodic-functional 的 step-M／formal-return 接口和旧 Kubert-neutral 修正。旧文中的一般 Bernoulli cocycle、period 保持及普通分布关系不在这里重新申领。

数学工具去重：离散 residue 刻画 rational summability 是已有工具，可见 Chen–Singer 第2.2节及 Proposition 2.5：[原论文](https://arxiv.org/html/1203.4200)。本稿对当前单一平方节点轨道给出全部显式反差分和费用，不以该一般判据本身作为新结果。标准 hypergeometric 微分方程见 [DLMF 15.10.1](https://dlmf.nist.gov/15.10.E1)；下面同时从系数直接核验所需方程。

## 2 周期有限差分对全部多项式的精确约束

设 C_c(z)=Σ_{r=1}^{M−1}c(r)e^{rz}。由 Bernoulli 定义，

    F_c(z)=Σ_{e≥0}μ_e z^e/e!=C_c(z)/(1−e^{Mz})。       (2.1)

右侧在0可去，因为 Σc(r)=0。因此对任意 polynomial f，逐系数比较得到

    Λ(f(x+M)−f(x))=−Σ_{r=1}^{M−1}c(r)f(r)。          (2.2)

这里没有 shifted period，也没有对 Ξ 的额外假设。

定义

    f_n(x)=x∏_{k=1}^n(x²−(Mk)²)，n≥0；
    B_0^*(x)=1，
    B_n^*(x)=x²∏_{k=1}^{n−1}(x²−(Mk)²)，n≥1。

对 n≥1，有 polynomial identity

    f_n(x+M)−f_n(x−M)=2M(2n+1)B_n^*(x)。             (2.3)

证明：左侧是 degree 2n 的偶多项式，首项为 2M(2n+1)x^{2n}；在 x=0 有二重零，在 x=±Mk、1≤k<n 有零，已用尽次数。n=0 的差为 2M，不能把右侧误套成 2Mx²。

Λ(f_n)=0，且对反向平移同样使用 (2.2)。由 c(M−r)=−c(r) 和 f_n(−x)=−f_n(x)，得

    Λ(B_n^*)=−1/[M(2n+1)] Σ_r c(r)f_n(r)，n≥1。      (2.4)

同时 μ₀=−Σ_r c(r)r/M。公式 (2.4) 若以 f_0(r)=r、B_0^*=1 解释，也给同一 n=0 数值；这是另行核对的端点，不来自误用 (2.3)。

## 3 完整的 central-factorial 导数连接式

关键 polynomial identity 为

    f_n′(x)=Σ_{j=0}^n (−1)^{n−j}M^{2(n−j)}
                    (n−j)!² binom(2n+1,2j) B_j^*(x)。   (3.1)

给出全 n 证明。把偶 polynomial f_n′ 当作 y=x² 的 degree n polynomial，在节点 y=(Mk)²、0≤k≤j 做 Newton 展开。它在这些节点的值为

    f_n′(Mk)=(−1)^{n−k}M^{2n}(n−k)!(n+k)!，0≤k≤n。

k=0 的值由原定义直接得到，不能使用带 1/k² 的中间公式。

去掉 M 的尺度后，Newton 分母为

    ∏_{0≤l≤j,l≠0}(0−l²)=(−1)^j(j!)²；
    ∏_{0≤l≤j,l≠k}(k²−l²)
       =(−1)^{j−k}(j−k)!(j+k)!/2，k>0。

所以 B_j^* 的系数等于 (−1)^{n−j}M^{2(n−j)} 乘

    Σ_{k=−j}^j (n−k)!(n+k)!/[(j−k)!(j+k)!]
      =(n−j)!² binom(2n+1,2j)。

最后一步是两个 (1−u)^{−(n−j+1)} 级数的第2j项卷积，或直接用 binomial Vandermonde。由此证明 (3.1)，而非通过有限矩阵猜系数。

由于 xD_n(−x²)=(−1)^n f_n(x)，原 Hermite 导数定义给

    ℳ(D_n)=(−1)^n Λ(f_n′)。                           (3.2)

设 α_r=r/M，(a)_j 为 rising factorial。由 (2.4)，含 j=0 端点在内，

    (−1)^jΛ(B_j^*)
      =−M^{2j}Σ_r c(r)α_r (1−α_r)_j(1+α_r)_j/(2j+1)。 (3.3)

代入 (3.1) 后，得到完全有限的系数公式

    a_n:=ℳ(D_n)/[M^{2n}(2n+1)!]
      =−Σ_r c(r)α_r Σ_{j=0}^n
        [(n−j)!²/(2(n−j)+1)!]
        [(1−α_r)_j(1+α_r)_j/(2j+1)!]。                (3.4)

例如 M=3、c=(0,1,−1) 时 a₀=1/3，a₁=11/162。这只是规范检查；一般证明已在前面。

## 4 固定阶跨 n 种子和代数对数参数化

定义

    A(z)=Σ_{l≥0}(l!)²z^l/(2l+1)!，
    B_α(z)=Σ_{j≥0}(1−α)_j(1+α)_j z^j/(2j+1)!。

二者在 |z|<4 解析，A=B_0。由系数比直接得到

    z(4−z)B_α″+(6−3z)B_α′−(1−α²)B_α=0，
    B_α(0)=1。                                      (4.1)

其解析系数由 2(n+1)(2n+3)b_{n+1}=((n+1)²−α²)b_n 唯一确定。把 z=4sin²θ 代入 (4.1) 并核对 θ=0 的值，得到

    B_α(4sin²θ)=sin(2αθ)/(α sin2θ)，
    A(4sin²θ)=2θ/sin2θ。                             (4.2)

α=0 取显示极限。可在 θ=0 的小邻域直接微分验证，然后由上述 coefficient recurrence 确认 germ；没有跨越分支点时默换支。

(3.4) 是两个普通级数的卷积，因此原种子 C(z)=Σa_nz^n 恰为

    C(z)=−Σ_r c(r)α_r A(z)B_{α_r}(z)
        =−2θ/sin²(2θ) Σ_r c(r)sin(2rθ/M)。            (4.3)

每个 A B_α 在两个二阶系统的 tensor product 中，给一个显式四维系统。固定 M 后把 r=1,…,M−1 的系统作直和，已经严格证明有限阶闭合，维数不随 n 增长。

还可给更紧凑的统一构造。置

    w=e^{2iθ/M}，z=2−w^M−w^{−M}，
    N_c(w)=Σ_{r=1}^{M−1}c(r)w^r。

奇性给 N_c(w⁻¹)=−w^{−M}N_c(w)。所以

    C(z(w))=
      −2M·[w^M N_c(w)/((w^M−1)²(w^M+1))] log w。    (4.4)

log w 是 w=1 附近的分支，值为0。w↦w⁻¹ 同时改变 rational factor 与 log 的符号，乘积不变；这与 z 在 w=1 的二重 ramification 相容。最初的解析 C(z) 已由 (3.4) 定义，因此这里不存在选错 Puiseux 分支造成的半整数 Taylor 项。

### 4.1 可构造的维数上界

w 满足

    w^{2M}+(z−2)w^M+1=0，
    dw/dz=−w/[M(2w^M+z−2)]。                         (4.5)

在 K(z,w) 中把 w 的幂按该 polynomial 降到 <2M。下面至多 4M 个元素在 d/dz 下封闭：

    w^k，w^k log w，0≤k<2M。

因为 (log w)′=w′/w，且所有其它系数是 K(z,w) 中的有理函数，按同一 algebraic relation 可严格约化。C 由 (4.4) 位于它们的 K(z)-span。因此 C 满足一个非零 K[z] 系数 ODE，阶≤4M；系数抽取给 a_n 的某个固定阶 polynomial-coefficient recurrence。

这是一个显式构造算法和维数上界，不宣称最小阶为4M。z=0 是显示系统的奇点，初值必须取 (3.4)，不能只给一个随意的 y(0) 就宣称整个高阶系统唯一。系数级别的验证已经给定目标解。

## 5 种子的有限处费用

设 p∤M，v_𝔭(p)=1，c(r)在所选 place 整。α_r∈Z_p，所以

    (1−α_r)_j/j! ∈Z_p，(1+α_r)_j/j! ∈Z_p。

这由 binomial polynomials 在 Z_p 上整数值直接成立，包括 p=2。另一方面

    v_p((2j+1)!/(j!)²)
       =Σ_{a≥1}[floor((2j+1)/p^a)−2floor(j/p^a)]
       ≤floor(log_p(2j+1))，                         (5.1)

因为每个方括号都是0或1。令 ℓ_p(T)=floor(log_p T)。由 (3.4) 各项得到

    v_𝔭(a_n)≥−2ℓ_p(2n+1)，
    v_𝔭(ℳ(D_n))≥v_p((2n+1)!)−2ℓ_p(2n+1)。          (5.2)

这是一项安全的全参数 seed certificate，未声称最优，也未声称比已审平方基导数 certificate 净收益更大。

对 p|M 不使用 α_r∈Z_p。可回到已有原矩 clearing：H̃_M=1（M非prime power）或 M（M为prime power），H̃_Mℳ(D_n)∈O_K。因此归一化种子在这些 primes 的安全成本为

    v_𝔭(a_n)≥−v_p(H̃_M)−2n v_p(M)−v_p((2n+1)!)。    (5.3)

固定 rational 方向额外清分母时，还须叠加该固定分母。种子除以 M^{2n}(2n+1)! 是一个真实 n-dependent 操作；不能把它直接当作整块 actual matrix 的免费行列缩放。

## 6 全部平方 poles 的理性反差分与实际常数

设 R 有唯一展开

    R(t)=Q(t)+Σ_{k≥0} a_k/(t+(Mk)²)，
    b=aug(R)=Σ_k a_k。

只有有限项非零。令

    J_R(x)=d[xR(−x²)]/dx，e_k(x)=(x−Mk)⁻²，
    Δ_M G(x)=G(x+M)−G(x)。

对 k>0 的 pole，直接微分得到

    d[x/( (Mk)²−x²)]/dx=(e_k+e_{−k})/2。

k=0 则为 e_0。故 J_R 没有 simple poles，它在唯一 MZ shift 轨道上的二阶系数总和恰为 b。

### 6.1 显式反差分

对 k≥1 定义

    g_k(x)=1/2[Σ_{l=0}^{k−1}(x+Ml)⁻²
                         −Σ_{l=1}^{k}(x−Ml)⁻²]，g_0=0。

逐项相消给

    Δ_M g_k=(e_k+e_{−k})/2−e_0。                    (6.1)

若 Q(t)=Σ_e q_e t^e，则定义

    g_Q(x)=Σ_e q_e(−1)^e M^{2e} B_{2e+1}(x/M)。      (6.2)

Bernoulli difference identity 直接给 Δ_M g_Q=d[xQ(−x²)]/dx，且 Hermite 的因子 2e+1 已精确消去通常 antiderivative 的同一除数。于是

    G_R=g_Q+Σ_{k≥1}a_k g_k，
    J_R=b/x²+Δ_M G_R。                              (6.3)

G_R 可有 MZ 上的 poles，但 r=1,…,M−1 全不是 poles。它的次数随 Q 增长；周期标签有限不等于函数资料长度固定。

### 6.2 与原泛函完全相同的实正则化

对 polynomial 加上述二阶 principal parts，定义 Abel pairing

    L_c(F)=lim_{ε↓0}Σ_{n≥1,n∉MZ} c(n)F(n)e^{−εn}。

在多项式部分，极限由 (2.1) 解析展开存在；proper 二阶部分绝对收敛。删去 MZ 是定义的一部分，不能把 0×∞ 当作值。

周期平移后，显式换指标得

    L_c(Δ_M G)=−Σ_{r=1}^{M−1}c(r)G(r)。              (6.4)

证明中余项是 (e^{Mε}−1) 乘已有有限 Abel 极限的级数，因而趋零。有限边界的符号与正向 shift 一致。

对 pole basis，奇性给

    L_c((e_k+e_{−k})/2)=Ξ−H_{Mk}，k>0，
    L_c(e_0)=Ξ。

在 polynomial basis 上则 L_c(J_Q)=ℳ(Q)。由线性得到

    L_c(J_R)=ℳ_Ξ(R)。                               (6.5)

合并 (6.3)–(6.5)，得到无需任何零假设的实际恒等式

    ℳ_X(R)=bX−Σ_{r=1}^{M−1}c(r)G_R(r)，
    ℳ₀(R)=−Σ_{r=1}^{M−1}c(r)G_R(r)。                (6.6)

第二式在 K 内；第一式是 K[X] 中的 formal identity。真实 Ξ=0 只在把 continuous Gram 认作 A 时使用。这里没有把真实 Ξ 赋予 p-adic 值。

## 7 这个 shift 协议的精确边界

令 V=K[x]⊕⊕_{k∈Z}K e_k，直和只允许有限支持。则

    V/Δ_M V ≅ K，映射为各 e_k 系数总和。             (7.1)

充分性由逐点 telescope 和 polynomial 的 Bernoulli 反差分给出。必要性来自 shift 前后有限系数列的总和相等。更一般的 rational certificate 也不能绕开这个条件：每个新增 shift 轨道、每个 pole order 的有限系数和都为0；不可能在仅一个位置留下非零二阶 residue。rational Δ_M 的 kernel 只有常数，因为非恒定有理周期函数要么产生无限多个 poles，要么是非恒定 periodic polynomial，二者都不可能。

因此在“线性有限 M-shifts 加 rational antidifferences”这个精确协议内，原 period obstruction 只有 (6.3) 的 b；协议不能再生出一个不同的 period class 后声称它也由 Ξ=0 消失。这没有排除对完整边界矩阵作新的 arithmetic 或 analytic 估计。

在实际矩阵上，b_{ij}=B_{ij}，且

    B=V_s diag(P(s_k)/E′(s_k))V_s^T

可逆。于是没有非零 polynomial f、deg f<h，使全部 g、deg g<h 的输入 fgP/E 同时拥有零 shift residue。这只是已有满秩 period coefficient 在原周期 summability 中的具体含义。

在 Loewner polynomial basis p_k=E/(t−s_k) 中，off-diagonal 输入 P E/[(t−s_k)(t−s_l)] 是 polynomial，所以 residue 为0；diagonal 的 residue 精确为 P(s_k)E′(s_k)=L′(s_k)。故这套差分返回与已有实际 Loewner diagonal correction 完全兼容。

原关系得到 A 的代数边界表达之后，取 Schur complement 仍须使用完整

    A_{II}−A_{IO}A_{OO}^{−1}A_{OI}。

边界求和不是乘法同态，不能把有限 r 求和逐项搬进这个 inverse；也不能据固定 M 个 boundary points 宣称 A 或 core 的 rank≤M。矩阵条目里的 G_R 依赖完整输入，绝非一个固定的 evaluation Gram。

## 8 如何精确接回实际 growing rational family

对任一 actual entry 及已经使用的 D_iD_j 整数平方基，先作 monic polynomial division，再把 quotient 在 D_n 中展开：

    R_{ij}=Q_{ij}+Σ_{k=N+1}^J ρ_{ij,k}/(t+(Mk)²)，
    Q_{ij}=Σ_{n=0}^{d_{ij}} u_{ij,n}D_n(t)。

原输入 numerator、monic denominator 都整，故 Q_{ij}∈Z[t]；D_n 是整数 monic triangular basis，所以 u_{ij,n}∈Z，无额外换基分母。由新种子严格得到

    A_{ij}=Σ_n u_{ij,n}M^{2n}(2n+1)!a_n
                  −Σ_k ρ_{ij,k}H_{Mk}。             (8.1)

第一项来自本稿的固定阶种子。第二项的跨 k closure 也可明确写出：

    H_{M(k+1)}−H_{Mk}=R_c(k)，
    R_c(z)=Σ_{r=1}^{M−1}c(r)/(Mz+r)²∈K(z)。          (8.2)

若 R_c=P_c/D_c，则消去右侧给一个阶≤2的 homogeneous polynomial-coefficient recurrence：

    P_c(k)D_c(k+1)[H_{M(k+2)}−H_{M(k+1)}]
      −P_c(k+1)D_c(k)[H_{M(k+1)}−H_{Mk}]=0。         (8.3)

它不除以可能为0的 P_c(k)。R_c 非零，因为其不同 poles 的 coefficients c(r) 不全为0。

式 (8.1) 是实际常数的“固定阶种子＋有理步长尾和”接口，保留了实际残差。其仍缺的部分明确：u_{ij,n} 与 ρ_{ij,k} 的资料规模随 N,h,i,j 增长；目前没有证明整个双数组或 growing determinant 在固定维数里闭合。一个种子 ODE 不等于 actual determinant ODE，更不等于核心谱隙。

### 8.1 不能免费抹去的费用

- 实际 P/E 的 residues 是 P(s_k)s_k^{i+j}/E′(s_k)，平方基时乘 D_i(s_k)D_j(s_k)；分母和 conductor powers 均保留
- H_{Mk} 仍有 lcm(1,…,MJ)² 的安全分母，不能因 (8.2) 是 rational recurrence 就省去
- a_n 的 M^{2n}(2n+1)! 归一化必须按 (8.1) 逐项还原。不同 n 的系数不能被当成共同的行因子
- u_{ij,n} 整只消掉换基分母，不证明它们有足够的 positive content，也不证明求和后相消大小
- 原 determinant 的 Vandermonde congruence、所有 embeddings、共同付费 d 和 exact outer-block／Schur correction 均照旧

所以这里尚未替换已审 actual-content 的全局 arithmetic certificate。

## 9 原 monomial 非闭合与新种子闭合可以同时成立

这一点防止把一个过宽的 no-go 当成答案。对非零周期奇 c，原 m_e 一般不能有固定阶 polynomial-coefficient recurrence；这里可给全 c 的证明。

F_c(z)=(2.1) 在某些非零 2πi a/M+2πiZ 上有无限多个 poles：否则所有 M-th roots 上 N_c 都为0，而 deg N_c<M 且 c≠0，矛盾。奇性使 F_c 偶。

因此

    Σ_{e≥0}m_e z^{2e}/(2e)!
       =(1+z d/dz)F_c(iz)                           (9.1)

仍有无限多个 poles；在非零 simple pole z₀ 处，导数产生非零二阶 principal coefficient，不能全部消失。

若 m_e 是 P-recursive，则除以 hypergeometric sequence (2e)! 后仍是 P-recursive，其普通 generating function D-finite；再代入 z²，(9.1) 就 D-finite。一个满足 polynomial-coefficient ODE 的解析 germ，其有限平面上的非可去奇点只能出现在最高阶系数的有限个零点，矛盾。所用 D-finite 定义与 coefficient correspondence 可对照 [Stanley 原论文](https://math.mit.edu/~rstan/pubs/pubfiles/45.pdf)，而本段无限 poles 的论证为当前明确函数直接给出。

这个结论只排除 raw monomial stream 的该类 recurrence。第4节已经在实际整数 D_n 基上构造出固定阶种子，正好说明它不能被扩张成“任何换基都不闭合”，更不能排除 determinant 的非线性或多变量递推。

## 10 Kubert 提升的全部矩阵尺度

取固定正整数 r，定义

    c^{[r]}(k)=r²1_{r|k}c(k/r)，L=Mr。

这是 L 周期奇序列，值仍在原 K，且由绝对收敛重排

    Ξ^{[r]}=Ξ，H^{[r]}_{Lk}=H_{Mk}。                (10.1)

在 root-direction 表示中，它正是 r 倍的全部 r-th preimages 提升，使用已知 dilogarithmic distribution，未添加新的未知零关系。由 (2.1) 也可直接得

    F_{c^{[r]}}(z)=r²F_c(rz)，
    μ_e^{[r]}=r^{e+2}μ_e，m_e^{[r]}=r^{2e+2}m_e。   (10.2)

记 A^{[r]}、B^{[r]} 为 conductor L、同一 N,h,d 下的 actual pencil。由于 D_n^L(r²t)=r^{2n}D_n^M(t)，polynomial 和 pole 两部分共同给出

    A^{[r]}_{ij}+X B^{[r]}_{ij}
      =r^{2(d+5N−h+i+j+1)}(A_{ij}+XB_{ij})。        (10.3)

这不只是首频相同，而是完整 K[X] 矩阵恒等式。于是

    det A^{[r]}=r^{2h(d+5N)}det A。                  (10.4)

用已经固定的 normalization

    Ā^M_{ij}=(Mh)^{−2(d+5N−h+i+j+1)}A_{ij}，

便严格有 Ā^{L,[r]}=Ā^M；整个 normalized pencil 也相同。任何合法的同节点分块 Schur complement 因而相同，所有 singular cases 同时发生。这是对 actual core 的精确代数约束。

有限处没有消失：v_𝔭(det A^{[r]})=v_𝔭(det A)+2h(d+5N)v_p(r)。可以将这个显示的 rational factor 除掉，精确运输原整辅助数和原范数账本；不能把 conductor 提升后的显示因子重复计为新的收益。若改用更大的 lcm／剥离证书，要另外逐项比较，不能仅凭 conductor 增长宣称必定更差。

## 11 有限标量提升混合的首频规则与限定停点

令有限个 rational b_r 满足 Σ b_r=1，并设

    c^b=Σ_r b_r c^{[r]}，R=lcm{r:b_r≠0}，L=MR，
    r_* = max{r:b_r≠0}。

固定共同分母后，它仍在原 K 中，且 Ξ^b=Ξ、每个真实 transported period 也各自保持。这是已证明的 analytic identity；不是从指定 Ξ=0 推广其它 Ξ_σ=0。

由原 Fourier／Green 核直接换指标得到

    w^{[r]}_σ(y)=r w_σ(y/r)，
    w^b_σ(y)=Σ_r b_r r w_σ(y/r)。                    (11.1)

若原 σ 的最小活跃频率为 a_σ，则最大 r_* 项有唯一最慢指数，其非零 leading coefficient 不可能由更小 r 的项抵消。以实际 conductor L 计，最小频率恰为

    a_σ^b=a_σ R/r_*。                               (11.2)

R/r_* 是正整数。若 R=r_*，low-frequency 1 的原分支仍是1；若 R>r_*，所有非零 transported directions 的首频至少2。后一类在现有已审 high-frequency dominance 结论下没有需要的相消收益；费用仍按实际 L、方向分母和原 K 的 embeddings 全计。

前一类的多个 dilation 确实改变了 actual matrix，因此本稿没有从首频不变推断 fine core gap 不变。只有单一 r 的纯提升由 (10.3) 证明完全等价。更广的 vector-valued Kubert corrections、h-dependent filters、改变节点族或新的有限处证书也不在这个无增益结论内。

本轮的下一项真正缺口是：利用 (4.4) 的代数对数种子和 (8.1) 的整 Newton coefficients，证明 growing quotient／pole 组合的跨参数恒等式或精确相消估计。旧 generic PSD 反例不能替代这一步；种子闭合也不能代替它。

## 12 精确 QA 与可重复性

同目录的原创标准库脚本检查：central-factorial polynomial identities、Bernoulli 与卷积种子的一致性、hypergeometric coefficient equations、含 good p=2 的 seed clearing、实际 rational quotient 的整数 Newton 重建、完整 Kubert pencil 与 determinant 缩放，以及 proper-pole 离散 residue 的所有系数。

结果见 exact-checks.json。检查覆盖一般 odd residue basis，因此是在每个有限样本上逐 c 系数验证，不依赖数值 period。全参数结论来自正文证明，有限 QA 不是一般证明，也不检验未知原关系是否存在。

未改冻结输入，未远端写入。核心细谱隙、新的负 arithmetic／archimedean 总预算及原猜想仍未解决。
