# 偶 dyadic 全 word origin 行：独立审读

2026-10-01。审读 EULER_EVEN_DYADIC_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md。
最终源 SHA256：2154da4e86ef7d58f7c5dc0d983e6827e938004c3017e8d5e13ba3e2fab7c7e9。
初审源为 6f809a71b64cc6a7e6fb14c20ce3c966cab47c9baf49d4189ca56815837f9939；最终修订明确了 §7 的投影/群轨道运算次序，已核对修改与最终哈希。

**最终源全部通过。** 本审独立核对实际原模块、三个 cusp 的全局增长、两个 Liouville 步骤及全部低 log 行；不从 ambient +1sector 推出允许 neutral 系数的像满射。未修改被审源，

## 1. 输入、实际商和三个 cusp 界

有限 dyadic sum 的原 target 常数确为 Σλ_j η_c=η_c。每项 G_c(2^jτ) 有相同原常数，不需要把另一条 η 关系作 Galois 运输。r/q 与 Taylor 坐标仍沿用原规范；λ_j∈Q 保证系数留在原 K。是否构造可用返回另受输入非零、首频及原算术约束，并未由本判据免费解决。

Γ(2) 的 target orbit 有奇分母；乘任何有限2^j再约分，分母仍奇。G 的 Lambert denominator 1+q^m 在这种 cusp 无1/ε共振 pole。因此原 target 分支至多一个 homogeneous Legendre log，加非负 Puiseux；L₂ kills 这条 homogeneous log，剩余非整数 forcing 指数 λ−1>-1。S-fixed forcing 由此实际全纯，不含过去一般 meromorphic forcing 中可能出现的 simple-pole 例外。

origin 的所有原分支为非负 Puiseux、至多log²；forcing 为非负 Puiseux且finite monodromy。infinity 的 theta₂² 提供 x^−1/2 因子，即使 G 的 rational-cusp polynomial 部分贡献 ε^−1，加上 weight 因子也只增加有限次 log。故原函数在∞至少 x^−1/2·log^k 衰减；L₂至多将其变成 x^1/2·log^k。finite forcing 的代数性另外保证无 log。

这些界对有限各 oldform 的 Γ(2) 分支及额外加入的 H、τH 均成立，因而是整个实际 V/W 的界，不只是指定 seed 的一条路径。

## 2. E1 的完整常数通道

直接用 (X−I)T/n=P−I，R=0 时得到

(X−I)p+(S−I)k=0。

因此一次 period pair(p,k)在 origin 单值；其实际 origin germ 无负幂，故 ordinary analytic。第二次 origin Euler 的 Taylor 乘子均非零，所以 Qw 可填所要求的 Θ²-log消失，确迫一次 period Pβ(p,k)为常数，不会漏掉 Θ² 允许的常数例外。

target 差为非零 scalar (1−z^−1) 乘 P_(β,1)(p−Sk)。forcing 的 target local injection 适用，因为所有非整数指数>-1，其完整 collision Beta multiplier 非零。于是 q=p−Sk 满足 Sq=q。结合上式，这等价于 SXp=p。

反向，SXp=p 给 Xp=S^−1p。直接代完整 B₀、B₁ 可核 pair(p,S^−1p)同时固定；其实际 period 全球单值。finite 0、1处指数严格>-1，故单值后无负整数 pole；∞的 Euler增长至多 x^1/2 加log，严格低于一次。该函数是 entire sublinear-growth 函数，Liouville/Cauchy估计迫其为常数。

这里 Euler增长可由 contour 分成 bounded部分与 moving-point附近得到：bounded部分为O(x^−β log^k)，远处输入 x^α 的部分为O(x^α log^k)，取 α≤1/2。没有把“形式不变量”直接宣称为零。

又 Sq=q 且 forcing target>-1，h_q 全纯，闭target Pochhammer缩圈为零。因此 Pβ(p,k)为同一常数。这证明 E1 的必要性和充分性针对完整 forcing log，而不只其最高项。

## 3. 唯一 original infinity lift 与真正零 period

π=L₂ 的 kernel 在实际 V 中恰为完整二维 Legendre 齐次空间（V 已包含它）。若 SXp=p，任意 lift r 的 (S₀X₀−I)r落在该 kernel。

Legendre infinity monodromy的两个特征值均为−1；可能有Jordan，但减I后的特征值均为−2，仍可逆。因此唯一 subtract 一个 homogeneous向量可得 πρ=p 且 S₀X₀ρ=ρ。这里只解原实际矩阵的有限线性系统；其中真实 η 常数不能删除。

pair(ρ,X₀ρ)在一次 B₀、B₁下同时固定，直接矩阵代入即证。其实际 period 全球单值。finite 0、1处没有负整数 exponent；∞输入原函数衰减至少 x^−1/2，Euler结果为O(x^−min(β,1/2)log^k)，在β=1/2碰撞处仍衰减。故该 entire 函数在∞趋0，严格恒零。

这就是 Pβ(ρ,X₀ρ)=0 的实际解析证明，不是假设所有 formal convolution invariants 都在真实 kernel。

## 4. 三次 log 精确迫 E2

q₀=X₀ρ−κ 的 forcing πq₀=S^−1p−k 为 S-fixed，故 target forcing analytic。Legendre inhomogeneous equation有analytic particular解，剩下只能是target homogeneous analytic/log pair。因此

Δ=(S₀−I)q₀=(I−X₀)ρ−(S₀−I)κ

是 target analytic homogeneous解 τH 的倍数。

origin constant rows有 f₂X₀=f₂、f₁X₀=f₁+2t₀f₂、f₀X₀=f₀+t₀f₁+t₀²f₂。因 f₂下降forcing且X-fixed，R=0使

f₂ρ=f₂(S₀−I)b，f₂(S₀−I)κ=0。

故已审完整三次log行中的额外 f₂δ 乘子项消失，剩下

c₃=f₂(S₀−I)b/(3t₀)+f₁(S₀−I)κ/(6t₀²)
=−f₁Δ/(6t₀²)。

f₁ 在 C·τH 上非零，所以 c₃=0 iff Δ=0，即 E2。E2又使 q₀ 原函数 target 全纯；其target period为0，与上一节零period相减恰得

P_(β,1)κ=−P_(β,0)ρ。

因此消掉的是完整 finite parts，而非凭某个有限 jet 猜所有 E_n 自动为零。

## 5. 独立复算 E3/E4：所有 multiplier项确相消

为避免变量重名，记 t=t₀，u=(S₀−I)b−ρ，D=f₂a，A=f₂ρ。令第一、第二次origin乘子的 derivatives 为 bβ,dβ 与 bγ,dγ。E2给

f₂δ=0，f₁δ=−2tA，f₀δ=−tR₁−t²A，δ=(S₀−I)κ；
E₀κ=−(R₀+bβR₁+dβA)。

把这些直接代入完整 r_j,C_j,q_j 的已审差分公式：在 c₂ 中，第一块的 A 系数 [2(bβ+bγ)−t]/(2t) 与第二块恰相消，得

c₂=D+f₁u/(2t)。

在 c₁ 中，A 的全部 dβ+dγ+2bβbγ 项同样精确相消，剩

c₁=f₁a+2(bβ+bγ)D+[f₀u+(bβ+bγ−t/2)f₁u]/t。

若 c₂=0，则 f₁u=−2tD，遂得

c₁=f₁a+tD+f₀u/t。

这个消去甚至可在把上述 multiplier derivatives 当独立符号时核验，不需要猜 digamma/trigamma 数值。

又 f₂u=0。用原未平移 rows 的 f₁、f₀展开，c₂=0恰为4D−Tc(u)=0；再乘 t 后 log16项由 f₁u=−2tD 消去，c₁=0恰为2Tc(a)−4D+Hc(u)=0。因此 E3/E4 的 signs、4、2和中间 tD 全部正确。

## 6. 整条函数的充分性

E1使 forcing 双Euler的origin非finite部分至多 constant·logx，Θ²严格杀掉它；剩余 rhs无log且x⁰常数为0。Qw最多log⁴，其最高log coefficient满足 homogeneous L₄，constant由rhs的x⁰约束为0，因此整条为0。

随后log³、log²、log¹依次满足同一homogeneous L₄的三角方程，E2、E3、E4分别使其ordinary origin常数为0。L₄的ordinary analytic齐次解由常数唯一决定（n≥1的leading recurrence因子n⁴非零），所以每次消去整条log coefficient。

原输入及两次Euler在origin均无负Puiseux幂，finite noninteger monodromy部分也无新增log链。因此剩余germ在有限覆盖全纯。必要性与此充分性相合；没有将有限个常数检验无条件推广为所有函数。

## 7. primitive C轨道的 parity 判据

对 L=2^hM，列指标 C=SX=[[1,−2],[2,−3]]=−I+N，N²=0、Np=2(a−b)(1,1)。故

C^kp=(−1)^k[p−2k(a−b)(1,1)]。

若偶 k 给 C^kp=−p，则减坐标得2(a−b)=0 modL，继而2p=0，和 primitive L>2 矛盾。奇 k 给 −p 的条件是L|2k(a−b)。由于 M 奇，可用奇 k 吸收所需 odd部分；存在这样的奇 k恰要求v₂(a−b)≥h−1。

因此不含自身负向量的轨道对恰为v₂(a−b)<h−1，每对的 signed orbit sum给一个独立+1 invariant。h=1为空，h≥2时primitive axis a odd,b=0确满足条件。此独立性依赖已审实际primitive additive基，未从冗余symbols直接推非零。

实际 W 的 +1sector 必须是 W∩Fix(C)=E_C(W)。计算上应先由允许seed的所有群轨道张成 W，再将 E_C 作用于这些轨道向量；不能把已投影seed再任意取群轨道后仍称其为fixed sector，因为 C 在偶层并非central。最终源已经明确采用这个正确次序，并明确警告相反次序不保持 Fix(C)；本处范围问题已解决。

## 8. 认证范围

E1–E4给有限dyadic原模块的完整剩余行，并保留实际period常数。ambient +1sector非零不等于允许λ_j（Σλ_j=1）的neutral像满射，也不提供满足这些行的新word。

本稿没有新的非1 root相位返回、容量值或adelic胜出。任何后续建设性用途仍需对指定λ、原关系、首频和dyadic算术成本逐项核准。
