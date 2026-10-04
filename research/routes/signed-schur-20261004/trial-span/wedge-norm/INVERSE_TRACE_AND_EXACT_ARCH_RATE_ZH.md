# 实际小内部 Gram 的精确二次 Arch 率：固定阶逆边界恢复

2026-10-04。只研究已冻结的同一 integer-Jacobi 小内部族，不改变辅助数或冻结文件。本文补全新 Legendre-tail 上界的反向不等式，证明其二次主项已经精确。它没有给出最终 Schur 分母的下界；完整分子与分母仍可能共同约消。

## 1. 主结论

沿用 `INTEGER_JACOBI_COMMON_INTERIOR_ZH.md` 的 N12、固定非零整数 q、k≥2、s=2k+1、真实共同密度 rho_q 与原整数内部 Gram D。记

`C_J=8 log 2+2 pi`。

则对每个实嵌入 sigma，

`log det D_sigma = 2 Σ_j log lambda_j −4 log 2·k²+O_q(k log(k+1))`，       (1)

因而

`log |Norm_(K/Q) det D| = (2 C_J−8 log 2)k²+O_q(k log(k+1))`。             (2)

这里两 embedding 的密度始终严格正。式(2)是实际有理代数矩阵 D 的 Arch 大小，不是某个可任选的整数 clearer。

更精确，令 W=|q_1|+|q_5|。每个 source 均有 `u^6/4≤u^a/Q_(±sqrt3)(u)≤4`，所以 `XY/4≤rho_sigma/W≤4`，两个 embedding 和全部 sign patterns 共用同一比较常数。以下证明遂给完全一致的量词

`log|Norm detD(q)|=2s log W+(2CJ−8log2)k²+O(klog(k+1))`，

误差常数与非零整数q无关。该式显式支付移动q的大小，没有把它藏在O_q中。

结合已证逐行顶部 clearer、下方 ell_k 与已审 high-prime 因子 F，同一个实际 b 的完整全素数上界为

`log Norm den(b) ≤ [300+2 C_J−8 log 2]k²+o_q(k²)`
`                 =318.11154805883876… k²+o_q(k²)`。                      (3)

解析率仍为11.82836275165915。式(2)说明，保持此 D 与当前完整整化公式，仅把 det D 的 Arch 估计继续做紧不会再产生二次规模收益。新的完整 Γ/Δ 共同约消、不同整化以及不同内部空间均未被排除。

## 2. 统一的多项式范数比较

写 X=x^6、Y=y^6。对任意 degree_X、degree_Y≤n 的实多项式 f，两个嵌入各有

`||f||_(rho) ≤ C_q ||f||_infty`，
`||f||_infty ≤ C_q (n+1)^(7/3) ||f||_(rho)`。                            (4)

第二式只需一个安全的多项式幂，7/3并非本研究要优化的常数。证明如下：Q_(±sqrt3)(u)≤4，且任一非零 source 的指数是0或6，所以在[0,1]²上 rho_q(xy)≥c_q XY。换元后

`rho_q dxdy ≥ c'_q X^(1/6)Y^(1/6)dX dY`。

一元 Markov 界在每个坐标给 `||∂_X f||∞,||∂_Y f||∞≤2n²||f||∞`。在最大点选一个向方形内部的边长 `epsilon=1/[8(n+1)²]` 小矩形，整个矩形上 |f|≥||f||∞/2。每条长度 epsilon 的区间上 `∫X^(1/6)dX≥(6/7)epsilon^(7/6)`，即得(4)。这也覆盖全负 q 导致轴上密度为零的情形，不需要额外假设有正号 source。

对边界多项式，把参考 measure 改成 `da db`、a=X²、b=Y² 后也有类似多项式范数等价。因此实际边界 Gram 与参考 uniform-square Gram 在 Loewner 次序中相差至多 `(k+1)^(±C)`。

## 3. Plus sector 的固定阶恢复

设 N=2k、lambda=N(N+1)。定义

`D_X=X(1−X²)∂_XX+(1−2X²)∂_X`，D_Y交换变量，
`A_lambda=D_X+D_Y+lambda(X+Y)`。

已证的 Jacobi 方程给 `A_lambda P=0` 对整个 plus eigenspace 成立。任意 plus 归一化修正可写成

`g=B−P`，`B=b0+f(X)+f(Y)`，f为偶多项式，f(0)=0。

于是 `A_lambda g=A_lambda B`。令 R=A_lambda g，直接微分得到

`∂_X∂_Y R(X,0)=lambda f'(X)`，
`∂_X R(0,0)=lambda b0+2 f''(0)`。                                      (5)

第一式利用f'(0)=0。式(5)从g的至多5阶导数恢复f与b0。A_lambda系数为O(k²)，固定阶 Markov 界遂给

`||B||∞≤C(k+1)^C ||g||∞`。                                             (6)

这里是真实函数范数恢复，不是系数矩阵的非零 determinant 或未经控制的 condition number。

## 4. Minus sector 的恢复：复数点只离实区间 O(1/k)

现在 K=k−1≥1，N=2K，lambda=N(N+1)，A1=X²−Y²。任意 minus 归一化修正精确写为

`g=B−A1 P=A1(H−P)`，
`B=F(X)−F(Y)`，`H=[F(X)−F(Y)]/(X²−Y²)`，                               (7)

其中F偶、F(0)=0、degree F≤2k；P属于K对应的同一Jacobi eigenspace。这里包含实际稀疏边界 `A_(j+1)−A_(j−1)`，没有把原minus误写成A1乘plus修正。

先置h=g/A1。此除法在范数上只花多项式因子：

- `q1=g/(X−Y)` 的sup不超过 `||∂_X g||∞`，由沿连接X与Y的积分差商公式
- q1是奇总次数多项式，q1(0,0)=0；沿径向线段积分给 `||q1/(X+Y)||∞≤max(||∂_X q1||∞,||∂_Y q1||∞)`

故 `||h||∞≤C(k+1)^4||g||∞`。

令R=A_lambda h=A_lambda H，定义

`h0(X)=H(X,0)=F(X)/X²`，`S(X)=∂_Y R(X,0)`。

H的Y²系数恰 `(h0(X)−h0(0))/X²`，而D_Y对这一系数贡献4Y。因此全阶精确有

`S(X)=lambda h0(X)+4[h0(X)−h0(0)]/X²`，
`(lambda X²+4)h0(X)=X² S(X)+4h0(0)`。                                  (8)

S是次数≤N的偶多项式。取 `z*=2i/sqrt(lambda)`，多项式身份(8)给

`h0(0)=S(z*)/lambda`。                                                 (9)

这一步没有把复点值免费当实范数。把S在[-1,1]展开为Chebyshev多项式：系数绝对值≤2||S||∞。由

`|T_j(i t)|≤exp(j asinh t)`，
`N asinh(2/sqrt(N(N+1)))≤2`，

得到 `|S(z*)|≤2(N+1)e²||S||∞`。因S偶，[-1,1]的sup等于[0,1]的sup。回到实X∈[0,1]，(8)(9)给

`||h0||∞≤[1+2(N+1)e²]||S||∞/lambda`。

又 `||B||∞≤2||F||∞≤2||h0||∞`；S由h经固定三阶微分和O(k²)系数取得。合并除A1与Markov，仍得(6)。这闭合整个实际minus sector，而不是只检测最高两个系数。

## 5. 从恢复估计到实际 determinant 等价

rho_q只依赖xy，故plus和minus在两个嵌入都正交。设T把任意边界线性组合B送到同系数的归一化内部修正g_j/lambda_j。第3、4节及(4)给

`||B||_(rho)≤C_q(k+1)^C||T B||_(rho)`。                                 (10)

反向 `||T B||_(rho)≤C_q(k+1)^C||B||_(rho)` 来自同目录已证的 Legendre-tail 定理：把边界换成 shifted Legendre 基后，真实P/lambda误差每列均只有多项式范数；该参考基的实际Gram也只相差多项式因子。于是归一化内部Gram D_norm与实际边界Gram G_beta满足

`C_q^−1(k+1)^−C G_beta ≤D_norm≤C_q(k+1)^C G_beta`。                      (11)

维数s=2k+1，所以 `log detD_norm=log detG_beta+O_q(klog(k+1))`。

在uniform a,b方形中，原B=(1,a,…,a^k,b,…,b^k)减掉均值后分为1及两个相同Hilbert covariance块，

`det G_B=[det(1/(i+j+1))_(i,j=0)^k]^2`。

Cauchy乘积式与Stirling给 `logdetG_B=−4log2·k²+O(klogk)`。稀疏beta的换基 determinant为2^k，只改O(k)。由(4)的参考范数比较，同一二次率适用于实际rho_q。乘回lambda并对两个embedding求和，即得(1)(2)。

## 6. 范围

- 本文的逆恢复是全阶固定微分阶数估计，常数只依赖固定q
- 二次精确率属于当前实际内部determinant；没有把它等同最终分母理想
- 318.111548仍是完整upper，未知共同约消仍可能大幅改善它
- 旧primitive指数的次二次结论与本文一致，但两者逻辑独立：一个控制整数格指数，一个控制实际Arch determinant
