# 全几何联合域定位成本独立审读

2026-10-01。审读对象为 `BROWN_JOINT_LOCALIZATION_COST_ZH.md`，SHA-256 为 `31e0195b539d05e4325ff761534ad76a09e1d9c69a0728ab75bb7946d6b60471`。源稿未修改。

**结论：通过。** fat 半代数几何像、UPC 的局部小方形、原实 module 的高 κ 率、与全部圆半径 CT 优化合成的 max(S_σ,C_L) 线性主项，以及对整数 column Vandermonde 证书的限制均成立。本审只认证大 κ 方向的该证书限制，不将其解释为实际 determinant、fractional Γ 或整个 Brown 路线的障碍。

## 1 原文引用及实际使用的 UPC 输入

已核读 Pleśniak, *Nearly optimal meshes in subanalytic sets*, Numerical Algorithms 60 (2012), 545–553，印刷 p547：Corollary 3 陈述 fat compact subanalytic set 的 Markov 性质，其紧接段落明确说明所引 Pawłucki–Pleśniak 结果实际给出 UPC。这里不是把 Corollary 3 的 Markov 不等式反向当作 UPC。原文可从[出版社 DOI 页面](https://doi.org/10.1007/s11075-012-9578-6)及[作者大学库的同 DOI 原 PDF](https://ruj.uj.edu.pl/bitstreams/ed9f60f0-b576-4234-8920-540b0662672c/download)核查。

另核对 [Denkowska–Denkowski 的 Definition 1.1](https://arxiv.org/pdf/1804.10567)，UPC 的输入确是：对 K 上每个点 z，可选多项式弧 h_z，h_z(0)=z，且 dist(h_z(t),R²∖K)≥c t^a。源稿使用的端点方向及距补集不等式与此一致。只需在一个最大 V 点使用这条性质。

## 2 实际几何像确为 fat compact semialgebraic

已审 blow-up 中的紧提升域应理解为原三角形内部提升的闭包，因而不会另外添加不可由内部逼近的异常边界分支。映射 (R,V) 在其上连续且半代数，所以紧像仍紧且半代数。

在原三角形内部，r>0 且 sin(2Lθ)≠0 的点是稠密开集，Jacobian 非零。每个这种 regular 点的像都有一个包含于整个像中的开邻域。任何提升边界像，先由原内部值逼近，再把内部点微调成 regular 点，仍可得到像的任意精度逼近。因此整个像等于其二维内部的闭包，即 fat。

有限个此类紧像之并也 fat：每个成员均包含在整个并集内部的闭包中，而有限并集闭。由半代数蕴含 subanalytic，UPC 输入的全部集合前提成立。

若将带符号几何推前测度的零区域去除，也不必额外假定缩减后的整个 support 仍半代数。只需看最大 V 的局部区域：严格角率排序给唯一最高角，其最大值 S 严格超过其余支持角的最大值 S_next。在 V>S_next 区域中只有这一角有贡献，系数非零且符号固定。该角正测度的推前 support 等于其完整像的闭包，所以足够靠近 S 的局部小方形仍属于真实非零 support。这正是后续下界所需的范围。

## 3 从 UPC 到接近最大值的小方形

取 z∈K 满足 V(z)=S>0，令 h(t) 为 UPC 弧。若原指数 a<1，可增大到 1 使距离下界变弱；故可始终取 a≥1。因为 h 是一条固定多项式弧，存在 A 使 |h(t)−z|≤At（0≤t≤1）。

由 dist(h(t),R²∖K)≥ct^a，可在以 h(t) 为中心、半径 ct^a/2 的球内放入轴平行正方形 Q_t；其边长至少 c_1t^a，且 Q_t⊂K。a≥1 保证方形内每一点的 V 坐标满足

\[
V\geq S-A t-c t^a/2\geq S-Ct.
\]

取 t=λ ε，λ>0 选得足够小且只依赖 K、S，便可同时保证

\[
Q_\varepsilon\subset K,\quad
\operatorname{width}_R(Q_\varepsilon),\operatorname{width}_V(Q_\varepsilon)
\geq c_2\varepsilon^a,\quad
V\geq S(1-\varepsilon).
\]

这可以对所有 0<ε≤1/2 用同一组常数成立；并非只有一条趋近最大点的无厚度曲线。若仅使用最高角的非零 support，进一步缩小 λ 或 ε，使方形全部位于 V>S_next 即可。

## 4 RealLaw 的完整归一化

固定 κ 后，取 ε=(κ+2)^{-1} 和上述一个方形，随后令 D→∞。在两条坐标区间分别取 D+1 个 Fekete 点，tensor grid 对原基 R^iV^{J+j} 的 determinant 精确分成

\[
|\operatorname{VDM}_R|^{D+1}|\operatorname{VDM}_V|^{D+1}
\prod_{b=0}^D V_b^{(D+1)J}.
\]

因此 2log/(DN) 的 liminf 至少为

\[
\log\frac{w_Rw_V}{16}+2\kappa\log[S(1-\varepsilon)].
\]

其中长度为 w 的实区间容量为 w/4，故乘积中的 16 正确。宽度下界及

\[
2\kappa\log\left(1-\frac1{\kappa+2}\right)\geq-2
\]

给出更具体的形式

\[
\liminf_D\frac{2\log t_{M_D}(K)}{DN}
\geq2\kappa\log S-2a\log(\kappa+2)+2\log c_2-\log16-2.
\]

这证明 (RealLaw) 的下界，常数仅依赖固定 K；没有将固定次优矩形的 V 值冒充 S，也没有交换 κ→∞ 与 D→∞。

上界令 B=max(1,max_K|R|)。Hadamard 给有限 D 估计

\[
\frac{2\log t_{M_D}(K)}{DN}
\leq\frac{\log N}{D}+\log B+(2J/D+1)\log S.
\]

令 D→∞，其与 2κlog S 的差为固定常数 log B+log S。源稿允许将常数放大，故 S<1 的一般 lemma 情形也不影响证明。于是上下极限分别均为 2κlog S+O_K(log(κ+2))。

## 5 联合域与全部圆半径优化

对每个 D、每个 ρ，集合包含关系给

\[
t(K_\sigma\cup K_{CT}(\rho))
\geq\max\{t(K_\sigma),t(K_{CT}(\rho))\}.
\]

所以先对 ρ 取 inf 仍至少为 max{t(K_σ),inf_ρt(K_CT(ρ))}。使用 RealLaw 与已审 FIBER 的全 ρ 一致下界，再取 D 的 liminf，可得

\[
2\kappa\log\max(S_\sigma,C_L)-O_{M,q}(\log(\kappa+2)).
\]

不需要最优 ρ_D 有界，也没有交换 min 与不一致的极限。

L>2 时，上界选择固定半径 2/(L−2)，联合域有固定 R 界和 V 界 max(S_σ,C_L)，Hadamard 给相同的 κ 线性主项。

L=2 时选择 ρ=κ+1，R 界贡献 O(log(κ+2))。令 A=max(S_σ,4)，则

\[
\max\left(S_\sigma,4\left(1+\frac1{\kappa+1}\right)^2\right)
\leq A\left(1+\frac1{\kappa+1}\right)^2.
\]

右侧新增的 log 项乘 2κ+1 后至多 4。因此源稿 (JointLaw) 对 L=2 也成立。

若某 Ξ_σ=0 而合法删除 CT，则该嵌入只用 RealLaw。这是对运输后重新定义的 period 值的条件陈述；并未从指定嵌入 Ξ_id=0 共轭推出其它 Ξ_σ 为零。

## 6 S 的全 M 下界和非零性

已审 full-grid 角端极限与严格排序给 S_σ≥L²cot²(θ_*/2)。当 M 为偶数，L=M/2，上半角的最大允许值为 π−π/L；当 M 为奇数，L=M，最大允许值仍为 π−π/L。因此

\[
S_\sigma\geq L^2\tan^2\frac{\pi}{2L}\geq\frac{\pi^2}{4}>1.
\]

最后一步仅用 tan x≥x。运输后的非零支持不会因原 q≠0 而消失：Galois 作用置换角代表，非零运输系数仍非零；最高角值对应的独占高 V 区域排除了来自其它角的完全抵消。该论证不要求所有地方的推前密度非零。

## 7 整数 column 证书的准确限制

对每个嵌入定义 T_σ=S_σ 或 max(S_σ,C_L)，取决于是否保留 CT。设

\[
A=\log S_{id}+\sum_{\sigma\ne id}\log T_\sigma.
\]

由上一节 A≥r log(π²/4)>0。固定 M、q，有限个嵌入的上下估计可直接相加，故全 analytic Vandermonde log 率的下、上极限均为

\[
2\kappa A+O_{M,q}(\log(\kappa+2)).
\]

无需各嵌入 D 极限存在，也无需它们的极值子列同步：逐 D 的有限和下界、上界已分别控制 liminf、limsup。

对固定 κ，原复测度的总变差项贡献 O(N)，N! 项贡献 O(N log N)，均为 o(DN)。圆周 CT 质量恒为 1，所以在全部圆半径优化时也不引入未计的负 D³ 质量项。整数 column index 满足 log I_D≥0，故对所有足够大的固定 κ，这个显示证书的 D³ 下极限严格为正。

这只能说明“真实 support Vandermonde 最大值、总变差、整数 column I_D”这一证书不能在该大 κ 方向给出负率。它不是 |det A_σ| 的下界，也不是实际辅助数范数的下界；实际 determinant 可以因积分消去小于 Andréief 的 sup 上界。fractional Γ 的 log covolume 和更强 determinant coefficient content 不受 I_D≥1 控制，仍可能给负成本。

## 8 最终审定范围

通过：几何像 fat 性、UPC 接口、RealLaw、全圆优化 JointLaw、S_σ≥π²/4，以及大 κ 的指定整数 column Vandermonde 证书限制。

未认证：固定有限 κ 的精确容量或成功与否、任何非圆优化、真实 Γ 或 determinant content 渐近、实际 determinant 的消去规模，以及整条 Brown 路线的可行或不可行。源稿已保留这些边界，本审不作进一步推广。

## 9 状态版终读

2026-10-01。终源 8c0cc00be79984aa853cf80bd81dede3937dc149566de2c3b839b39cc8c441b5 仅将“独立新稿，待审；”改为审定状态及本文链接。独立反替换后，精确恢复已审源 SHA256 31e0195b539d05e4325ff761534ad76a09e1d9c69a0728ab75bb7946d6b60471；其余数学字节未变，终读通过。
