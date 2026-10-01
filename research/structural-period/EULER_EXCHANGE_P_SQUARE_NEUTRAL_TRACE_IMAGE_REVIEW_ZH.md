# p² neutral trace 实际输入像：独立复核

2026-10-01。结论：PASS（针对下列冻结修订）。

审查源：`EULER_EXCHANGE_P_SQUARE_NEUTRAL_TRACE_IMAGE_ZH.md`

源 SHA256：`8a218e3c794631383e39124a8447b26108f53c6625f687b90518398e23fc5628`

复核使用实际 primitive-torsion 忠实基、已审 Kubert half-mode 消除、两尺度 A/B 构造和 exchange 完整残差。初稿的结论方向正确；本次请作者明确 d 的单位指标范围，并补出 top-new 输入的精确系数，从而避免把“固定可逆算子”留为未经计算的断言。另将不同 CRT 约定间的变换准确限定为固定可逆 unit 重标，不要求其必为 doubling 的幂。

## 1. 合法零 period 与全部 half-mode

令 d 为 (Z/M)× 上有理奇系数列，p 为不整除 M 的奇素数。第一次 D_p 给 (G_d(pτ)−G_d(τ))/p。对它再施加 P_p=(pI−dilation_p)/(p−1)，逐项确得

J_d=[−pG_d+(p+1)G_d(pτ)−G_d(p²τ)]/[p(p−1)]。

第二次仍使用同一个 p 是合法的：Kubert trace 的 η 分布和 Bernoulli B₁ 分布对这时已含 p 的 conductor 仍成立，不需要第二次的 prime 与已有 conductor 互素。所有 roots 的 M 部分仍非平凡，所以不会触及 root 1 的不合适轴定义。

三个原 η 系数之和为零；无须假设 η_d=0。infinity 的线性常数对奇 dilation L 乘 L，故三个 half-mode 系数也因 −p+p(p+1)−p²=0 而消失。R 重标与完整 trace 相容，这个消失适用于每一个 R^k J_d，而不是只验证单独一行后擅自推到其轨道。

B_N=(I−2R_N)⁻¹ 是有限阶 R_N 的有理函数，A_N=−2R_NB_N，且 A_N+B_N=I。原 η 因后一恒等式保持为已知零；所有 C∞R^k J_d=0 又使 A_N/B_N 两项的剩余 half-mode 全部为零。已审两尺度 forcing 固定加上完整原 half-mode 消失，才推出原 scalar 的 C^N 固定。这里没有以 forcing 固定替代原 cocycle 核验。

## 2. top-new 的精确归一化

令 u=A_Md、v=B_Md。R 与各完整 odd trace 相容，故 Ξ_d 可以直接在旧 Taylor 域写成

H/[p(p−1)] · {−p[G_u(τ)+G_v(2τ)] +(p+1)[G_u(pτ)+G_v(2pτ)] −[G_u(p²τ)+G_v(2p²τ)]}。

使用 G=F−2F(2τ)，同时通过 mod-4 (+1,−1) 角色与 p²-new 投影的唯一项是

2 F_v(4p²τ)/[p(p−1)]。

省略共同 faithful forcing 因子 4/[(1−x)H³] 后，两次 τ 微分产生 (4p²)²，而 additive trace 满足 A_a(Lτ)=U_L(e_a)/L。因此该项精确为

[8p/(p−1)] U_(4p²)(B_Md)。

这是由原函数微分与 trace 共同给出的系数，不能只把 weight 3 当作一个猜测的 p 幂。

较低 dyadic 层的 mod-4 角色是平凡的，因此被 (+1,−1) 投影杀掉；较低 p 层是 red pullback 的 old 表示，因此被 new 投影杀掉。最高 trace 内 numerator 为偶数或被 p 整除的项也分别落在这些较低层；primitive 消元与投影等变，所以它们不能重新产生被杀掉的角色。

剩余 primitive CRT 分量在 p-local unit scaling 下不变，可写为 projective line-sum。若 M 标签取 literal numerator a mod M，投影精确为

[8p/(p−1)] eχ ⊗ t∞ ⊗ v_M(B_Md)，

其中 eχ 是 e_(1,0)+e_(3,0) 的指定 mod-4 角色投影，非零；t∞ 是点减其 p 点 fiber 平均。B_M 在 Q 上可逆，故 top-new 输入非零且 d↦该输入为单射。舍去固定非零角色因子后，源稿 J(d)=t∞⊗v_M(d′) 且 d′=B_Md 完全成立。

这一公式界定的只是 origin 输入像。它没有把该像替换成完整 group-orbit 张成的模块，也没有从 group-orbit 的维数推出自由选择所有 new 方向。

## 3. p² ambient kernel 的确存在

在 Y=P¹(Z/p²Z) 上，各 reduction fiber 有 p 个点。E_old 为 fiber 常数函数，正交投影到其补空间就是点减 fiber 平均，故 t∞ 的 1/p 系数正确。

U∞=−X_pS_p 对 affine slope x=a/b 的作用是 (3x+2)/(−2x−1)。代 x=−1+pt，模 p² 后仍等于 −1+pt，因此源稿 L_t 的 projective 点逐点固定。X 对 b 为 unit 的 affine slope 作 x↦x−2；因 2 可逆，它在全部 p² 个 affine 点上是一个轨道。因此每个 e_(L_t) 的 X 平均相同，差向量属于 Fix(U∞)∩ker P_X。

p−1 个 e_(L_t)−e_(L_0) 线性独立，且 fiber 和为零。它们全部位于 red⁻¹(−1)，而合法输入 t∞ 位于 red⁻¹(∞)。这严格证明 squarefree 单射不能沿用到此 ambient；不同 fiber 本身却不证明 exchange 残差有核或无核，因为完整 group-ring 算子可以移动输入。

## 4. 共同 level、字段与剩余条件

N=p²M 必须先固定，r、s 及有限 congruence 判断都使用这个 N。不能将本修正加到旧 pM word 后沿用旧判定。

完整 trace 表达式的 Taylor 系数仍位于指定 K=Q(ζ_M)，且只加入固定有理系数。此为所选 Taylor 字段的保留；任意多项修正相加后的最小字段、首频或费用不由本论证自动确定。实际 forcing level 是 4p²M，不能因输入参数空间较小就减少 branch 模块收费。

new 层是一个不变商/直和分量，所以把已审完整 forcing 残差作用于 J(d) 得到的 (4.1) 是严格必要条件。即使它有非零解，也仍须检查 old 层与原 F3–F5；本稿没有省略这些后续要求，也没有声称获得 scalar 固定环。

本次未发现剩余实质性缺陷。审定的是合法 p² 修正、其精确受限输入像及 ambient kernel 的位置；不审定任何 exchange 可填解、容量收益或分母改进。未修改 GitHub 内容。
