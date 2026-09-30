# kernel 小余式的识别：整步 P_a 与半步交替符号

同一原始本原族：[完整大素数算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)、[系数理想](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)、[kernel降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md)、[分类](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md)、[子集第二份密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)、[外侧第一层判据](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)。各稿有对应独立审定；第一份完整密度及全范数净量仍开放。

2026-09-30。独立补充，已通过独立审读，见 [PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_REVIEW_ZH.md](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_REVIEW_ZH.md)。依 KERNEL_SECTOR_CARTIER 的定义，保留其前置结论。

## 0. 可执行分类

在前稿记号下，a=floor(n/p)、δ=1_{n modp>(p−1)/2}、H=floor(m_n/p)。

1. δ=0 时小余式恰为原来较小阶 P_a，kernel 条件就是 H≥m_a，其中 deg Q_a=2m_a；约定 P_0=0、m_0=0
2. δ=1 时小余式在特征零恰有 degree 2(R+1)(a+1)−1。因此对有界 n/p，排除有限个固定 leading coefficient 坏素数后，整个 δ=1 扇区均不在 kernel 中

第2点不是 raw A 的赋值结论；非kernel 首项仍须完整边界合成。

## 1. 偶长度截断就是已知 P_a

δ=0 时 E=2a，小模为 f^{2a+1}(X²−4)^a。V_{2a} 正是已审截断 log 的 inverse-average 多项式，首一取余恰给 P_a。

P_a 非零时 degree=2m_a−1，所以前稿 g≤2H−1 等价于 H≥m_a。a=0 的截断为空，kernel 自动成立。

在这些区间，降度后的低权重是原 F_a 乘 (x²+y²)^{H−m_a}。因此其代数项还可写为

A[H,P_a]=A_a−Σ_{j=0}^{H−m_a−1} s_θ^{-1}∫_{T_θ}(x²+y²)^jF_a(x,y)dxdy。

所有新增矩均为固定 degree 的纯代数 simplex 矩。

## 2. 奇长度截断的端点 jets

令 E=2a+1，P^*=V_E mod [f^{2a+2}(X²−4)^{a+1}]。

临时 V_E 在每个内部网格点的 log 误差至少为 O((z−ζ)^{E+1})；在 z=±1 因除以 z−z^{-1}，未平均误差为 O((z∓1)^E)。逆对称平均后是 X 的解析函数，其 z 端点零阶必须为偶数，所以误差至少 E+1=2a+2，对应 X 端点的 a+1 个 jets。

首一取余保留这些 jets，故 P^* 在 f 的根取值0，并且

Q^*=1+𝒟(P^*) 被 (X²−4)^{a+1} f^{2a+1} 整除。

其 degree≤2(R+1)(a+1)。写

Q^*=(X²−4)^{a+1} f^{2a+1} S^*，degree S^*≤R。

## 3. 完整区间条件强制商最高项非零

由 P^*(a_i)=0 与端点 sqrt(4−X²) 为0，每个相邻根区间 I_i 的圆周积分均精确为

∫_{I_i} Q^*(X)dX/sqrt(4−X²)=∫_{I_i}dX/sqrt(4−X²)=ℓ_i>0。

在所有 I_i 上，(X²−4)^{a+1} 的符号固定，f^{2a+1} 的符号在相邻区间交替。于是每个 I_i 内必存在一点 x_i，使 S^*(x_i) 具有相应交替符号。连续性在每对相邻 x_i,x_{i+1} 之间给一个根，共至少 R 个互异根。

因此 degree S^*=R，不可能低于 R。于是

deg Q^*=2(R+1)(a+1)，deg P^*=2(R+1)(a+1)−1。

这里没有使用 Q^* 逐点正性；只使用每个完整区间的积分为正。

## 4. 对大素数区间的精确后果

δ=1 时 n≤(a+1)p−1，m_n≤(R+1)n+R/2，因此

m_n<(R+1)(a+1)p，H≤(R+1)(a+1)−1。

而 g=2(R+1)(a+1)−1，所以 g>2H−1，kernel 判据失败。

要从特征零 degree 传到 modp，必须排除 P^* 最高系数的素数因子。这只在有界 a 的有限族中给统一有限坏素数集；不对无界 a 偷用同一个有限集。δ=0 的 P_a 亦按同样规则保留其真实最高次数。

这给同一本原族有界 n/p 上的明确 kernel/nonkernel 分类。但它仍只决定能否应用前稿完整 Cartier 降度；首项为零后的单层分布，以及 nonkernel 扇区的有限域完整和，均未在此解决。
