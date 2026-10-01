# 真正去掉最高齐次通道之后：对称幂算子的全 M 实测定理

2026-10-01。已通过独立审定，见 [TENSOR_SYMMETRIC_POWER_TEST_REVIEW_ZH.md](TENSOR_SYMMETRIC_POWER_TEST_REVIEW_ZH.md)。对象是具体 Q(t) 算子作用实际 Norm；不是有限 M 扫描。使用 canonical 满平移群，系数域及证明见 TENSOR_FORMAL_SINGLE_RELATION_ZH.md §1。

## 0. 结果

令 q≠0 为 primitive 圆分有理方向，K=Q(ζ_M)，d=[K:Q]≥2，B=(B_a)_a，

Φ(X)=∏_{σ∈Gal(K/Q)} (R_σ q)·X，F=Φ(B)∈Q[[t]]。

取 P_d 为 Legendre 方程的 d 次对称幂标量算子，其阶 d+1，恰好消去 SymᵈV。它是去掉主 REPORT 所指出最高 period 通道的最自然具体候选。

本稿证明：

- P_dF 非零、非代数；
- 它的实际 period 核恰为 S=(span_C{R_σ q})^⊥；
- 因此 P_dF 在目标 cusp 可填，要求原方向的全部 Galois 重标 period 都为零；已知全字符检测排除这一点

故即使假设原单关系 η_q=0，这个具体对称幂消去算子也不能让 Norm 可填。证明没有将原单关系作 Galois 共轭。

## 1. 明确的有理算子递推

Θ=t∂，Legendre 方程写成

Θ²y=A(t)Θy+B(t)y，
A=16t/(1−16t)，B=4t/(1−16t)。

为避免混淆，本节 A、B 是两个有理系数，非前文函数 B_a。

对 z_j=y^(d−j)(Θy)^j，有

Θ z_j=(d−j)z_{j+1}+j A z_j+j B z_{j−1}。

设 R₀=1，R₁=Θ/d，依次定义 Ore 算子

R_{j+1}=[ΘR_j−j A R_j−j B R_{j−1}]/(d−j)，1≤j<d。

则 z_j=R_j(yᵈ)。最后取

P_d=d![ΘR_d−d A R_d−d B R_{d−1}]。                  (1.1)

它是 Q(t)[Θ] 中首一阶 d+1 算子；唯一有限系数极点可能为 t=1/16，常数分母来自有限整数乘除。它消去所有 yᵈ，y∈V，而这些纯幂张成不可约 SymᵈV，维数 d+1。因此其整个局部解空间正是 SymᵈV。

A(0)=B(0)=0，且 Θ 的反复作用保持 tQ[[t]]，所以

P_d=Θ^(d+1)+t·Q[[t]][Θ]，                           (1.2)

原点 indicial 多项式恰为 X^(d+1)。例如 d=2，

P₂=Θ³−3AΘ²+(2A²−ΘA−4B)Θ+4AB−2ΘB。

## 2. Particular solutions 在齐次 PV 域上代数独立

令 E_V 为 V 的齐次 PV 域。canonical 共同 radical U=V^r 固定 E_V。取 a∈V 非零；对任意 s∈C^r，有 U 元素把

B_j↦B_j+s_j a，

并固定 E_V。

若 B_j 在 E_V 上有非零多项式关系，施加所有这些平移，得到关于 s 的恒零多项式；其最高齐次项是原关系最高项乘相应 a 次幂，非零，矛盾。因此 B_j 在 E_V 上代数独立。

这一步使用 full canonical radical，不能仅用主 REPORT 中有重复的共轭因子列表去声称代数独立。

## 3. 精确实际核，无需有限 jet 猜测

对 v∈C^r，实际核列组合为

P_d[H D_vΦ(B)]，

其中 D_vΦ 为普通方向导数。因为 ker P_d=SymᵈV⊂E_V，且 H∈E_V 非零，所以当 d≥2 时

P_d[H D_vΦ(B)]=0 ⇔ D_vΦ=0。                         (3.1)

证明右推左显然；左推右则用 §2：若齐次次数 d−1≥1 的非零多项式 D_vΦ(B) 属于 E_V，会与 B_j 的代数独立矛盾。

对有限个非零线性形式的乘积 Φ=∏ℓ_i，方向导数为零当且仅当所有 ℓ_i(v)=0。把比例相同的形式合并为不同 irreducible linear factors L_j 的正整数重数 m_j，有

D_vΦ/Φ=Σ_j m_j L_j(v)/L_j(X)。

在每个不同超平面 L_j=0 取 residue，可得 m_jL_j(v)=0；特征零下即 L_j(v)=0。该论证包括重复与互为负号因子。

所以 (3.1) 的核精确为

S=(span_C{R_σ q:σ∈Gal(K/Q)})^⊥。                    (3.2)

## 4. 实际目标不能填，输出非零且非代数

实际 local monodromy 的 Lie 作用给 N F=D_η(a)F。固定 B 的 Levi 把 a 送到 H，故 P_dF 经有限覆盖后亚纯当且仅当 η∈S。

由 (3.2)，这等价于 (R_σq)·η=0 对全部 σ。对单位群做合法有限字符 Fourier：非零 odd 向量 q 至少有一个非零 χ 分量，而对应 period Fourier 乘数

(f/M)τ(χ*)L(2,barχ*)∏_{p|M,p∤f}(1−pχ*(p))

非零。因此全部这些等式不可能同时成立，P_dF 在目标 cusp 仍有非零 log。

注意逻辑次序：全部等式是由这个具体 P_d 的真实可填性推导出的必要条件，不是从原 η_q=0 直接共轭所得。

非零性还可完全在原点证明：F 非零且正阶，设首项 c_Nt^N，N>0。由 (1.2)，P_dF 的首项为 N^(d+1)c_Nt^N≠0。

它不是代数函数，因为代数函数在有限分歧覆盖后必亚纯，不可能保留这里已经证明的非零 log。也可由实际核 S 真、ACTUAL_PERIOD_KERNEL 的等价判据得到同一结论。

## 5. 算术与 degree 账本

P_d 的阶和系数由 (1.1) 全参数构造，清一个固定整数以及 (1−16t) 的固定幂后得到 Z[t,Θ] 算子。该清分母多项式在原点非零；不需要缩放 t。它在目标 cusp 可以有零点，但有限阶零不能将非零 Puiseux-log 改成亚纯。

清分母后的 P_dF 仍 Q-Taylor，其公共分母由主 REPORT 的 d-因子逐素数卷积证书 D_N 控制，固定 Θ 次数不加分母；渐近 rate H_d。清分母前 1/(1−16t)^k 自身为整数 Taylor 级数，乘它也不增加公共分母证书的渐近率。因此此候选没有隐瞒一个附加变元缩放成本。

微分阶 d+1 指的是作用算子 P_d，不是输出 P_dF 的最小 D-finite 阶。输出仍在原 tensor ambient module 内，安全上界仍须计 [Q(ζ_{4M}):Q]·[C(X(4M)):C(t)]·3^d；不能把 d+1 当 CDT 独立行数。

这里无需捏造能量窗口：指定目标 cusp 在实际输出中根本不可填，原关系没有给予该候选新的模板。该结论只排除此明确 P_d，不排除其它高次数 quotient；后者仍须提交实际核 S_P 和额外 period 关系的合法证明。
