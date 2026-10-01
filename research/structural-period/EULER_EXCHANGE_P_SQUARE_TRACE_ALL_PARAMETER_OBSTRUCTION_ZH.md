# p² trace 输入的全参数 exchange 障碍：局部 Hecke 投影与轴支撑

2026-10-01。已独立审读通过。适用于奇 M≥3、prime p≥7 且 p∤M、N=p²M，以及所有偶整数 r,s 满足 2r≡2s≡1 mod N。没有限制 r,s 的符号或大小。

结论：已审 `EULER_EXCHANGE_P_SQUARE_NEUTRAL_TRACE_IMAGE_ZH.md` 的合法输入像

v=t∞⊗v_M(d)，d 为非零 odd primitive M 系数方向，

不可能通过 exchange word 的完整 forcing 行 F1、F2，任何 σ≠0 都不可能。特别覆盖 σ=1,2,3，以及所有 0<β<1。甚至允许 d 为复系数；有理性不是此结论的必要假设。

若向 pM 旧输入加该文的 Ξ_d 修正，旧输入的 p²-new 投影为零，因此完整 origin 可填强迫 d=0。这里排除的是这一受限 trace 修正像；不是排除 p² ambient kernel、任意 neutral 输入或所有 mixed words。p=3,5 不在结论中。

## 1. Primary literature 与本证明使用的具体恒等式

Bader–Onn, *On some geometric representations of GL_n(o)*, arXiv:math/0404408v3，§§2.1–2.2，建立有限局部环 Grassmann 置换表示的 Hecke 代数，并用子模 incidence 算子描述其分层投影。本文采用其 n=2、m=1、长度 2 的模型；以下所有需要的具体公式另作直接证明，不从 GL 表示不可约性推断本 SL action 的性质。

Primary source: https://arxiv.org/pdf/math/0404408

令 Y=P¹(Z/p²)，red:Y→P¹(F_p)。new 空间 E 为每个 red fiber 系数和为零的空间，正交于 old pullback。写

F_c=red⁻¹(c)， t_y=e_y−p⁻¹Σ_(z∈F_c)e_z（y∈F_c）。

特别 t∞ 指 y=(1,0)，其 fiber 坐标为 y_t=(1,pt)、t∈F_p。

任意 g∈SL₂(Z/p²) 有精确 matrix coefficient

⟨t∞,g t∞⟩=1_(g∞=∞ mod p²)−p⁻¹1_(g∞=∞ mod p)。       (1.1)

证明：g 置换 fibers，展开两个 centered point vectors 的内积即可。

令 U 为任何与 [[1,2],[0,1]] 共轭的完整 unipotent 循环群。它逐点固定其 mod-p 固定 cusp 的整个 fiber；其余 p² 个 points 形成一个长轨道。因此在 E 上，U 的平均投影恰为该 cusp fiber 的正交坐标投影。不同 cusp 的这种投影乘积为零。这里是一个具体的 two-projection angle 恒等式：全部角度均为 π/2；并非泛泛引用“有限环 Fourier 方法”。

例如 X_p=[[1,−2],[0,1]] 的固定 fiber 为 F∞；U∞,p=−X_p S_p 的固定 fiber 为 F_(−1)。两者不同。

## 2. 实际 tensor sector 与 F1 的直接后果

已审 mod-4 (+1,−1) sector 提供实际 forcing 表示

X=X_p⊗X_M， S=−S_p⊗S_M。

p 因子是 projective unit-trivial 表示，M 因子是 odd primitive 表示。把几何中心 −I 分别按其实际 parity 处理，有

XS=U∞,p⊗U∞,M， U∞,M=−X_M S_M。

两个 U∞ 因子的阶分别整除 p²、M；互素。故其 tensor 的固定空间等于两个固定空间的 tensor。类似地

P_X=P_(X_p)⊗P_(X_M)。

于是，在 E⊗W_M 上

k∈Fix(XS) ⇒ P_X k=0。                              (2.1)

它由不同 cusp fibers 正交推出，不是 squarefree averaging 单射（后者在 p² 确实失效）。因此完整 F1、F2 必然推出

P_X(S−I)b₂=0。                                      (2.2)

这一步使用完整返回 k₂ 的 F1，再使用完整 F2，没有只取最高 σ 次数。

## 3. 完整低次数 forcing 行的精确化简

取 v=t∞⊗v_M(d)，Pv=v，记 P=P_X，

K=H_(−2)(S)v， V=(S−I)K=(S^(−2)−I)v，

Q=X T_(−r)(X)V+rK， Dv=P S^(−s)Q。

这里 D 是固定的有理线性算子，最后一个记号表示其作用于 v；H_j、T_j 均为已审 Laurent 多项式。

因为 S^(−1)、S^(−2) 将 F∞ 送到不同的 mod-p cusp，

PK=0， PV=−v。                                      (3.1)

将已审五步递推中的 k₁ 按 σ 展开，严格只有两项：

k₁=σ L+σ² Z，
L=S^(−s)K+H_(−s)(S)[v+(X^(−r)−I)V]，
Z=H_(−s)(S)Q。

所以

(S−I)L=V+(S^(−s)−I)[v+X^(−r)V]。

其中 w=v+X^(−r)V=X^(−r)S^(−2)v。在 p 局部，

S_p^(−s) X_p^(−r) S_p^(−2)(1,0)=(-3,-1) mod p，

故 P S^(−s)w=0；同时 Pw=v+PV=0。因而

P(S−I)L=−v。

又 T_(−r)(1)=r(r+1)/2，故

PQ=−r(r+1)v/2，
P(S−I)Z=Dv+r(r+1)v/2。

已审 b₂=−rσK+2k₁ 因此给出完整恒等式

P(S−I)b₂=σ(r−2)v+σ²r(r+1)v+2σ² Dv。                (3.2)

特别，(2.2) 与 σ≠0 强迫

[(r−2)+σr(r+1)]v+2σ Dv=0。                         (3.3)

这是实际 complete forcing 必要条件，包含所有 σ 次数，适用于 σ=1、2、3，而非只对高代数次数参数有效。原先可能误写 PV=0 的捷径不可用；精确值是 (3.1) 中的 −v。

## 4. 将 D 精确投影回 M primitive axis

令 A_M 为 M 因子中 b=0 的 primitive axis 坐标投影。它与 P_(X_M) 相容，且 A_M P_(X_M)=A_M，因为 X_M 不改变 b。

首先，p≥7 保证 S^(−s−1)、S^(−s−2) 在 p 局部的 lower-left 分别为 −3、−5，都非零。因此

P S^(−s)K=0。

V 中的 −v 项经 T、X 后仍是 v 的倍数，再经 S^(−s) 后位于非 infinity fiber，也被 P 杀掉。只剩

D v=P S^(−s) X T_(−r)(X) S^(−2)v。                 (4.1)

将 X T_(−r)(X) 显式展开：

r>0：  Σ_(ℓ=1−r)^0 (ℓ+r) X^ℓ；
r<0：  Σ_(ℓ=1)^(−r−1) (−r−ℓ) X^ℓ。                (4.2)

r=0 不满足 2r≡1 mod N。所有显示权重严格为正。

令 g_ℓ=S^(−s)X^ℓS^(−2)。由于 s 偶数，实际 S 的 scalar sign 不贡献。其作用在 axis 上，在模 N 意义下为

g_ℓ(1,0)=(1+8ℓ,−5−8ℓ)。                            (4.3)

通过 P_(X_p) 与 A_M 的项恰为

ℓ≡−5·8⁻¹ mod pM。                                  (4.4)

这些项在 M 因子都将 axis label a 乘以 −4；该 unit 重标算子记 R_(−4)，可逆。其 p 因子将 t∞ 送到某个 t_(y_ℓ)∈F∞，其中

y_ℓ=(-5−8ℓ)/[p(1+8ℓ)] mod p。

这个表达式只用于满足 (4.4) 的 ℓ，分子先按整数除 p，分母单位在 F_p 中求逆。每当 ℓ 增加 pM，y_ℓ 增加 2M mod p，因此连续的 p 个项恰遍历该 fiber。

故 (4.1) 的精确轴投影为

(I⊗A_M) Dv = Q_r⊗R_(−4)v_M(d)，
Q_r=Σ_(ℓ 满足 (4.2),(4.4)) w_ℓ t_(y_ℓ)。           (4.5)

没有未知 normalization：所有 surviving g_ℓ 都是原 permutation action，fiber 平均与 axis 投影不再引入系数。

## 5. 对所有正负 lifts 的支撑证明

把 (4.5) 的 surviving ℓ 从小到大排列。它们构成等差数列，步长 L=pM；相应权重也是严格等差数列，公差 +L（r>0）或 −L（r<0）。

设项数 n=qp+h，0≤h<p。因为 r≡(N+1)/2 mod N，两个 (4.2) 区间的长度模 N 分别为 (N+1)/2、(N−3)/2。每个完整 N 区间恰含 p 个符合 (4.4) 的整数。由 L=pM、M≥3 得

h∈{(p−1)/2,(p+1)/2}，特别 h≥3。                  (5.1)

将这些项按 y_ℓ 的 p 周期合并，写 Q_r=Σ_y W_y t_y。在前 h 个 residue positions 中，每个位置有 q+1 个原项；相邻 W_y 的差恰为

(q+1)L 或 −(q+1)L，                                 (5.2)

所以至少三个不同 y 的 W_y 互不相同。

但 Σ_y W_y t_y 若与 t∞ 成比例，则所有 y≠∞ 的 W_y 必须相等：centered point vectors 之间唯一线性关系是 Σ_y t_y=0。至多一个位置可以例外，与 (5.2) 矛盾。因此

Q_r∉C·t∞，且 Q_r≠0。                                (5.3)

这证明不依赖有限 conductor 检查、参数正性或有理系数。

## 6. 结论及完整 period 行的范围

对 (3.3) 应用 I⊗A_M，得到

[(r−2)+σr(r+1)] t∞⊗v_M(d)
   +2σ Q_r⊗R_(−4)v_M(d)=0。

若 d≠0，第二个 M 向量非零；两个 p 局部向量由 (5.3) 线性独立。因此该 tensor 等式不可能成立，任何 σ≠0 都如此。F1、F2 已失败，所以 F3、F4、F5 无论取什么原 homogeneous lift 或 η 行都不能修复它们。

此处没有删除原 low-log 行：完整可填仍须满足已审 F1–F5，本文仅找到两条 necessary forcing 行中的不可消除障碍，故不需要假设额外 period 恒等式。特别不能将本结论改写成“所有 p² 层 forcing 无核”。

若旧输入位于 pM，new 投影为零；若追加已审 Ξ_d，new 投影精确为非零 scalar 8p/(p−1) 乘 t∞⊗v_M(B_M d)，B_M 可逆。因此任何可填 exchange 输入都强迫此 correction d=0。Taylor 字段虽原本保持，增加的 p² forcing rank 无法购买此 word 的新填点。没有产生新的 capacity 或 CDT 增益。

未覆盖：p=3,5；其他合法 neutral 输入在 new module 中的不同像；其他 mixed words；pM 旧层在低次数参数处的残差。它们仍需完整五行检验。

## 7. 独立复核建议

重点检查：(i) scalar −1 与几何中心在 p projective/M odd factors 的区别；(ii) PV=−v；(iii) (3.2) 的 r(r+1) 项；(iv) (4.3) 的 −5−8ℓ；(v) 所有整数 lifts 下的 h 计数。

仅作 sanity 的精确整数检查：p=7，M=3 时 r=s=74；M=5 时 r=s=−122。三个 σ=1,2,3 均逐项验证 (3.2)、(4.5)。这两次检查只核对正负号，不承担任何全参数证明。

## 阅读导航

[独立审读与准确范围](EULER_EXCHANGE_P_SQUARE_TRACE_ALL_PARAMETER_OBSTRUCTION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#12-r33真实渐近受限排除与cofactor理想)。
