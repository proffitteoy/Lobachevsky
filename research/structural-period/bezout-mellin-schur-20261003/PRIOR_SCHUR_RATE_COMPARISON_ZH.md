# 与已发表精确 Schur 衰减率的对照：采用更强既有常数

2026-10-03。本说明明确区分已有结论与本包的显式有理证书。原猜想及完整分母估计仍未证明。

## 1. 已有来源与应当修正的定位

仓库 2026-10-01 的 [完整 bivariate Schur rate](../BROWN_BIVARIATE_FULL_SCHUR_RATE_ZH.md) 及其[独立复核](../BROWN_BIVARIATE_FULL_SCHUR_RATE_REVIEW_ZH.md)，已经在相同 M-step 双积分空间和饱和 radical 上证明

    C_* = 4 log(2) + 16 G_Cat/pi
        ≈ 7.4375631867328817199,
    log det S_G = −C_* n² + o(n²).

其中 G_Cat=sum_(k>=0)(−1)^k/(2k+1)²。该来源明确处理了固定正权的有限阶零点、真实 corner、全部实嵌入和内部行列式带来的新素数；没有证明所需算术上界。

因此，本包的 4 log(2) 夹逼常数不是新的最优渐近率，二次衰减及其与线性其他嵌入成本相配合的现象已有更强结果。本包中较弱的初等全阶 Jacobi 夹逼本身仍正确，可作有理有限证书的独立核验；但应采用既有 C_* 作为渐近算术目标。

本包新增定位为：在已发表的原域 Bézout m=0 实际对象上，给出完全显式的有理参考 Cauchy 张量、行列式移位证书、共同因子及真实 scalar 商分母的精确核算，以及从原对象独立重建的有限算术核验。不宣称首次建立一般 Schur 二次衰减或解决其分母问题。

来源固定于提交 a213e4923a476f3ff0ffd3dced9fa65733d6f800（这些既有正文早于本包）：

- BROWN_BIVARIATE_FULL_SCHUR_RATE_ZH.md，Git blob 86a97c6a2334057cd77c4baa079f97bef89e019d，当前整文件 SHA-256 0951b815ab23735ca59f732b5b18a97ff22043f348ffa3fce22ae90d0925bdbb
- BROWN_BIVARIATE_FULL_SCHUR_RATE_REVIEW_ZH.md，Git blob 96cee2c299a1b8ad7fea4ea2b956494f5e818c3b，当前整文件 SHA-256 f0cd0b9a6c3a6e94e404b2cc0942efb9c380e8b0f611d12010d67719ba2bf288
- BROWN_BIVARIATE_PERIOD_UNIT_SPACE_ZH.md，Git blob e1fe3c68e6f5be04657146a7b75870de3aa9f23b，当前整文件 SHA-256 8cea7b76c5da547c32ed903419bdc0eac8d72234d9c0eaa51ca9724ad7d264cb

既有审查文档内部记录的 feeabce… 与 e11839… 是其历史被审版本指纹，不是上列固定提交的当前整文件指纹。本说明重新核读上列当前正文及审查论证，不能把历史指纹当成当前文件的字节校验。

## 2. 对本包真实对象的逐项适用性

沿用本包固定 M,q，令 X=x^M、Y=y^M、alpha=1/M。原密度

    rho_q(u)=R(u)²S(u)/D(u)

在每个实嵌入中均为非零非负的固定有理函数。D 是所选非平凡根单位对应的正二次因子之积，在闭区间 [0,1] 无零点；S>=1；R 非零，故 rho 只有有限多个有限阶实零点，而且有界。于是其变换后测度

    M^(−2) X^(alpha−1)Y^(alpha−1)
       rho_q((XY)^alpha) dX dY

正好满足既有来源第 2 节的权比较证明。端点 alpha>0 保证可积；R 在 0 的零点并入 X、Y 的固定幂，其他零点变为 XY=t_j。没有假设 rho 处处有正下界。

空间仍为 P_(n,n)，内部子空间仍为 (1−XY)P_(n−1,n−1)，同一整可逆 chain 基产生 2n+1 维边界。内部基采用 XY−1 而非 1−XY 只改变基向量符号，不改变 Schur 行列式。周期系数从 1 改为本包的固定正整数 lambda，不影响真实正 Gram 的渐近率；其他周期绝不因此被设为零。

因此，既有精确率适用于本包每个真实 Schur 正矩阵。单个原关系下 b_n=Gamma/Delta=det S_id>0，故

    log b_n=−C_* n²+o_(M,q)(n²).                  (1)

## 3. 同一个完全有理证书也自动获得 C_*

更直接地，将既有来源第 2–4 节的证明用于参考权 rho=1。其测度正是本包 H_n=C_n tensor C_n 对应的 dxdy；同一 Schur 补满足 S_H^(-1)=T_n。权比较只需固定 alpha>0，不需要该参考权来自一个未知原关系方向。得到

    log det T_n=C_* n²+o_M(n²).                   (2)

因此本包已有的完全有理量

    B_s=A^(2n+1)/det T_n,
    C_s=det(A I+c0 T_n)/det T_n

满足

    log B_s=−C_* n²+o_(M,q)(n²),
    log C_s=(2n+1)log c0+O_(M,q)(log n).          (3)

这不只是用一个未知渐近数替换有限证书；每阶 B_s、C_s 仍为原来可精确计算的有理数。旧的 4log(2) 全阶夹逼与更强的渐近式 (2) 相容。

## 4. 更强且仍未证明的实际分母充分条件

始终使用本包同一个 scalar 商的真实分母理想：

    N d_K(b_n)=|N_K/Q Delta|/N(Gamma,Delta).

结合 (3)，对每个固定可能关系方向，若存在 epsilon>0 及同一无界子列 n_j，使

    log N d_K(b_(n_j)) <= (C_*−epsilon)n_j²,     (4)

则完整证书 N d_K(b_n)B_s C_s^(r−1) 沿该子列趋零，与非零整数范数矛盾。

(4) 尚未证明。这里没有移植既有来源中的另一个 cofactor module 或其共体积为本包的 scalar 分母；也没有丢弃 Delta 分子的新素数。精确恒等式决定同一个对象的所有有限处费用，(2) 只加强解析侧。

原包给出的 (4log2−epsilon)n² 条件是更强、因而仍足够的旧门槛，但不应继续当作最佳已知分析目标。有限算术检查、其数值证书和既有审核哈希均无需更改。
