# Barnes 特殊值报告独立审定

日期：2026-09-30。对象：同目录 `BARNES_PERIOD_RIGIDITY_ZH.md`。结论：**数学审查通过；所得为严格等价翻译，不是主猜想的新证明或额外约束。** 未进行数值扫描。

## 归一化与乘积

1. 在 s=−1 的小复邻域，Hurwitz 奇部分 Fourier 级数及 s 导数绝对局部一致收敛。cos(πs/2) 的导数在 −1 为 π/2，前置系数为 1/π²，因此 D(x)=Σ sin(2πnx)/(2πn²)=Λ(πx)/π，符号及因子均正确。
2. Hurwitz 分布导数中的 log m 项为 (log m)ζ(−1,x)/m；反射两项的 Bernoulli 多项式相等，故该项严格抵消。反射后以 j↦m−1−j 重排，即得正文 (3)。不存在额外对数约束。
3. 独立核对 Adamchik 原文公式 (2) 与 (13)。代入 Gosper–Vardi 公式后，D(x)=log[G(1−x)/G(1+x)]+x log[Γ(x)Γ(1−x)]。再用 G(1+x)=Γ(x)G(x)，乘 N 得 Γ(x) 指数 a−N 与 Γ(1−x) 指数 a，恰为正文 H。所有底数正实，指数均整数，取实对数双向等价，无分支余项。
4. 正文 (7) 的 π 指数 A(q)=Σa q_a 和 sine 指数 a q_a 正确。Q(ζ_{4N}) 的最大实子域确实包含这些 sine 值。该域是充分域，不要求最小。

## 字符、下降与单字符非消失

5. 设 h 是正文的 Q 值奇函数。普通有限群 Fourier 逆变换给 h(u)=Σ cχχ(u)，继而 F_q(s)=N^sΣ cχL(s,χ)。在 −1，所有奇字符 L 的平凡零使微分 N^s 所生 log N 项为零，得到正文 (9)。
6. E_N 为字符值的分裂域。由于 cyclotomic Galois 自同构与复共轭交换，Q 值 h 给 σ(cχ)=c_{σχ}。反之，该条件使重建的 h 在所有 σ 下不变，故 h∈Q，并保持奇性。因此这是准确双向下降条件。这里没有给 L′ 的复数值定义 Galois 作用。
7. 直接在 DLMF 25.15.5 令 s=2−ε。奇字符的括号因子为 −iπε+O(ε³)，乘其余系数得到 L(−1+ε,χ*)=ε fτ(χ*)L(2,barχ*)/(4πi)+O(ε²)。非本原 Euler 因子在 −1 均非零，证明正文 (11)，也确认其符号与 4π 因子。
8. τ(χ*) 同时涉及 f 次单位根与字符值；f|N，故正文给出的 Q(ζ_{4lcm(N,e)}) 包含全部代数系数。单字符非消失并不推出允许下降的混合方向非消失。单零命题与原猜想的等价措辞正确。

## 来源与逻辑边界

本次独立打开并核对：[DLMF Hurwitz Fourier 与分布公式](https://dlmf.nist.gov/25.11)、[Dirichlet 函数方程](https://dlmf.nist.gov/25.15)、[Adamchik 原文](https://arxiv.org/pdf/math/0308086) 公式 (2)/(13)、[Waldschmidt AWS Lecture 5](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/AWSLecture5.pdf) Conjecture 5.25、[Inventiones 函数域 Gamma 论文](https://link.springer.com/article/10.1007/s00222-026-01406-8) Corollary 5.4.8 与周围段落。

Waldschmidt 这里的 G 是归一化普通 Gamma 分布；其完备性被明确标为猜想。Inventiones 的定理处理正特征 Gamma，不能用于复 Barnes G。正文没有调用这些结论来填补特殊值单射性。对 Koblitz–Ogus 转述与多重 sine 摘要，本审定只检查正文陈述的逻辑用途，没有独立审读原始完整证明；这不影响 (1)–(11) 的审定。

唯一文字修正：把“由导数 f|N 的本原奇字符”改成“由导子 f|N 的本原奇字符”。无需数学修正。可以作为已审查的结构性等价记录收录，但不能记为一般证明进展或新的必要算术条件。
