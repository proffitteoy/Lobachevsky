# 多角 projective 分离独立审读

2026-10-01。初审源 PRIMITIVE_PROJECTIVE_SEPARATION_ZH.md，SHA256 48a69d1c90ac90b226d12f5ea218f1131a4731c9f5df45f8e8fd95486b45141e；修订源 b1c8960713901daa2b32e7bad814ae0852a37230873f7ca12d0a182f0b5858c5 已读回，square pullback 中 κ_a 尺度的吸收已明确。仅审定标识和链接终修的源 309810ec93b5d5d5096dd1ddd721b750f0a781e403fb68cacd2ce20c42fdd7fe 已读回核准。主链通过。

## 1. rank-one 与有限覆盖链

原 ordinary determinant 的完整 n 因子各角相同。取 determinant 后，各 finite shift orbit 的 divisor 总和迫 rank-one 系数各轨道总和为零。有限整数 divisor 序列的 telescoping 确能构造 C(n) 内 gauge，使其剩下非零常数；不需要提取有理函数的 R 次根。

已审 Mellin Serre 商 full faithfulness 及 int 代表的 Hom 同一性，将常数 shift 变为真实 t-dilation 同构。square pullback 的两个 deleted S_e 标准块不可约且彼此不同构，所以只能相互配对。修订稿已将原 H_a=κ_a g_a² 的尺度明确写作 s/√κ_a；固定非零尺度吸收进配对用的 α，不改变后续根 affine invariant。

标准 character 恢复 transposition 类；e≥5 时大小 e−1 的两两不对易最大集合为自然顶点 stars，e=3 的共轭作用单独闭合。故等价的 deleted 标准局部系统恢复自然 degree-e cover，而不只是线性表示。唯一∞纤维进一步迫源 P¹ 同构为 affine；根中心矩 invariant 必相同。

## 2. 符号与 Galois 的独立核算

独立从正文 top3 coefficients 和 Newton identities 重算 μ₂、μ₃，结果与(4.3)逐项一致。再独立构造 A_R、B_R、star 多项式及 D_R，得到 q¹² 首项

−2(R+1)²(2R⁴−4R³+2R−1)。

对 R=2、4、8，独立按 ε_j=(1,−1,−1,1) 周期构造首一 P_R 并计算精确余式，与正文三个显示式完全相同。计算仅核这些恒等式和三个必要小次数例外，无限部分来自 degree12<R 的严格代数论证。

K 的循环2群、唯一 order2 作用 q↦−1/q、以及非固定元素生成全 K 的论证正确。对一般角的 i 共轭符号已完整保留；未将所有物理正 cot 值无条件认作 q 的共轭。二阶矩真实正性排除了分母零点。因而 J 的共轭确两两不同，足以排除不同角的 affine cover 等价。

## 3. dual 与范围

完整 determinant 的0、1/2轨道各 degree R，其他2e−2个轨道各 degree−1。dual-twist 在任一后者轨道迫 R 整除2，故 R≥4不可能。R=2 使用 rank2 dual 的 determinant twist 等式回到已排除的标准 twist。此论证没有只看整数轨道。

因此不同角 ordinary C(n) 模不互为 rank-one twist 或 dual-twist。该结果本身尚未证明多因子共同群、任意 q 实际求值、全部 rate 群的非消失或算术范数阈值；这些后续推论必须另行写出并核验。
