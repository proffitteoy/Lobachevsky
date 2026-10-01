# M-step双积分空间的完整Schur determinant rate（含corner与全部嵌入）

2026-10-01。已独立审读通过。依赖 BROWN_BIVARIATE_PERIOD_UNIT_SPACE_ZH.md 的同一矩阵、固定sign correction和饱和difference basis。不是full Φ(xy)-ideal的替换。记k=2D+1，S_G为positive Gram的k×k Schur complement。

## 1. 主结论

令G_Cat=Σ_(n≥0)(−1)^n/(2n+1)²为Catalan常数，置

C_* =4log2+16G_Cat/π>0。

对每个固定原M、非零q及每个实embedding，都有

log detS_G=−C_*D²+o(D²)，
||S_G||₂=O_(M,q)(logD/D)。                            (1)

它与前稿的polynomial corner mode完全相容；并非每个eigenvalue都指数小。

若指定Ξ_q=0，令z为全部embedding中实际Ξσ为0的个数，保留1≤z≤r未知。对代数Schur矩阵S=A_E−UC⁻¹Uᵗ，

log|Norm(detS)|=−z C_*D²+o(D²)。                      (2)

非零Ξσ的embedding成本只有O(D)，并没有被误当作relation的共轭零。

## 2. 固定algebraic weight只改变Schur logdet的O(DlogD)

置X=x^M、Y=y^M。实际measure为

M⁻² X^(1/M−1)Y^(1/M−1) R_q^+((XY)^(1/M))dXdY。

R_q^+非负、非零、固定degree algebraic/rational，在[0,1]只有有限阶零点。令dω为[0,1]上的arcsine probability measure，dω=dX/[π√(X(1−X))]。

存在固定c,C,A>0，对每个bidegree≤D polynomial p有

cD^(−A)||p||²_(ω⊗ω)≤||p||²_actual
≤CD²||p||²_(ω⊗ω)。                                 (3)

上界：normalized Chebyshev kernel给||p||∞²≤(2D+1)²||p||²_(ω⊗ω)，actual measure有限。

下界：actual/arcsine density可由一个固定非零product
X^aY^a(1−X)(1−Y)∏|XY−t_j|^(b_j)
从下方控制，a,b_j为固定非负整数、0<t_j≤1。这由R_q^+的有限阶实零点分解、u=(XY)^(1/M)及其余正continuous因素得到。该product的arcsine sublevel measure≤Cε^δ，某固定δ>0：boundary因素用arcsine区间质量O(√ε)；对|XY−t|<ε、t>0，先限制X≥t/2，再对Y使用长度O(ε)的同一估计。有限乘积用union bound即可。取ε=D^(−A)使bad set质量≤[2(2D+1)²]⁻¹，Chebyshev sup bound保证其承载的p² norm至多一半，证明(3)。

Schur complement对positive quadratic-form order单调，所以(3)同样夹住S_G与arcsine Schur S_ω。维数只有k=O(D)，从而

logdetS_G=logdetS_ω+O_(M,q)(DlogD)。                  (4)

这里明确计入固定sign correction的零点与常数；没有假设weight处处有正下界。有限place的coefficient分母仍属于前稿actual module，不因(4)消失。

## 3. Arcsine radical Gram的直接谱分解

arcsine monic Chebyshev norms为h₀=1、h_n=2·16^(−n)（n≥1）。设H_n为degree<n monomial moment矩阵，则

detH_n=2^(n−1)16^(−n(n−1)/2)。

full tensor Gram dimension(D+1)²的det为(detH_(D+1))^(2(D+1))。radical为(1−XY)P_(D−1,D−1)，其Gram在orthonormal Chebyshev tensor basis中记为C_orth。

令P为degree<D tensor space的orthogonal projection，T为乘XY，J_D为one-variable multiplication-by-X的D×D Jacobi compression。则

C_orth=P(I−T)²P=A_D²+E_D，
A_D=I−J_D⊗J_D， E_D=PT(I−P)TP≥0。

乘XY至多增加每个degree1，所以rankE_D≤2D+1，||E_D||≤1。J_D的eigenvalues为shifted Gauss–Chebyshev nodes

x_i=(1+cos((2i−1)π/(2D)))/2，1≤i≤D。

故λ_min(A_D)=1−max(x_i)²≥c/D²。于是

logdetC_orth=2Σ_(i,j=1)^D log(1−x_ix_j)+O(DlogD)。     (5)

这是rank-O(D) positive correction的determinant bound，并非假设inverse displacement保持low rank。

Chebyshev nodes在angle坐标均匀，故

D⁻²Σlog(1−x_ix_j)→I:=∫∫log(1−XY)dω(X)dω(Y)。        (6)

corner的log singularity合法：1−x_ix_j≥c[(i−1/2)²+(j−1/2)²]/D²，按square shells求和给uniformly integrable logarithmic tails；截去corner后是普通Riemann sums。

## 4. 精确常数

链difference basis为integer-unimodular，所以

detS_ω=(detH_(D+1))^(2(D+1)) /
        [(detH_D)^(2D)detC_orth]。

显式Chebyshev product给前两个factor的log差恰为−12(log2)D²。另一方面

∫log(1−XY)dω(X)=2log[(1+√(1−Y))/2]，
I=−4log2+8G_Cat/π。

结合(5)–(6)，

D⁻²logdetS_ω=−12log2−2I+o(1)
             =−4log2−16G_Cat/π+o(1)，

再用(4)得到(1)的determinant部分。

## 5. 所有Schur modes的operator norm与非零period嵌入

对weight d≥0的chain representative X^d，允许加入radical后可改成该链最后一个monomial X^D Y^(D−d)；负d用对称式。这不改变Schur complement坐标。实际density≤C X^(α−1)Y^(α−1)，α=1/M。因此tail representatives的Gram trace至多

C/(2D+α)·[1/(2D+α)+2Σ_(j=0)^(D−1)1/(2j+α)]
=O(logD/D)。

S_G被这个tail Gram从上方控制，故||S_G||≤trace bound，证明(1)。

period complement矩阵P_k为已审unit permutation，代数Schur满足

σ(S)=S_(G,σ)−Ξσ P_k。

若Ξσ≠0，||S_G||→0给
log|detσ(S)|=k log|Ξσ|+O(logD)=O(D)。
若Ξσ=0，则使用(1)。对有限所有embedding求和得(2)。

## 6. 实际算术目标与scope

前稿exact module identity为

|Norm(detA)|covolΓ=|Norm(detS)|/covol(𝔍)，
𝔍=S O_K^k+O_K^k+UC⁻¹O_K^(D²)。

因此在指定relation下，完整balance严格是

log(|Norm(detA)|covolΓ)
=−z C_*D²−logcovol(𝔍)+o(D²)。                        (7)

要获得矛盾，需要证明actual cofactor-module成本低于z C_*D²；只知道一个zero embedding时，充分目标为小于C_*D²。不能遗漏detC的新primes，也不能把原D³ determinant容量重复计入。这里没有给出这样的算术上界。

(1)–(7)说明corner的polynomial mode不妨碍其余growing modes共同产生明确D² determinant衰减；但这仅建立了正确分析侧及算术阈值，不是无限猜想的证明。

## 阅读导航

[独立审读与准确范围](BROWN_BIVARIATE_FULL_SCHUR_RATE_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#14-r35完整五状态单period行与双变量算术接口)。
