# 单角 tensor 与实际 trace extension 独立审读

2026-10-01。审读源 PRIMITIVE_SINGLE_ANGLE_TENSOR_EXT_ZH.md，SHA256 cc74789bfc5277ca60cb8b91b18c012dc68883a624998731b5e0b4c0f863e002；仅首段状态和审稿链接修订后的终源 5fb8176003e68797718c143d7f731795af5c34700aaf846a8f11d261bd2fc183 已读回核准。核对依赖：圈 char0/Mellin 桥、ordinary Ind 不可约、ordinary finite-field Katz 终稿及其审稿、原 INTEGER_ORBIT_EXT 的 residue 与整数 pole 证明。本文所列单角结论通过，边界见末节。

## 1. 群与同一差分对象

ordinary 对象逐项满足已审 general fixed-tensor specialization 与 Mellin Serre 商证明的输入：有限覆盖的有理 Betti 模型、简单 middle extension、良好有限域完整 GL_R、同一 Aomoto/Mellin 维数。固定 κ 的 rank-one 因子包括在 H 内，没有先改变对象再用原矩阵。

共同 PV 群的两投影满射，derived Lie algebra 是 sl_(2r) 与 sl_(r+1) 的 subdirect product。r≥2 时两简单 Lie algebra 不同构，Goursat 迫其全直积；由 Lie algebra 得共同群包含连通 SL_(2r)×SL_(r+1)。不要求共同群先连通。标准外 tensor 不可约，故同一 ordinary⊗circle-dual 差分模简单。r=1 的例外确不能由本证明排除。

## 2. 实际列与求值 kernel

原完整有界 chord lobe 的两个端点是 H 的零点，普通多项式 exact 的积分边界在充分大整数 n 时消失；全弦 [0,1] 同样成立。故 I^B 与 s 的乘积列确满足原 Q=C_a^T⊗A_+^(-1)，不是另一个抽象解。

I_0^B>0，s(n)非零且坐标数有限，因此所得 Seq(C) morphism 非零。简单性才给全部 rational-tail kernel 为零；逐 n 的非零性本身没有被当成线性无关性。

终修 §2 的公式(2.0) 明确了 J_B 的角积分上下限、同一径向 F_(dn+r) 及归一化。内部边界的 fW^n𝒬 因子在根处消失，初始角点由 W^n 消失，所以限制到完整 lobe 后仍有同一 η。子 lobe 对应自己的固定 base period 通道，不等同完整单角的 Λ 值。

## 3. 非分裂与增广实际列

原 pole 证明在扩常数到 C 后仍有效：η 的真实 de Rham principal part 不因扩常数消失，Q 在整数轨道的 regular/invertible 条件不变，最大/最小 pole 反证适用于 C(n) 解。因此原 K(n) 无 section 的结论没有被无理由升级。

增广求值 kernel 与简单 tensor 子模交为零；若 kernel 非零，它向平凡 quotient 的单射必为同构，立即给 section，矛盾。由此实际增广列忠实。η 非零又使 j 的 cyclic 闭包含整个简单 tensor，再覆盖平凡 quotient，故闭包是全 extension，维数 2r(r+1)+1。

任意有限 rational-shift 算子若杀掉实际 J_B，忠实性把等式提升至形式 extension，再投影到平凡 quotient 得 L(1)=0。该结论及最小阶数正确。

## 4. 严格范围

结论仅覆盖 M=2^k≥16 的一个固定本原角、全弦或明确定义的完整有界 lobe。它未认证将不同 Cramer 行按相同指数合并的实际 bad-rate 群，也未认证不同角的有理 q 组合。M=8 不在本证明内。

本稿证明了一个此前缺失的单角周期求值接口，同时给该序列精确 annihilation 的限制；没有新增小误差、分母理想改善、全范数负净量或主猜想证明。
