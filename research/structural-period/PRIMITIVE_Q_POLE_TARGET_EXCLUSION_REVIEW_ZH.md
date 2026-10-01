# Q_POLE_TARGET_EXCLUSION 独立审读

2026-10-01。审读 `PRIMITIVE_Q_POLE_TARGET_EXCLUSION_ZH.md` 当前冻结稿（终态源指纹见末尾读回记录）。

## 裁决

§§1–5 的数学主链通过：全部 M≠4 的复 q-pole residue 商与物理圈 dual 配对后，没有 normalized period 的平凡 difference constituent。该结论不排除 ordinary chord 或 radial extension 中的目标。

建议 §5明确：压商后进入 ordinary chord×circle-dual 指 relative 弦状态；对原 J 的累积序列施同一个算子后，仍须保留 radial accumulator extension。正文§0及§5末已保留这一范围，补句即可防止过读。

## 独立复算

1. g_a 的有限根是不同过原点实零线与一条不经过原点弦线的交点，故互异且实。平行方向 π/2+θ/2 对 M 奇、4|M 分别落在半整数网格；M=2L、L奇时 k=(L+a)/2 为与L互素整数。恰后一类有一条平行零线，degree从d降到d−1；其余degree d。
2. 在 q=0 处 x=cos(θ/2)e^(∓iθ/2)，且 σ²v²=−x²。f 首一给 H=−(2x)^(2d)，故 η_±=−(2cos(θ/2))^(2d)e^(∓idθ)，即使实际 g degree 降1也不改变这个点值。
3. 在不定元 n 域中，高阶 poles 由非零 2n−j 或普通导数系数消去。ordinary 多项式余式 degree<e−1 的存在及独立性由 ∇_n(gv^k) 的首项严格给出。q-simple-pole 的 normalized twisted residue 满射且 exact 类被杀；局部 pole 比较也给 ordinary 子空间的注入。因此 rank 分别 e−1、e+1，商rank2。
4. 乘H的 contiguity 在 q-residue 商上恰乘H(λ)，没有额外 g(λ)或其 n 幂。与圈 inverse tensor 后极限谱是 η_±/M_i。
5. d<L 时，η 实数迫 M|2d。M偶时2d<M，M奇时M|d而d<M，均不可能。d=L只含 M=p、2p与4。M=p的η为负；M=2p时η=u^p，u=2+ζ+ζ⁻¹、ζ为本原2p根。实域 norm(u)=全域 norm(1+ζ)=Φ_(2p)(−1)=p；不多平方。于是 norm(η)=p^p，而norm(4)=2^(p−1)，不能相等。这给无限全参数排除，无需有限角扫描。
6. 在 z=1/n 的 DVR 上，shift z→z/(1+z) 在剩余域为恒等。稳定满格与不变子空间取饱和交，再作商，保持自由和正逆shift稳定。故 subquotient 的约化特征多项式是原来的因子；平凡 rank1 的任意 lattice gauge z^k·unit 只给常项1。由此 absence of eigenvalue1 确实排除平凡 constituent，而非只排除特定向量。
7. q伴随矩阵以及圈系统均定义于原 K(n)。在代数闭包用峰根对角化不改变原域排除。共同最小 scalar annihilator 可用原域 LCLM 构造；其循环模嵌入有限个无平凡 constituent 模的直和，因此 L_q(1)不为0。若误用任意非最小 annihilator，这一步会失败，正文明确用了最小对象。

## 保留范围

所有 exact 降度先在 n 超越的域中进行；真实整数尾部的端点项需 H^n 足够高阶零，正文已说明。q(v)=0 复 poles 被显式保留并压商，未先删掉。原未知 period 关系没有被共轭。固定 shift 成本只有在原族完整组合上结账；压商本身不证明最终误差非零，也不解决 ordinary 或 radial extension 的分离。

## 终版读回冻结

已读回最终源 SHA256 `c0dbf38ac37977eaaccf1ff526dd40d2d3a1ab135171a84967dae46dce16622c`。仅加入审定状态/链接及§5所要求的 relative 弦状态与原 J radial extension 的限定；数学不变。源审成对通过并冻结。
