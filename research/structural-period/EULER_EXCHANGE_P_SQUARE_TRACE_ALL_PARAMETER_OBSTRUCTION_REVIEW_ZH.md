# p² trace 全参数 exchange 障碍：独立复核

2026-10-01。结论：PASS，源稿无需修改。

审查源：`EULER_EXCHANGE_P_SQUARE_TRACE_ALL_PARAMETER_OBSTRUCTION_ZH.md`

源 SHA256：`3fe41b64acf6aeaa01be4f08626c512b7801eb4e89a241354d7a0f2d9c65735f`

适用范围：奇 M≥3、奇素数 p≥7 且 p∤M、N=p²M；任意符合 2r≡2s≡1 mod N 的偶整数 r、s；指定合法 trace 修正的 top-new 输入像。复核不使用有限 conductor 扫描作为证明。

## 1. Primary source 与局部投影

直接读取 Bader–Onn, *On some geometric representations of GL_n(o)*, arXiv:math/0404408v3，2012-10-05，§§2.1–2.2：

https://arxiv.org/pdf/math/0404408

原文确实设置有限局部环子模的 Grassmann 置换表示、相应 Hecke 代数及 incidence intertwiners。源稿对该背景的定位正确。本文需要的 SL₂ 局部平均公式由自己的轨道计算成立，不需要把 GL 不可约性移植到 SL。

在 Y=P¹(Z/p²) 的 counting inner product 下，centered point 的直接展开给

⟨t∞,g t∞⟩=1_(g∞=∞ mod p²)−p⁻¹1_(g∞=∞ mod p)。

对 X_p 的完整循环群，F∞ 中的点可写 (1,pt)，它们逐点固定，因为 pt/(1−2pt)≡pt mod p²。其余点有唯一表示 (x,1)，x 遍历 Z/p²，X_p 作 x↦x−2，故恰为一个长轨道。在 new 空间 E 中，该长轨道的总系数是非 infinity 各 fiber 系数和之和，等于零。因此群平均精确为 F∞ 的坐标投影。共轭后对其他 cusp 同理；不同 fiber 上的投影正交。

这证明了所用局部恒等式的准确性及其全 p² 范围。

## 2. 实际 tensor 的中心符号

p-local projective 表示中 −I 为恒等，M-local odd primitive 表示中 −I 为负号。实际 mod-4 角色提供 S=−S_p⊗S_M，故 XS=U∞,p⊗U∞,M，两个 U∞ 都是相应几何 unipotent 的作用。

它们的阶分别整除 p²、M，彼此互素。一个特征值乘积为 1 只能由两个特征值均为 1 得到，因此 tensor 固定空间精确等于两个固定空间的 tensor；X 的平均同样因 CRT 分解。F_(−1) 与 F∞ 正交，遂得到 P_X Fix(XS)=0。

完整 F1 先给 k₂∈Fix(XS)，再由完整 F2 得 P_X(S−I)b₂=0。这个结论使用返回 k₂ 的完整向量条件，不是只检查最高次数项。

## 3. 独立重算修正后的二次行

K=−S⁻¹v−S⁻²v。p≥7 时这两个项的 p-cusp 都不在 F∞，所以 PK=0，而 V=S⁻²v−v 给 PV=−v，不能写成零。

从五步递推展开 k₁：由

(X−I)²T_(−r)(X)−r(X−I)=X^(−r)−I，

一次系数与二次系数分别为源稿 L、Z，没有常数项或更高次数。乘 S−I 后有

(S−I)L=V+(S^(−s)−I)(v+X^(−r)V)。

括号内等于 X^(−r)S⁻²v。其在 S^(−s) 后的 p-axis 图像为 (−3,−1) mod p，故被 P 杀掉；未乘 S^(−s) 时也因 Pv+PV=0 被杀掉。因此 P(S−I)L=−v。

再由 T_(−r)(1)=r(r+1)/2 得 PQ=−r(r+1)v/2，故 P(S−I)Z=Dv+r(r+1)v/2。代 b₂=−rσK+2k₁，精确得到

P(S−I)b₂=σ(r−2)v+σ²r(r+1)v+2σ²Dv。

源稿采用了这一正确公式。被撤回的 v=σDv 简式不在本证明中，也不能替代上述含 r(r+1) 的行。

## 4. M-axis 投影与 surviving 项

A_M P_(X_M)=A_M，因为 X_M 保持 b，且 b=0 处逐点固定。K 项在额外 S^(−s) 后的 p 下坐标分别为 −3、−5，p≥7 使它们均不为零；V 中的 −v 项也在 S^(−s) 后离开 F∞。故 D 恰简化为源稿 (4.1)。

对 r>0，X T_(−r)(X)=Σ_(ℓ=1−r)^0(ℓ+r)X^ℓ；对 r<0，它等于 Σ_(ℓ=1)^(−r−1)(−r−ℓ)X^ℓ。两式均由 Laurent 定义直接得到，对任意大小的正负 lifts 成立。

矩阵乘法给 g_ℓ(1,0)=(1+8ℓ,−2s(1+8ℓ)−4)，由 2s≡1 mod N 得 (1+8ℓ,−5−8ℓ)。s、2 均为偶数，实际 S 的额外负号在此不产生符号。

P_(X_p) 要求下坐标为 0 mod p，M-axis 投影要求下坐标为 0 mod M，合起来精确是 ℓ≡−5·8⁻¹ mod pM。此时 M 上坐标为 −4，是可逆 unit，故同一个可逆重标 R_(−4) 作用于所有项。

在 p 因子，目标点为 (1,py_ℓ)，且 y_ℓ 的公式与源稿一致。ℓ 增加 pM 时，y_ℓ 增加 2M mod p：分母 mod p 为 −4，因而该增量非零。这证明 p 个连续 surviving 项正好遍历整个 fiber。每项已位于 F∞，平均不再引入 1/p 系数。

## 5. 所有 signed lifts 的计数与非比例性

记 L=pM、N=pL。正 r 的展开区间含 r 个整数，负 r 的区间含 −r−1 个整数。其长度模 N 分别是 (N+1)/2 和 (N−3)/2。

去掉完整 N 长度块后，剩余长度分别为

((p−1)/2)L+(L+1)/2，或 ((p−1)/2)L+(L−3)/2。

因 L≥21，两种余项均严格介于 0 与 L 之间。任意该长度的整数区间，对一个 mod L 剩余类的计数只能是 (p−1)/2 或 (p+1)/2。这直接证明 surviving 项数 n=qp+h 中的 h 属于上述两值，且 h≥3；不依赖区间端点的特定位置，也不限于最小正 lifts。

把 surviving 项按递增 ℓ 排列，其权重公差是 +L 或 −L。前 h 个周期位置各有 q+1 项，所以相邻这些位置合并后的权重之差为 ±(q+1)L，非零。至少三个不同 fiber 点的合并权重互不相同。

centered vectors t_y 唯一的线性关系为 Σ_y t_y=0。如果 Q_r 与 t∞ 成比例，则除基点外全部权重必须相等。三个不同权重中至多一个可在基点，产生矛盾。因此 Q_r 与 t∞ 线性独立，且 Q_r 非零。

## 6. 最终 tensor 障碍与保留范围

对完整必要二次行施加 M-axis 投影后，第一项的 p 向量为 t∞，第二项为 Q_r。它们线性独立；后者的 M 向量 R_(−4)v_M(d) 对任何非零复 odd d 都非零。σ≠0 因此排除该 tensor 等式。结论不需要 d 有理，也不需要 σ 的代数次数或符号条件。

已审实际 trace 输入的 top-new 分量是非零固定因子 8p/(p−1) 乘 t∞⊗v_M(B_Md)，B_M 可逆。因此本定理确实适用于该合法修正。旧 pM 输入在 p²-new 的投影为零；若把上述修正加到旧输入上，完整可填迫修正的有效 d=0。这没有排除 d=0 后的旧输入本身。

F1、F2 已是完整可填的必要条件，故它们失败不能用原 homogeneous lift 或 low-log F3–F5 修复。审定不外推到 p=3、5、任意其他 p²-neutral 像、不同 words、或旧 pM 层的低次数参数。

没有新 scalar 固定环、capacity 或 CDT 收益被证明；本次未作 GitHub 修改。源哈希在复核结束时再核。
