# 新顶部格与共轭 arch 因子合并后的真实分母上界

2026-10-04。对象是 MONOMIAL_SIGNED_KERNEL_ZH.md 的实际 b_q；不是冻结稀疏 parity 商，也不是有限维示范。本文合并两项已独立审定的全阶改进，并保留全部有限处。

## 1. 完整有限阶接口

取 N12，K=Q(sqrt(3))，M=12，h=6，n=Mk+1，s=2k+1。所用 source 数为 ell≤2。对固定符号选 A_i=1 或7。设

D_m=lcm(1,...,m)，
e=lcm(D_(n+h),M D_(2k))，
C=e^s D_(n+h) product_(j=1..k) D_(n+Mj+h)^2。

对每个 source，用已证的最小投影像格指数

delta_i=c_n^[A_i] c_(n+1)^[A_i]/g_(n,A_i)，
c_j^[A]=binom(2j+A−1,j)，
g_(n,A)=content(P_(n+1)^(0,A−1)(2x−1)−P_n^(0,A−1)(2x−1))。

这是正整数，1≤g_(n,A)≤2n+A+1。已证真实整化数

U_i'=delta_i^(2n) det K_i ∈O_K，
K_i=I−t_i S_(1,A_i) tensor S_(1,A_i)+S_(2,A_i) tensor S_(2,A_i)。

顶部逐行格及内部投影格在同一完整 block 中兼容，故

b_q=Z_q'/(C product_i U_i')，Z_q'∈O_K。                 (1)

所有新 U_i' 素理想，包括 cutoff 外素数，都仍在(1)中。更强的已证 joint ideal 上界仍为

d_K(b_q) | (C) Fitt_0(V)。                              (2)

本文只用(1)估其 norm，没有把(2)的剩余可见 torsion 虚构为已消失。

## 2. 每个 source 的共轭范数必须按同一 offset 配对

CONJUGATE_CHRISTOFFEL_ARCH_GAIN_ZH.md 证明，对每个固定 A_i，

log N(U_i')=4n log delta_i−c_* n^2+O_(A_i)(n)，           (3)

c_*=−integral integral log(1−x^2 y^2+x^4 y^4) dω(x)dω(y)>0。

它来自同一 source 的两个实嵌入 t_i=±sqrt(3)；即使两个不同 source 使用不同 A，(3)仍逐 source 成立。不能把不同 offset 的两个矩阵硬相乘。

有限阶版本不必用渐近式：若 lambda_j^[A] 是正交 Jacobi 乘 x 矩阵的 eigenvalues，则

log N(U_i')≤4n log delta_i
 +sum_(j,l) log(1−(lambda_j lambda_l)^2+(lambda_j lambda_l)^4)
 +(2n−1)log(10309/5184)。                               (4)

(4)只使用同一 n^2 阶 K 的 exact rank-(2n−1) 正尾项，不假定 K_+、K_- 可交换。

## 3. 真正的全 prime 二次主项

由(1)、(3)，

log N d_K(b_q)≤2log C+4n sum_i log delta_i−ell c_* n^2+O_M(n)。 (5)

固定 M 下，log C=5M k^2+o_M(k^2)，log delta_i=4n log2+O_M(log n)。因此

boxed: log N d_K(b_q)
 ≤[10M+(16ell log2−ell c_*)M^2] k^2+o_M(k^2)。          (6)

等价地，n^2 主常数是 10/M+16ell log2−ell c_*。

在真正两源 N12 方向 ell=2 时，这给

[120+(32log2−2c_*)144] k^2+o(k^2)。                     (7)

用已认证的有理下界 c_12 代入即可得到完全严格的显示 upper；其十进制系数约为3293.1211839113。原指定嵌入的 CJ=8log2+2pi≈11.8283627517，仍有巨大差距。

所以(6)是同一实际商的更好上界，不能称为已获得正预算。它准确指出下一步必须大幅控制(2)的真正 joint 可见 torsion 或改变实际辅助构造；仅继续压低有界 symbol 的粗常数不足以弥补该差额。

## 4. 证明输入与审计边界

- ROW_CLEARER_FIVE_M_THEOREM_ZH.md：逐行 c_d、同一 numerator 的因子 a^s/C、全 prime Fitting 兼容
- EXACT_PROJECTION_LATTICE_FACTOR_ZH.md：delta 的准确整指数及完整 numerator 的投影格因子
- CONJUGATE_CHRISTOFFEL_ARCH_GAIN_ZH.md：真实 det K 共轭范数的负二次主项
- 原最简正核稿：在原关系下 b_q>0、CJ 指定嵌入衰减和其它嵌入 O_q(k) 控制

(5)的有限处上界无须关系假设；只有最后试图与 CJ 合并以反证原关系时才使用该假设。权 w_i 的全部大小仍只在边界，未重新引入 q-dependent 内部 determinant。
