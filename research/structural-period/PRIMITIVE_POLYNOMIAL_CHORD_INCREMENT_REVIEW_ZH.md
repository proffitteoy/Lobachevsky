# POLYNOMIAL_CHORD_INCREMENT 独立审读

2026-10-01。审读源 `PRIMITIVE_POLYNOMIAL_CHORD_INCREMENT_ZH.md`，SHA256：
`3b7920d7ca67d0f5fa21d720208592b072294dffd4e70c36b89f0a396f35a591`。

## 裁决

全文通过，无需数学修订。对同一实际 primitive 最终固定 s，完整 inverse-CRT 增量的振幅直接是原 K 上 degree≤2d+s−1 的多项式。先前 q-residue / period / 模块论在这个结论上并非必需。原 finite-place 增量格也按同一对象核准，但不能免费替换 period coefficient1 原族的格。

## 独立复算

1. 从 P=WBP+T_n𝒬 出发，原 moment 差为 W^n[P(F_(m+d)−F_m)−T_n𝒬 F_(m+d)]。radial有限差给第一负号；角分部积分后第二项也为负。使用 F_(m+d) 而非 F_m 给 q 指数 d+(s−1)/2，正是随后消pole所需的关键项。
2. deg(P−WBP)≤2d+s，而 T_n 对最高 X^k 的系数为−[k+d(2n+1)]。非负整数 n 时无共振，因此 deg𝒬≤d+s。这个结论要求 P 与 BP 都degree≤s；实际 Sn、Sn+1 的稳定tail满足，任意偶基向量只在 s=R 时自动满足。
3. f𝒬 为奇多项式且最高degree2d+s−1。每项 X^j 代入2x/√q后，q^(d+(s−1)/2)恰清所有负幂，结果degree≤2d+s−1。第一项则由P≤s直接给degree≤s+2d−2。
4. vq′/(1−q)=(2v−1)/(1−v)，先消v=0；清根式后的 B_P(1)=f(2c)𝒬(2c)=0。因此完整第二项为 B_P(2v−1)/(v−1)，首一除法不增系数分母，degree也不增加。两个复q-poles从未出现，不只是积分后log值碰巧相消。
5. 2x=2−(2−2c)v、q=1−(2−2c)v(1−v)均在O_K[v]。H=(4−(2c)²)[v q^r fhat((2x)²/q)]²也整；无需加入sinθ本身或给齐次化另付dyadic指数。
6. 固定 Q0,Q1 的共同分母 D_M，加上(2n+1)(2n+2)、2∏(m+j)，确清完整 a_P 的系数。取消的最高项和首一v−1除法均不引入新分母。deg(H^n a_P)≤2m+2d−1，单积分只再乘 L_(2m+2d)，证明(3.3)的理想包含。
7. 原2T L_(2n)Q_n整且W^n首项为±1，故同一因子也清S_n。代入(3.3)得到显示整数(3.4)，固定M时多出来的n因子只有多项式高度。

## 重要边界

- 当前稿采用R偶的原接口，明确排除M4；M4可另写奇f版本，未靠标题“全M”掩盖它
- 增量杀掉原period常数。累加回原a_n时，不能把增量的较小格当成原period1的新格
- 振幅是多项式不代表其系数在每个移动p处整；系数运输、m+j、共振ordinary reduction都仍须保留
- 消掉q-log槽不证明 rational coefficient / polynomial moment 的modp²不含Fermat quotient，也不证明nonkernel或first-copy的非零密度
- 实际较小s的结论限对应degree-compatible收缩态；未无证扩大成全部物理空间的generic-n矩阵结论

因此本稿给后续ordinary chord与圈系统一个准确且更简单的同对象输入。它不扩大现有Ext非split、全部坏模块、最终norm净量或主猜想结论。

## 状态版精确读回

最终源 `5c0225fe07cc1e3167c9d3f6134525a0c3586cdc16741cb10873c35e159bafc7` 已读回。把首段审定状态一句恢复旧文后，SHA256恰回到上述 `3b7920d7…`；数学及全部scope逐字不变，源审成对冻结。
