# 全实数域上的共同小内部：用固定正化常数保持原 period

2026-10-04。构造一个新辅助数族，将已审 integer-Jacobi 共同小内部推广到满足下述半周期条件的全实 source 集。它与原 N12 ρ不相同，但不改变目标 period 关系。全部嵌入正性、真实内部 determinant 及全素数均计费。以下结论不预先断言任意conductor已完成到此模型的分布关系约化。

## 1. 明确的 source 条件

固定偶整数M≥6，h=M/2，及全实数域K，d=[K:Q]。设有限源

`G_i(u)=a_i/Q_i(u)`，`Q_i(u)=1−z_i u+u²`，

其中a_i,z_i∈O_K，全部嵌入满足 |sigma z_i|<2，并且 `Q_i|R=1+u^h` 在O_K[u]中成立。固定代数分母若存在，可先整体乘一个固定整数，以下二次主项不变。

目标周期为 `xi_i=∫_[0,1]² G_i(xy) dxdy`，或者与它相差一个已固定非零代数因子的同一标准周期；采用前一种归一化写式。每个Q_i的根是M次单位根且其M/2次幂为−1，因此标准M-step边界 `(1,x^M,…,x^(Mk),y^M,…,y^(Mk))` 的有限部分只含这个source的原period，系数为固定矩阵J；同一source积分递推的其它项在K中。

具体地，若A、B均为非负M倍数，A=B时，差项 `(u^A−1)G_i(u)` 是O_K[u]多项式，所以其含−log u的moment在K中；A≠B时，moment等于 `1/(A−B)∫_0^1(u^B−u^A)G_i(u)du`，被积函数同样为多项式。因此原边界的共同period矩阵明确为 `J=1 ⊕ [[0,I_k],[I_k,0]]`，不会因source或embedding而更换。

取固定正整数

`C_i>1+max_(sigma,u∈[0,1]) |sigma G_i(u)|`。

所有Q的共轭在[0,1]无零，故该最大值有限，可以用固定代数上下界显式选择C_i。

对任一非零整数向量q，令W=Σ_i|q_i|，定义新的真实密度

`rho_q(u)=Σ_i |q_i| C_i + Σ_i q_i G_i(u)`。                         (1)

于是每个实嵌入都有一致的固定常数

`W≤rho_(q,sigma)(u)≤A W`，0≤u≤1。                                  (2)

密度的原非代数period恰为 `xi_q=Σq_i xi_i`。加入的常数只产生有理monomial moments，没有新period。q=0时全部Gram退化为0，因此不引入旧q-free零方向的无条件非零辅助数。

## 2. 同一 Jacobi 小内部与全部嵌入

置X=x^h,Y=y^h,t=XY，沿用原整数 Jacobi trials、归一化lambda、稀疏beta及整数修正

`g_j=lambda_j beta_j−P_j ∈(1+XY)Z[X,Y]`。

它们每变量x、y次数≤L=Mk，k≥2时完整独立维数s=2k+1。取共同内部为原全部g_j；由于R rho_q、R²rho_q均在O_K[u]中，真实D、E在K中。原边界有限部分B_q^0的唯一非代数项仍为xi_q J。

定义

`b_q=det(B_q^0−E^T D^−1E)∈K`。                                      (3)

全部D_sigma正定。若指定嵌入满足xi_q=0，则b_q严格正且

`log b_q≤−C_J k²+O_q(klogk)`，`C_J=8log2+2pi`。

证明与原整数trial完全相同：密度上界仅替换一个固定常数，稀疏边界det和lambda乘积均不变。其它嵌入仍由真实正Schur加固定period矩阵控制为exp(O_q(klogk))。因此该共同内部在全实K下合法，不再需要source乘子a_i的共轭同号。

新固定阶逆边界恢复只涉及X,Y的多项式PDE，所以也原样成立。由(2)及固定h的Markov范数比较，得到对全部q一致的实际高度

`log|Norm detD(q)|=d s log W+d(C_J−4log2)k²+O_(K,M,G)(klogk)`。        (4)

这里的精确率不是最终denominator下界。

## 3. 一个完整全素数二次 upper

令D_n=lcm(1,…,n)，选择固定安全offsetc≥h+2，只依赖源数据，取

`ell_k=D_(2L+c)^2`，
`e_k=lcm(D_(L+c),M D_(2k+c))`，
`c_j=e_k D_(L+Mj+c)`，
`C_k=c_0 ∏_(j=1)^k c_j²`。

常数项密度的交叉moment只需两个普通整数分母，分别不超过L+c和L+Mj+c。对G_i部分，g_j/Q_i在O_K[x,y]中且每变量次数≤L−2；同一个逐top行clearer因此清E。原B_q^0的有限harmonic式由e中的M-step外分母及相应两个lcm清除。固定源分母可收入c_j、ell的一个固定倍数，仅增加O(k)。

所有bottom E、D的单个moment分母≤2L+c。对原完整block作上述整行缩放，严格有

`b_q=Z_q/[C_k U_q]`，`U_q=det(ell_k D)`，`Z_q,U_q∈O_K`，U_q≠0。       (5)

全部new numerator primes以及小prime均留在U_q。PNT只用于读取该明确clearer的费用：

`log C_k=5M k²+o(k²)`，`logell_k=4M k+o(k)`。

结合(4)(5)，对固定q，

`logNorm den(b_q)≤[13dM+d(C_J−4log2)]k²+o_q(k²)`。                   (6)

## 4. 同一高jet共同因子可在此新密度上重新证明

这不是把旧N12因子盲移到新辅助数，而是核其所需结构。分解u的h个residue classes，t=u^h：

`R rho_q=Σ_(a=0)^(h−1)u^a A_a(t)`，每个A_a次数≤1，
`R²rho_q=Σ_(a=0)^(h−1)u^a(1+t)A_a(t)`，每项t次数≤2。              (7)

对 `3hk+h<p<4hk+h`，p充分大且避开固定坏集，所有原moment分母小于2p。写p=hn+epsilon，1≤epsilon<h，只有a=epsilon−1可产生pole。所有E至多single pole；D的double-pole residue是

`[X^nY^n] (1+t)A_(epsilon−1)(t) f_i f_j`，g_i=R f_i。               (8)

设r=4k−n，此带内0≤r≤k−1。按原canonical普通最高项的p-unit坐标，plus f_j physical degree≤4k−2j−2，minus≤4k−2j−4。因为p>3hk≥6k>4k，其整数Jacobi换基所有小factorial都为p-unit。

由(8)的degree≤2 t权，plus中j≥r+1、minus中j≥max(0,r−1)的全部low行与整个同sector均无double pole。这是精确physical degree零项，不是选择一个模p radical的任意lift。不同sector由对称性严格正交。

于是从对应bottom整行各除一个p，原全部top行仍整，E部分也整；相同因子同时除完整Z和U。其指数可取

`nu_p=(k−r)_+ + [k−max(0,r−1)]_+`。

在两端固定O_M(1)宽度外取这些prime，定义F_k=∏p^(nu_p)。这是新(1)密度下重新证明的真实共同因子。固定坏集及端点只改变次二次项。

PNT和partial summation给

`log F_k=h k²+o(k²)=(M/2)k²+o(k²)`。

因此(6)合法强化为

`logNorm den(b_q)≤[(25/2)dM+d(C_J−4log2)]k²+o_q(k²)`。              (9)

N12、d2时主项仍为318.111548；新构造的意义是用原先已合法的固定正化常数，保住整个共同O(k)内部和全嵌入性质，覆盖更一般满足半周期条件的源集。它没有得到正预算，也没有将未证的一般conductor约化当作本定理的前提已完成。
