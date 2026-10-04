# 一个实际非零的 moving Hankel 辅助数：完整分母只有次二次规模

2026-10-03。新构造，沿用本目录全部大素数筛与延迟 period 修复。这里给的是一个具体非零代数数及其完整分母界，不再仅是 whole-germ 理想。剩余唯一未证步骤是它的足够强的全嵌入解析估计。

## 1. 明确参数和辅助数

固定 κ=ρ√3∈K=Q(√3)，取整数 B>0，使 Bκ∈O_K。令 p→∞ 遍历 p∤6B 的素数，置

N=6p²，Z=2p²，a=3p²，s=a+1。

按 ALL_PRIME_DELAYED_PERIOD_REPAIR_ZH.md 构造 H_N：筛集为所有 √Z<ℓ≤Z 的素数，延迟修复 source 的 D 是严格大于 Z 的最小2幂。写

H_N(x)=Σ_{n≥0}c_n^{(N)}xⁿ。

定义

Δ_N=det(c_{i+j}^{(N)})_{0≤i,j≤a}∈K。                       (1)

它仅使用前 N=2a jets，矩阵维数 s∼N/2。

## 2. 首个四层 p 分母给严格非零性

由于 p<√Z，p 不在筛集中。对原 Lambert 两源：

- degree≤N 的积分指标 m≤N/3=2p²，故 v_p(m)≤2
- E 源 m=p² 在 degree a=3p² 的首次贡献为 χ₋₄(p²)/p⁴=1/p⁴
- C 源的四层 p 分母最早在 degree4p²>a
- 其它带有 v_p(m)=2 的 E 指标或展开项也不早于 a，且在 a 处只有上述唯一项

所以原 h₀ 的前 N coefficients 乘 p⁴后 p 整；degree<a 时全部模p为0，在a处恰为1。

对任意筛素数 ℓ>√Z，系数 ℓ⁻² 是 p-unit。其 source 若要取得四层 p 分母，须积分指标被 p² 整除，首阶至少3ℓp²>N。其 m=p 项至多两层，乘 p⁴ 后仍模p为0。修复项首阶3D>N，不进入这个窗口；其系数亦 p 整，因为 c_N 的分母只来自筛集。

因此对修复后的 h_N 仍有完全相同的结论。乘 F∈1+xZ[[x]]，并进行 q(x)∈x+x²Z[[x]] 的整数可逆坐标代换，不改变一个缩放级数的首个模p非零项。故对于 K 中所有 𝔭|p，

p⁴ c_n^{(N)}∈O_{K,𝔭} (0≤n≤N)，
p⁴ c_n^{(N)}≡0 mod𝔭 (n<a)，
p⁴ c_a^{(N)}≡1 mod𝔭。                                    (2)

将(1)的每一行乘 p⁴。所得矩阵在反对角线之前全0，反对角线上全1。因此

p^{4s}Δ_N≡(−1)^{a(a+1)/2} mod𝔭。                         (3)

特别是

Δ_N≠0，v_𝔭(Δ_N)=−4s，所有𝔭|p。                          (4)

p>3 在 K 中未分歧，故这里 normalized valuation 满足 v_𝔭(p)=1。(3)也可作为不依赖归一化的陈述。

这项非零性不依赖任何 period 关系，不依赖 holonomic order，不要求辨认全部 target monodromy orbit，也不依赖数值 determinant 计算。

## 3. 这个具体代数数的完整算术费用

令

L_N=∏_{ℓ≤√Z}ℓ^{floor(log_ℓZ)}。

已证 log L_N=O(√N)，且

B L_N² c_n^{(N)}∈O_K，0≤n≤N。

因此真正的代数整数为

I_N=(B L_N²)^s Δ_N ∈O_K\{0}。                            (5)

数域两嵌入全部包含在(5)中；没有遗漏 κ 的固定分母或一个 determinant numerator。明确有

log |N_{K/Q}((B L_N²)^s)|=2s(log B+2log L_N)
 =O(N^{3/2})=o(N²)。                                      (6)

还可给这个明确 clearer 的主项：拆层式中 j=1、2 各贡献 θ(√Z)，j≥3 为 o(√Z)，所以 log L_N=2√Z+o(√Z)。于是(6)精确为 (4/√3)N^{3/2}+o(N^{3/2})。这是所选清分母因子的大小，不声称 Δ_N 的最小分母也达到这个值。

所以非零整数范数给真实 product-formula 下界

Σ_{σ:K→R}log|σ(Δ_N)| ≥−2s(log B+2log L_N)
 =−O(N^{3/2})。                                           (7)

这不是某个未知 Γ/Δ 的共同理想上界；Δ_N 本身就是指定的最终辅助标量，其完整分母已由(5)清除。

## 4. 尚需支付的解析步骤，被缩成一条精确不等式

如果在假设 G=κL 下，能够沿同一素数序列证明某个 c>0 满足

Σ_{σ:K→R}log|σ(Δ_N)|≤−cN²+o(N²)，                        (8)

那么(7)与(8)矛盾，因而排除该 κ。更弱，若右侧≤−(4/√3+ε)N^{3/2}（某个固定ε>0）也足够，常数与(6)的明确 clearer 相配。

目前没有证明(8)。它不能由“原 q-disk 范数一致”推出，因为 Hankel 系数在 x 坐标中，且 target 的真实分歧及其他 sheets 仍在变化。也不能仅凭单个 Blaschke 模型的 E 不变，把一个未验证的全局 lift 套进 Hankel determinant 积分公式。

正向的结构改善是：(4)已经提供 s∼N/2 的实际非零 finite-jet minor，故完整 local monodromy rank∼N²/logN 并不是一切 finite-jet 方法都必须支付的恢复维数。本构造确实避开了“先恢复整个 orbit”这条限制。

## 5. 与单层 height 转移的关系

修复系数 c_N 的大分母直到 degree3D>N 才出现。辅助数(1)严格只用前N jets，所以(5)没有漏掉这一费用：该系数根本不参与(1)。如果后续解析构造需要 degree≥3D，则必须重新计算算术界，不能延用(6)。

因此(8)必须真正针对当前(1)，而不是一个需要更长 Taylor 前缀的新 determinant。真实 target ramification仍为 2D∏_{√Z<ℓ≤Z}ℓ，指数为 exp(N/3+o(N))；已有模型只证明局部分歧不自动增添 CDT 能量，未证明其余全局解析接口。

## 6. 精确回归检查

check_moving_hankel.py 对 p=5、7、11，直接以两字符有理数对生成到 N=6p² 的完整 moving q-series，检查全部 coefficient 的 p⁴ 整性、首非零位置a、反对角单位和具体共同分母整性。坐标/整数unit部分由(2)的形式三角引理全阶证明，不通过浮点 determinant 取样代替。
