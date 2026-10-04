# 真实低空间的三角对角：次数 r 的谱多项式与 plus 三项递推

2026-10-04。接 `EXACT_GREEN_TRANSFER_AND_NONCANCELLATION_ZH.md` 的真实 Omega_r，N=2k、n+r=2N、0<=r<k。只研究该实际 bulk 在有限 low 初值空间上的三角对角，保留原端点及顶部有限 rank 项。没有由对角单位自动推出完整 Q 单位或新的分母预算。

## 1. 最低次数对角的准确公式，plus/minus 均适用

令 M=N（plus）或 M=N-2（minus）。原 L_M 对 Y^beta 的最低次数项为 `beta² Y^(beta-1)`；其 T_n 转置的最低项为 `(beta-n-1)²Y^(beta-1)`。记

`c_a=1/[a!(-2M)_a]`，
`kappa_0=w_-`，`kappa_l=(w_+-w_-)(-1)^(l-1)`（l>=1）。

在 Omega_r 的 l+a+b=r 项中，最低次数系数精确为

`kappa_l c_a c_b (-beta)_b² (beta-2N)_a²`。

理由是原 D_b 的 b 次下降产生 `(-beta)_b²`；乘 Y^(-l) 后，转置的 a 次下降从 beta-b-l 开始。由 n+r=2N，其乘积恰为 `(beta-2N)_a²`。minus 的 `Y² A_(a-2)` 最低次数比主项高4，因此不影响此最低对角；它仍影响其它带内系数，不能在整个算子中省去。

故 `Y^r Omega_r(Y^beta)` 的 Y^beta 对角为

`d_r(beta)=[z^r] (w_+z+w_-)/(1+z)`
`             * F(beta-2N,beta-2N;-2M;z)`
`             * F(-beta,-beta;-2M;z)`。                 (1)

此处 F 仅表示取到 z^r 的有限超几何系数。虽然 -2M 是非正整数，所有所用 `(−2M)_a`、a<=r 均非零且在当前高 prime 带为单位；不调用未定义的完整非终止函数。

## 2. 谱变量平方上的精确 degree 与可选单位主 minor

将 beta 换成 2N-beta，(1) 的两个 F 交换。因此 d_r 对 `gamma=N-beta` 是偶多项式。每项的 beta 次数至多2(a+b)<=2r，所以

`d_r(beta)=P_r((N-beta)²)`，`deg P_r<=r`。

最高 beta^(2r) 项只能来自 l=0。其系数由终止 Chu–Vandermonde 求和为

`LC(P_r)=w_- (-4M+r-1)_r/[r!(-2M)_r²]`。              (2)

该正是已审 Omega_r 最高微分阶的常数因子。在 p>18k+6 且 p不整除w_- 时，所有 numerator/denominator 因子都非零且绝对值<p。因此 P_r 在 F_p 上的次数**恰为 r**。

实际 plus 初值是 beta=N-2h，其谱节点为4h²；minus 初值是 beta=N-2-2h，其谱节点为4(h+1)²。这些 low 节点在每个 sector 内互异：可能的平方差分解中，两个线性因子绝对值都<=4k<p。

所以每个 sector 至多 r 个实际 low 节点使三角对角为0。对 `Y^r Omega_r` 压到连续 even low 单项式空间所得到的三角矩阵 T_LL，删去这些零对角坐标后，相应主 minor 精确为其单位对角的乘积。因此存在显式的至少 `dim(L)-r` 阶 p-unit 主 minor。

这是一项可用于进一步 unit-Schur 消元的构造性输入，不是额外共同整除下界。真实 bulk 还通过高 even 节点产生有限 rank 项，Green 端点及原 top Schur 项也全部必须保留。零对角数上界不能替代实际完整矩阵的 rank。

## 3. Plus 的谱多项式不必经二重卷积生成

plus 取 c=-2N、gamma=N-beta。定义

`H(z)=F(beta-2N,beta-2N;c;z)F(-beta,-beta;c;z)=sum_j H_j z^j`。

Euler 变换给（只在合法截断阶数上专门化）

`H(z)=(1-z)^(2N-2beta) F(-beta,-beta;c;z)^2`。

置 `v=(1-z)^(N-beta) F(-beta,-beta;c;z)`，所以 H=v²。对标准 Gauss 方程作这一显式 gauge 后得到

`z(1-z)v''+[c-(c+1)z]v' -[c²/4+gamma²/(1-z)]v=0`。    (3)

第一导数系数已与 gamma 无关。若 v''+p v'+qv=0，则直接微分 H=v² 给

`H'''+3pH''+(p'+4q+2p²)H'+(2q'+4pq)H=0`。

代入 (3)、清除分母并取 z^j 系数，得到精确三项递推

`(j+1)(j+c)(j+2c-1) H_(j+1)`
` -(2j+2c-1)[j(j+2c-1)+c²/2+2gamma²] H_j`
` +(j+c-1)^3 H_(j-1)=0`，                            (4)

其中 H_0=1，H_-1=0。特别 H_1=c/2+2gamma²/c。

对当前所需 j<r<k，(4) 的前导除数非零，其各整数因子绝对值<=8k+1<p，因此该三项递推可直接在 F_p 中使用，未引入新坏 prime。

最后由 (1)

`d_r=w_- H_r+(w_+-w_-) sum_(l=1)^r (-1)^(l-1)H_(r-l)`。 (5)

这给 plus 的真实三角对角一个 O(r) 步、degree r 的谱递推。minus 的双 F 参数不同，不能直接套(4)；但其 (1)(2) 和至多 r 个零节点的结论完整成立。

## 4. 已核 primary source 与证明范围

- Euler 变换：[DLMF 15.8.1](https://dlmf.nist.gov/15.8.E1)。原式可先在通用参数成立，再按前 r 个有理系数专门化，避免非正整数 c 的完整函数问题。
- 终止求和：[DLMF 15.4.24](https://dlmf.nist.gov/15.4.E24)。本稿 (2) 的代入与 Green 主稿完全相同。
- (3)(4) 的 gauge、symmetric-square 微分及系数提取在本稿明确给出，不依赖数值猜测。

没有 prime/rank 扫描，也没有从固定节点测试推出全阶结果。当前证实的是实际有限 low 空间的可选单位三角部分；完整 Cauchy/端点/top 耦合还没有产生新的二次分母抵扣。

配套 `check_spectral_diagonal.py` 在 core3 对通用符号 c、gamma 核四个固定递推身份（j0…3）、三个完整 symmetric-square ODE 系数及 r3 的最高谱系数，全通过。没有选 k、prime 或计算矩阵 rank；结果在 `SPECTRAL_DIAGONAL_CHECKS.json`。
