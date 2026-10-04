# N12 的整数 Jacobi 小内部族：同一解析率与完整二次分母上界

2026-10-04。这是新的辅助数，不替换或改写已冻结 stripe 辅助数。目的在于把内部维数从约12k²降至至多2k+1，同时真正保留已证的 `C_J=8log2+2pi` 解析衰减。全部素数、两个嵌入和实际内部 determinant 均计费。所给上界仍远高于 C_J，未证明原猜想。

## 1. 整数参数可保留全部 Jacobi 指数收益

置 X=x^6、Y=y^6、t=XY=(xy)^6、w=(X−Y)²。实际物理域满足 `0≤w≤(1−t)²`。

对 j≥1 定义

`d_j=2^(2j−1)`，`C_j(X,Y)=(1−t)^(2j) T_j(2w/(1−t)²−1)`；

另取 d_0=1、C_0=1。按齐次化展开，C_j∈Z[X,Y]。令 `Qtilde_j=C_j/d_j`，则

`|Qtilde_j|≤d_j^−1(1−t)^(2j)`。

现在改用**整数 Jacobi 参数**：对 m,b≥0，

`J_(m,b)(t)=P_m^(b,0)(2t−1)∈Z[t]`，
`V_(m,b)=P_m^(0,b)(3)=Σ_(i=0)^m binom(m,i)2^i binom(m+b,m−i)∈Z_(>0)`。

以下 m 均偶，故 J_(m,b)(−1)=V_(m,b)。与原有理参数 trial 相比，径向归一化的所有非整数参数分母已完全消失。

取 b=4j、m=2(K−j)，令 `P(t)=(1−t)^(2j)J_(m,b)(t)`，其次数恰不超过2K。区间[0,1]的 shifted Legendre 基给出对任何次数≤n的多项式的精确界

`sup_[0,1]|P|² ≤ (n+1)² ∫_0^1 |P(t)|²dt`。              (1)

证明：正交基为 sqrt(2l+1)P_l(2t−1)，且 |P_l|≤1；Cauchy–Schwarz 后核对角不超过Σ_(l=0)^n(2l+1)=(n+1)²。

整数 Jacobi 的 norm 为

`∫_0^1 (1−t)^b J_(m,b)(t)²dt=1/(2m+b+1)=1/(4K+1)`。

因此

`sup |C_j J_(m,b)|² ≤ (2K+1)²/(4K+1) ≤ K+1`。         (2)

若乘以 X²−Y²，因其绝对值≤1，同界仍成立。对真实二维密度 `0≤rho≤A`，直接用 dxdy 总质量1得到

`||Qtilde_j J_(m,b)/V_(m,b)||_rho²
 ≤ A (2K+1)² / [(4K+1)d_j² V_(m,b)²]`。               (3)

这里没有把真实推前权当成 dt，也没有使用在 t0 失效的点态权比较；(1)是整个多项式的真实范数比较。

## 2. 整数 trial、稀疏边界和共同修正

两组整数 trial 为

`P_j^+=C_j J_(2(k−j),4j)(t)`，j0…k；
`P_j^-=(X²−Y²) C_j J_(2(k−1−j),4j)(t)`，j0…k−1。

它们每变量次数≤12k=L，全部 even parity。相应正整数归一化为

`lambda_j^+=d_j V_(2(k−j),4j)`，
`lambda_j^-=d_j V_(2(k−1−j),4j)`。

令 R=1+XY=1+(xy)^6。在 Z[X,Y]/(R) 中记

`S_j=X^(2j)+Y^(2j)`，`A_j=X^(2j)−Y^(2j)`。

归一化 trial 的边界余式 beta_j 精确为：

- plus j0：1；plus j≥1：S_j
- minus j0：A_1；minus j≥1：A_(j+1)−A_(j−1)

这是 Chebyshev recurrence 在 XY=−1 上的恒等式，余式坐标稀疏、整且有界，不只是首项三角论证。对原边界

`B=(1,x^12,…,x^(12k),y^12,…,y^(12k))`

这些 beta 的坐标矩阵记 T_beta，`|det T_beta|=2^k`。物理域上各 beta 的绝对值≤2。

定义共同整数内部函数

`g_j=lambda_j beta_j−P_j ∈ R Z[X,Y]`。                  (4)

原因是 P_j 与 lambda_j beta_j 的余式完全一致，且除以首一 R 的逐 chain 除法全部在整数中。g_j 每变量次数≤L；写 g_j=R p_j 时 p_j 每变量次数≤L−6。

从这些至多s=2k+1个 g_j 中选一组多项式线性独立的子集 I；记其大小 d≤s。选择的是原整数列的子集，故不引入 basis-denominator 或饱和格指数。原全部 g_j 都在其有理 span 中，所以全部 CJ trial 仍在新内部空间中。

## 3. N12 的单一共同正内部，原 period 不变

K=Q(sqrt3)，z_1=sqrt3、z_5=−sqrt3，Q_i(u)=1−z_i u+u²。给固定非零整数 q=(q_1,q_5)，令 w_i=|q_i|，a_i=0或6按 sign(q_i)选择；零项忽略。置

`rho_q(xy)=Σ_i w_i (xy)^(a_i)/Q_i(xy)`。

N12 中 u_1=u_5=1，故 w_i 是非负有理整数，在两个实嵌入均不变。每个 conjugate 的 rho_q 在开方形上严格正，并且 `rho_q≤A_q:=4Σw_i`。这是本构造暂限定 N12 的理由；一般数域中带负共轭权的 indefinite Schur inverse 不能直接沿用以下比较。

取内部为共同 span{g_j:j∈I}，定义实际 Gram D、交叉 E 及去 period 的原边界块 B_q^0。由于 Q_i|R，R rho_q 和 R²rho_q 均为 O_K 系数多项式。因此 D、E 全在 K 中，没有引入任何新 period。原边界唯一 period 仍为 `xi_q J`，其中 xi_q=Σq_i xi_i。

令

`b_q^trial=det(B_q^0−E^T D^−1 E)∈K`。                  (5)

D 在两个实嵌入都正定，故非零。指定嵌入若 xi_q=0，则 (5) 是严格正 Schur determinant，所以 b≠0。因为每条归一化 trial 等于其 beta 边界减去 g_j/lambda_j，新内部包含全部用于(3)的修正，故同一 Loewner/Hadamard 证明适用。

## 4. 解析率完整保留

整数 V 的正和正是旧 saddle 证明中的 W，不再需要有理参数比较。对于 K→∞，已验证的统一最大项论证直接给

`Σ_(j=0)^K log V_(2(K−j),4j) = I K²+O(Klog(K+1))`，
`I=log2+pi/2`。

该等式的证明仍是正二项式和的 entropy saddle 及其精确积分；包含 j=K、m=0 的端点。再加上

`Σ_(j=0)^k log d_j + Σ_(j=0)^(k−1) log d_j
 =(2k²−2k+1)log2`，

得到全部s个归一化因子的乘积

`Σ_all log lambda_j =(4log2+pi)k²+O(klog(k+1))
                     =(C_J/2)k²+O(klog(k+1))`。        (6)

(3)的其余范数因子和边界 |detT_beta|²=4^k 均只贡献 O_q(klogk)。所以在指定关系 xi_q=0 下

`log b_q^trial ≤−C_J k²+O_q(klog(k+1))`。              (7)

其它嵌入：真实 Schur S_sigma 满足0<S_sigma≤原正边界 Gram。后者的 trace≤A_q s，故其 operator norm≤A_q s；于是

`|sigma b|≤(A_q s+|xi_(q,sigma)|)^s=exp(O_q(klogk))`。

这足以保留(7)的二次率；无需对 indefinite Gram 作未经证明的 inverse 比较。

## 5. 全素数完整分母：没有未知的 kernel height 或 Smith 尾

令 D_n=lcm(1,…,n)，n=L+1，h=6，

`ell_k=D_(2L+7)²`，
`e_k=lcm(D_(n+h),12D_(2k))`，
`c_j=e_k D_(n+12j+h)`，j0…k，
`C_k=c_0 ∏_(j=1)^k c_j²`。

已证逐边界行整性定理给 logC_k=60k²+o(k²)。其使用条件在本新族直接满足：g_j/Q_i 是 O_K 系数多项式，每变量次数≤L−2，所以原顶部交叉行 c_j 仍清所有实际 E 列；同一 c_j 也清 B_q^0。

下方 E 和 D 统一乘 ell_k 后也全整：展开 R rho_q、R²rho_q，交叉及内部 moment 的每个单分母≤2L+5；ell_k 的范围更宽。所有系数与 w_i 都整，因此包括2、3、惯性素数、参考或新 numerator primes。

完整 block 的顶部行乘各 c_j、下方 d 行乘 ell_k，得一个 O_K 整矩阵。因此精确有

`b_q^trial=Z_q/[C_k det(ell_k D)]`，Z_q∈O_K。           (8)

这计入真正的 detD，不把其分子素数删掉。若 d=0，约定空 determinant1；k≥1本族有非零内部，此约定只为公式完整。

对每个被选整数内部列，由(2)(4)及 |beta_j|≤2，

`sup|g_j| ≤2lambda_j+sqrt(k+1)
            ≤(2+sqrt(k+1))lambda_j`。

Hadamard 在两个正定 conjugate Gram 上给

`log|Norm detD|
 ≤2d log A_q+4Σ_(j∈I)loglambda_j+4d log(2+sqrt(k+1))`。

所有 lambda_j≥1，所以子集和≤(6)的全体和。由(8)，得到完全显式、所有素数同时有效的有限阶 upper：

`log Norm den(b_q^trial)
 ≤2log C_k+2d log ell_k
   +2d log A_q+4Σ_all loglambda_j+4d log(2+sqrt(k+1))`。   (9)

用 d≤s、logell_k=48k+o(k) 及(6)，得

`log Norm den(b_q^trial)
 ≤[312+2C_J]k²+o_q(k²)
  =335.6567255033… k²+o_q(k²)`。                       (10)

这是真实新辅助数的完整二次上界，不是仅 germ 分母、仅 split band、仅 determinant 低阶 residue 或条件性的 numerator upper。q 固定，q 大小时额外有限阶项只按 d log A_q 计入。

## 6. 结论和严格界线

1. β1 Legendre 核比较给一个整数参数的 CJ trial，保持原11.82836解析常数
2. 这些 trial 的共同内部修正只需至多2k+1维；N12可合并为单一全嵌入正 Gram
3. (8)–(10)提供全素数、全部高 lift 自动覆盖的二次分母费用，不再留下 stripe 饱和核高度未知项
4. 335.6567仍远大于11.82836；当前新族没有正预算。下一算术问题是这一个O(k)阶完整 block 的实际共同因子，而不是继续把O(k²)阶未知高 Smith 默认为小

本稿没有声称新 b 与旧 stripe b 相等，没有将旧四层抵扣直接移植到新族，也没有推广到共轭权可能负的一般 conductor。

## 7. 精确检查与独审

`check_integer_trial_span.py` 对k1、k2直接核整数齐次Chebyshev/Jacobi、R整除、稀疏边界det、范数身份，实际内部rank分别2、5。另仅取k1、q=(1,−2)的原共同密度，生成2×2 D、2×3 E和原3×3有限部分B_q^0，逐项核完整5×5 block清整及精确Schur determinant恒等式。全部通过，约1.05秒，仅core3，无prime扫描或大矩阵。

结果：`INTEGER_TRIAL_SPAN_EXACT_CHECKS.json`。全阶结论来自上述证明，不由这两个固定次数推广。独立数学审读见 本包核验状态索引，覆盖全部解析、period、选基、完整整数block和(10)的数域计费。
