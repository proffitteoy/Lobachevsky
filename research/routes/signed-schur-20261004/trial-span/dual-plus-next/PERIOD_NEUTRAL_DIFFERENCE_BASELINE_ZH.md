# 双plus的period-neutral差值：统一结构clearer必须通过的无条件基线

2026-10-04。本文不否定双alpha方法，也不否定product分子专属的joint gcd。它构造一个同degree、同原period、同两内部空间的无条件非零代数数，检查哪些统一结构clearer并未用到原关系。采用允许多项式大小的period-neutral常数；若某新因子只对固定常数5成立，不能未经证明移植到本文。

## 1. Schur矩阵在公共边界坐标上有双向多项式控制

alpha1=1/6、alpha5=5/6的plus边界beta只由角Legendre决定，故完全相同。记Λ_alpha为各自正归一化对角矩阵，S_alpha为真实Gram的边界Schur矩阵。

对unweighted dxdy及u4 dxdy这两个固定正权，存在与k无关的C,A>0使

`C^−1(k+1)^−A Λ_alpha^−2 ≤ S_alpha ≤ C(k+1)^A Λ_alpha^−2`。      (1)

上界是原显式trial。下界不可只凭trial给出，证明如下。对任意boundary B与eigen P，fixed-order PDE恢复作用于F=B+P仍可恢复B；Markov与固定权范数比较给

`||B||+||P||≤poly(k)||B+P||`。

Native P_j的实际Gram在原系数坐标上双向为poly(k)：上界来自Jacobi norm；下界可用Y0 trace `phi_m Legendre_(2j)(X)`、phi_m的多项式大小、Legendre正交性及Markov trace界。于是任意residual

`B_target−Σa_j g_j = B' +Σa_j P_j`

的范数至少poly(k)^−1倍于 `||B'||²+Σ|a_j|²`。

将boundary原Gram记为G_beta，最小化右式得到model Schur

`(G_beta^−1+Λ_alpha G_P^−1 Λ_alpha)^−1`。

已审lambda-tail给 `G_beta^−1≤poly(k)Λ_alpha²`，而G_P双向poly。因此model与Λ_alpha^−2双向poly可比，证明(1)。所有比较保实际有限维空间，没有假设误差收缩。

两个alpha的lambda逐列相差poly(k)，故存在一个明确可取足够大的多项式A(k)，使

`S_(alpha5,u4)≤A(k) S_(alpha1,1)`。                           (2)

## 2. 只增加period-neutral常数，得到全嵌入严格正差

保持rho5不变，把rho1改为

`rho1,k=C_k W+Σq_i/Q_i`，

其中整数C_k>4+16A(k)，且C_k=poly(k)。该修改不改变xi_q，只增加普通rational moments。系数高度O(logk)，所有已证二次Arch率、degree clearers、纯degree F及反射因子保持。

由真实密度比较和(2)，在两个实嵌入都严格有

`S1,k−S5>0`。

同时每个S1,k仍满足plus的CJ/2 determinant衰减，多项式C_k仅改变O(klogk)。

## 3. 原period完全消掉的代数数

令T1、T5为各自真正的代数finite Schur矩阵。它们满足

`T_alpha=S_alpha−xi_q J_plus`。

因此

`A_k=det(T1−T5)=det(S1−S5)∈K`，

且A_k在两个嵌入均严格正，无需假设xi_q=0。Loewner比较 `0<S1−S5<S1` 给

`log|Norm A_k|≤−CJ k²+O_q(klogk)`。                           (3)

这是一条无条件非零基线，不是原Milnor关系的另一个证明。

## 4. 完整signed bordered表示及有限处范围

A_k使用真正的signed block

`[ B1^0−B5^0   E1^T    E5^T
      E1        D1       0
      E5         0      −D5 ]`。                            (4)

它包含同一D1、D5，只需一份top row clearer C_plus；bottom使用两份原ell。故未抵扣前的实际表示为

`A_k=Z_diff/[C_plus U1 U5]`，Z_diff∈O_K，

而conditional product b1 b5的对应clearer为 `C_plus² U1 U5`。

所有仅由内部整数多项式格、lowdegree bottom行或matched反射degree产生的共同因子，在(4)同样合法；负号−D5是单位，不能使这些证书失效。它们不依赖原period关系。

若一个新的统一结构因子G也同时认证了(4)的完整Z_diff整除，则其差值clearer `C_plus U1U5/G` 必须由(3)及乘积公式支付至少CJ k²的Norm。使用完全相同G的product clearer还多一份C_plus，其Norm费用因而至少

`[60+CJ]k²+o_q(k²)`。

该结论仅约束确实同时适用于(4)的统一证书。Product分子 `Z1 Z5` 专属的共同理想、改变top整化、或利用xi_q=0取得的非统一信用不在此排除范围。特别，双prime类覆盖本身并不证明新辅助数已经有效检测原关系。
