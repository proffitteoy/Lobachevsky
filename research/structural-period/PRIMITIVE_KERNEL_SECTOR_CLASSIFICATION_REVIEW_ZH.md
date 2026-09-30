# kernel 扇区整步／半步分类：独立审定

同一原始本原族：[完整大素数算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)、[系数理想](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)、[kernel降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md)、[分类](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md)、[子集第二份密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)、[外侧第一层判据](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)。各稿有对应独立审定；第一份完整密度及全范数净量仍开放。

2026-09-30。全文 §§0–4 数学通过，依赖已独立核准的 KERNEL_SECTOR_CARTIER。结论是能否应用降度的分类，不是非kernel 扇区的 raw A 赋值结论。

## 1. 偶长度截断

δ=0 时 E=2a，小模 f^{2a+1}(X²−4)^a 与已审截断 log 构造完全相同，因此唯一余式正是 P_a。非零时 D 的特征零最高项不消失，deg P_a=2m_a−1。排除其固定最高系数坏素数后，kernel 门槛等价于 H≥m_a；a=0 时 P_0=0，单独约定正确。

低权重只是原 F_a 乘径向 (x²+y²)^{H−m_a}。用 (T^k−1)/(1−T)=−Σ_{j<k}T^j，立即得到正文代数项的负号和有限 simplex 矩修正；没有改变 period 系数1。

## 2. 奇长度的端点与内点 jets

E=2a+1。内部 log 截断误差为局部 z 阶至少 E+1，因内部 z↦X 是局部可逆，得到相应 X jets。端点除以 z−z^{-1} 最多损失一阶，未平均误差至少 E；其目标局部 primitive 本身在 z↦z^{-1} 下不变，所以逆对称平均后的误差是 X 的解析函数。

X−2（或 X+2）在 z=1（或−1）具有二阶零。因此非零误差的 z 零阶必须为偶数，奇数 E 的下界自动升至 E+1=2a+2，正好给 a+1 个端点 X jets。首一取余模在内点重数2a+2、端点重数a+1，保留这些条件。

D 在内点最多降低一阶，在端点因 4−X² 的零不降低阶，所以 Q*=1+D(P*) 被 (X²−4)^{a+1}f^{2a+1} 整除。原模 degree=2(R+1)(a+1)，且 P* 为奇，故 deg Q*≤该 degree，商 S* 的次数≤R。

## 3. 完整区间积分迫最高次数

恒等式 D(P)/sqrt(4−X²)=−∂X[sqrt(4−X²)P] 使每个相邻根区间的 Q* 积分恰为 ℓ_i>0：内端点 P*=0，外端点平方根为0，所有边界项均消失。

(X²−4)^{a+1} 的符号在全内部固定，f^{2a+1} 在相邻区间交替。所以每个区间内 S* 至少在一点具有对应交替符号。依次选择这些点，在相邻点之间至少有一个不同实零，共 R 个。因此 deg S*=R，继而 deg P*=2(R+1)(a+1)−1。此论证没有使用 Q* 逐点非负性。

## 4. 大素数分类边界

δ=1 时 n≤(a+1)p−1，而 m_n≤(R+1)n+R/2，所以

m_n≤(R+1)(a+1)p−(R+1)+R/2<(R+1)(a+1)p。

故 H≤(R+1)(a+1)−1，严格低于半步余式的 degree 门槛。特征零最高系数非零仅在有界 a 的有限小族上提供统一有限坏素数集；正文没有对无界 a 偷用同一集合。

结论：在上述坏素数排除后，δ=0 的 kernel 条件恰 H≥m_a，δ=1 全部 nonkernel。实际首层的完整方向非零、nonkernel 的压缩和单层密度仍需另证。

数学审读版本 SHA256：30667d5bfc4dcb4bd9b329b2207823e94314b0b67fd6b39a08f997e589938b58。

最终读回：正文仅更新审定状态和审稿链接，公式与证明未改。最终正文 SHA256：6defe7a8a6b5e84a85d621b280f67ffd096213f37816c9b709b9c97422c164cd。全文通过并冻结。
