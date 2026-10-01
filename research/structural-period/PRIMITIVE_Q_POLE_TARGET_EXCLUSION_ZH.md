# relative 弦系统的两个复 pole：全 M 目标 constituent 排除

2026-10-01。独立补充，已通过独立审读，见 [PRIMITIVE_Q_POLE_TARGET_EXCLUSION_REVIEW_ZH.md](PRIMITIVE_Q_POLE_TARGET_EXCLUSION_REVIEW_ZH.md)；不修改 PRIMITIVE_RELATIVE_EVEN_ZH.md。以下取全部 M≥3、M≠4 的原本原族；d=R+1≤L=M/gcd(M,2)。原 K 和最终固定偶齐次次数 s 同前。结论是实际 forcing 系统的一部分完整结构排除，不是全部坏模块已分离。

## 0. 结论

同一弦相位 H(v) 的有理 twisted cohomology 有一个来自 q(v)=r(v)² 两个复根的 rank2 residue 商。在本族的全部 M≠4 和全部本原角，其与物理圈 dual 配对后的无穷远特征值均不为1，故这个商**没有 normalized period 的平凡 difference constituent**。

因此可用原 K(n) 固定阶算子，在 period 系数存活的同时，把两个复-pole 商的状态压回 ordinary chord 子系统。这个操作不保证整个误差消失或非零；真正的 target 包含问题剩在 ordinary chord 与圈 dual，以及原 radial extension 中。有限处仍须在最终原族固定 shift 组合上结账。

ordinary chord 的 rank 并非总是 R：M≡2 mod4 时弦恰平行于一条零线，rank为R−1；其余情形为R。

## 1. 原域弦多项式、次数与两个复根

沿用 θ=2πa/M∈(0,π)、gcd(a,M)=1、c=cosθ、σ=sinθ、α=θ/2，

q(v)=1−2(1−c)v(1−v)，x(v)=1−(1−c)v。

令

g_a(v)=v q(v)^r f̂(4x(v)²/q(v))∈K[v]，H(v)=4σ² g_a(v)²。 (1.1)

σ²∈K，故 H∈K[v]。g_a 的有限根都简单：它是齐次实直线因子 y·r^R f(2x/r) 在不通过原点的弦直线上的限制；不同零线的交点只有原点，因此有限交点不能重合。其根皆实。

弦的方向角为 π/2+θ/2。该方向是否等于一条 f 零线可完全按根角网格判定：

- M奇：f的根角是 πk/M，gcd(k,M)=1；方向对应半整数 k=(M+2a)/2，不在网格
- 4|M：f根角是2πk/M、gcd(k,M)=1；方向对应 k=M/4+a/2，a奇，仍不是整数
- M=2L、L奇：f根角是 πk/L、gcd(k,L)=1；方向对应 k=(L+a)/2，为与L互素的整数

所以

e:=deg g_a=d−1 当 M≡2 mod4；否则 e=d。 (1.2)

最后一类恰有一条平行零线，degree只降1。

q 的两个根为 λ_±=(1±i cotα)/2，皆非实，不与 g_a 的实根重合。代入 x(λ_±)=cosα exp(∓iα)，并用 q=0 时 y²=−x²，得到完整而非渐近的值

η_±:=H(λ_±)=−(2cosα)^(2d)exp(∓idθ)。 (1.3)

即使 (1.2) 降 degree，本式也不变。

## 2. 明确的 finite-dimensional twisted quotient

取参数域 K(n)，在 v 线上定义

∇_n R=R′+n(H′/H)R=R′+2n(g_a′/g_a)R。

允许有理形式的 poles 位于 g_a q=0 及无穷远。商空间记 V_q；只允许 g_a=0 和无穷远的子空间记 V_0。全部是在 n 为不定元的 characteristic-zero 域中，不在某个共振整数 n 擅自除以零。

有精确序列

0 → V_0 → V_q → K(n)[v]/(q) → 0，

dim V_0=e−1，dim V_q=e+1。 (2.1)

自足降度证明：在 g 的根处，高阶 pole 由 ∇_n 的系数2n−j消去；在 q 根处，高阶 pole 由普通导数的非零整数系数消去，保留两个 twisted simple residues。没有 q pole 的剩余简单 g poles 可用 degree<e 的插值多项式 R 消去，最后只剩多项式。多项式最高项用

∇_n(g v^k)=g′(2n+1)v^k+k g v^(k−1)

降度，首项系数为 lc(g)[e(2n+1)+k]，所以余式 degree<e−1。此余式独立：若 ∇_n R 是该低 degree 多项式，R不能有有限 pole；要无 g-pole又必须 g|R，非零时输出 degree至少 e−1。

在 q 根 λ 附近的准确 residue 是

Res_λ[(g(v)/g(λ))^(2n) R(v)dv]。 (2.2)

正规幂级数的常项为1，其有限 jet 在 K(n,λ)，故这给原域二次 étale 代数中的 residue 映射；∇_n 的像 residue为0。简单形式 dv/(v−λ) 的 residue为1，满射成立。若在 V_q 中一个原来无 q-pole 的形式变成 exact，局部非共振之外的普通 pole 阶比较迫使其 rational primitive也无q-pole，故左端注入。

contiguity 是从 n+1 到 n 乘 H，因为 ∇_n(HR)=H∇_(n+1)R。在上述 residue 商上，它恰为乘 H mod q，两个几何特征值即 η_±。在多项式加两个 q-simple-pole 的基中，整个 contiguity 是原 K(n) 的 block triangular 矩阵。

前稿实际 forcing 的 poles 只有 q、1−q 的两端和多项式无穷远。两端 v=0,1 本来都是 g 的根，因此全部 forcing 已在 V_q 中，无需另加未控制的 poles。对足够大整数 n，rational primitive 的所有固定阶端点 poles都被 H^n 的零消掉，所以此降度给同一真实弦 moment 的合法 tail recurrence。

## 3. 与圈 dual 相乘后的真实特征值

物理圈矩阵 A_+(n) 有可逆有限极限，其谱为全部偶圈峰 M_0,…,M_r>0；已审 inverse connection给 A_+^(−1)(n) 的极限谱1/M_i。

将 q-residue 商同 s_(n+1)^+=A_+^(−1)s_n^+ 配对，对应 difference 系统的极限谱为

η_±/M_i，0≤i≤r。 (3.1)

这不是原 K 的嵌入范数账目，而是同一原域系统在 n=∞ 的 formal difference 特征值。局部临界根只用来在代数闭包对角化，未把计算用扩域当成允许的系数域。

若 η_± 是正实数，则 exp(idθ)=−1，故 2da/M 是奇整数，特别 M|2d。但 d<L：M偶时2d<M；M奇时 M|2d等价M|d而d<M。这都矛盾。事实上同理 η_± 也不可能是负实数，所以两个 η 都非实。

因此在真正 degree-saving 类，(3.1) 无一等于1，甚至无一为实数。

剩余 d=L 的类已审定恰为 M=p、M=2p（p为奇素数）及M=4。M=p时 d=p，exp(idθ)=1，η为负实，仍不能等于任何正 M_i。M=2p时 d=p，a奇，η=(2cos(πa/(2p)))^(2p)>0，而全部圈峰 M_i=4。置 ζ=exp(πia/p)、u=2+ζ+ζ^(−1)∈K₀=Q(ζ_(2p))^+，其域 degree=(p−1)/2。因 u=(1+ζ)(1+ζ^(−1))，Norm_(K₀/Q)(u)=Norm_(Q(ζ_(2p))/Q)(1+ζ)=Φ_(2p)(−1)=p。因此 Norm(η)=p^p，而 Norm(4)=4^((p−1)/2)=2^(p−1)，不可能相等。这里用的是正实 u 的实域 norm，未误多平方或漏域 degree。

所以 (3.1) 在全部 M≠4 均无1。M=4确有 η=M_i=4 的共振，但其原不含1的单 period 问题已是非零性，且本稿偶块设定本来排除它。上述为无限范围的整除/范数论证，没有检查有限角表。

## 4. 稳定 lattice 引理排除目标 constituent

引理：设差分模在 n=∞ 有一个被 shift 和逆 shift 保持的满格，且其约化矩阵为可逆常数矩阵 B∞。若该模有一个与平凡 rank1 模同构的 subquotient，则1必须是 B∞的特征值。

证明：令 z=1/n，shift作用 z↦z/(1+z)，在剩余域上为恒等。把 invariant 子空间与原满格相交并取饱和，得到稳定自由格；商格也自由、稳定。模z后得常数线性映射的精确序列，所以各 subquotient 的约化特征多项式都是原特征多项式的因子。平凡 rank1 模的任何满格基相差 z^k 乘单位，其 shift比率的常项为1，故其约化特征值为1。证毕。

本 q 商与 circle dual 都有可逆有限极限，天然给这种格；(3.1)及其非 degree-saving 补全排除1，所以其 tensor 商不含平凡 constituent。这在代数闭包上已成立，因而在原 K(n) 上也成立，完全无需先扩域找到算子再冒充原域结论。

等价地，若乘回 τ_+，其中不存在原 period 系数 τ_+ 的 rank1 constituent。不能把这里的 difference rank1 同目标 density 的 differential rank R 混同；二者经已审合法 Mellin/边界接口代表同一个归一化目标。

## 5. 可以合法做到什么，仍不能做到什么

对上述 quotient 的全部实际坐标取共同最小 scalar difference annihilator L_q∈K(n)⟨S⟩。其循环解模由无平凡 constituent 的该 quotient 的有限个副本生成，故 L_q(1)≠0；否则 S−1为右因子，将给平凡 constituent。

因此 L_q 作用于 relative 弦状态后，把 q 商压到0，即进入 ordinary chord ×circle-dual 部分，同时保留 normalized period 系数。这里的状态压回只针对弦 forcing；若施于完整原 J 序列，此前的 radial accumulator extension 仍须保留，不能读成 L_q J 已属于 ordinary chord。这里**不是**说它已消去实际 q-pole坐标的全部非齐次 lift；lift 的剩余正是 ordinary forcing，所以不能漏算。

固定 M 时阶数和原域有理系数固定。最终归一化成原 J_(n+j) 的系数和1组合后，继承同一 finite-place 格且只多O(log n)高度。若为方便临时在分裂域写λ_±，应把 quotient、共同 annihilator 全部以 K[n] 的 q伴随矩阵构造或按 Galois下降；上述 constituent排除保证这一下降不会因该 quotient自身新增平凡目标。

本稿没有证明 ordinary chord kernel 与圈 dual 不含平凡因子，也没有证明 radial extension 在实际坏 cyclic 子模上 split。恰恰相反，若目标出现，它只能经这些剩余结构出现。每个实际滤波还必须检验最终误差非零，并对所有原 K 嵌入保留正确 period 主项。该结论关闭了复 q-pole quotient 的一个具体可能来源，不关闭全族。

## 6. 一手文献对照与不适用的捷径

已下载并读 Keiji Matsumoto, Relative twisted homology and cohomology groups associated with Lauricella's F_D, arXiv:1804.00366，§3 的relative exact sequence、§8 Theorem8.2、§9 Proposition9.1。原文在所有参数（包括整数）保留relative边界空间，恰说明不能在共振时把ordinary exact视为relative零；本文改用不定元n的明确有理降度，并只在足够大整数尾部使用端点消失。

同时读 Nishiyama–Takayama, Incomplete A-Hypergeometric Systems, arXiv:0907.0745v3，§2 Definition1/Theorem1、§3 contiguity方法。其一般 incomplete holonomic 定理并不证明具体 extension split，也不保证目标系数存活。本文的 (1.3)、degree分类和∞特征值排除均另行证明，不从一般闭包中推断。
