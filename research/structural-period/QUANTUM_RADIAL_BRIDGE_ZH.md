# 固定有理关系的全局后果：真实径向极限与无界 Kummer 次数

日期：2026-09-30。**主猜想未证明。** 本文停止改进逼近误差，直接从一个固定有理关系推出一个全分母、无限素数的结构性必要后果。它不是新的充分证明：缺少的仍是将复周期消失转换成有限处幂下降的独立定理。下文反而精确说明，在现有定理下，假想非零关系产生的径向常数必须具有无界 Kummer 次数，而不会自动下降。

## 1. 固定类与外部定理

经仓库已有有理可逆约化，固定偶数 M≥4，ζ=exp(2πi/M)，F=Q(ζ)，I={a:0<a<M/2,(a,M)=1}。固定 q∈Z^I\{0}，反设

\[
\sum_{a\in I}q_a\Lambda(\pi a/M)=0.\tag{H}
\]

在 Bloch 群中使用整类

\[
\beta=M\sum_{a\in I}q_a\bigl([\zeta^a]-[\zeta^{-a}]\bigr)\in B(F).\tag{1}
\]

M 杀掉根单位在 F× 中的挠性，所以每个 M[ζ^a] 的边界 Mζ^a∧(1−ζ^a) 为零，式(1)确实是整 Bloch 类，不只是形式记号。

根单位符号 [ζ^a]（a∈I）构成 B(F)⊗Q 的基，见 Neumann–Yang §4 PDF第9页对 Bloch 的明确引述；也可由仓库已有全嵌入非退化矩阵和 Borel 秩定理恢复。因此 β 在 B(F)⊗Q 中是非零的：它等于 2M∑q_a[ζ^a]。

CGZ 的 Theorem1.2 给出在排除只依赖 F 的有限素数后

\[
R_\eta:B(F)/\ell B(F)\hookrightarrow
F(\eta)^\times/F(\eta)^{\times\ell},\tag{2}
\]

其中 ℓ 为素数，η 为本原 ℓ 次单位根。B(F) 有限生成，β 非挠，所以再排除固定有限多个素数，β modℓ 非零，进而 R_η(β) 非平凡。这里没有用反设(H)，也没有使用未经证明的实—有限处比较。

## 2. 一个与同一个 q 绑定的量子乘积

对 |w|<1，定义

\[
\Psi_q(w)=\prod_{a\in I}
\left(\frac{(\zeta^a;w)_\infty}{(\zeta^{-a};w)_\infty}\right)^{Mq_a},
\qquad (x;w)_\infty=\prod_{k=0}^\infty(1-xw^k).
\tag{3}
\]

它在单位圆盘内全纯且无零点。M 为偶数使常数项

\[
\prod_a\left(\frac{1-\zeta^a}{1-\zeta^{-a}}\right)^{Mq_a}
=\prod_a(-\zeta^a)^{Mq_a}=1.
\]

其 Taylor 系数属于 O_F：每个正或负整数幂因子都有整系数形式展开，每阶只依赖有限个因子。因此 Ψ_q∈1+wO_F[[w]]。这仍不意味着它是模函数或可跨越单位圆解析延拓。

## 3. 任意 ℓ≡1 mod M 的精确径向常数

固定奇素数 ℓ≡1 mod M，η 为任意本原 ℓ 次根。沿 w=ηe^{-t}、t→0⁺，按 k=ℓj+s 分组。

对单位根 x≠1、0≤a<1，Euler–Maclaurin 给

\[
\sum_{j\ge0}\log(1-xe^{-h(j+a)})
=-\frac{\operatorname{Li}_2(x)}h
+(1/2-a)\log(1-x)+O_x(h).\tag{4}
\]

这里 log 沿 e^{-u}x 的径向取定；函数及导数在 u≥0 光滑且尾部指数衰减，故固定 x 的余项足够用于本式。下面 ℓ 先固定，不声称 O 常数对 ℓ 一致。

有限分布恒等式给

\[
\sum_{s=0}^{\ell-1}\operatorname{Li}_2(\zeta^a\eta^s)
=\ell^{-1}\operatorname{Li}_2(\zeta^{a\ell})
=\ell^{-1}\operatorname{Li}_2(\zeta^a).
\]

因此

\[
\log\Psi_q(\eta e^{-t})
=-\frac M{\ell^2t}\sum_aq_a
\bigl(\operatorname{Li}_2(\zeta^a)-\operatorname{Li}_2(\zeta^{-a})\bigr)
+\log C_\eta+O_{M,q,\ell}(t),\tag{5}
\]

\[
C_\eta=\exp\left[
M\sum_{a\in I}q_a\sum_{s=0}^{\ell-1}(1/2-s/\ell)
\bigl(\log(1-\zeta^a\eta^s)-\log(1-\zeta^{-a}\eta^s)\bigr)
\right].\tag{6}
\]

所有因子非零，因为 (ℓ,M)=1。故 C_η 是一个明确的非零代数数，分支由径向过程确定。

### 定理 1：真正使用反设的地方

在(H)下，式(5)的 1/t 项**精确为零**，所以

\[
\boxed{\lim_{t\to0^+}\Psi_q(\eta e^{-t})=C_\eta\ne0.}\tag{7}
\]

原因是 Li₂(ζ^a)−Li₂(ζ^{-a})=4iΛ(πa/M)。这对每个这样的 ℓ 及每个本原 η 成立，因而作用于一个稠密的根单位边界点集。这里得到的是实际径向极限，不是先除去一个发散指数后的正则化常数。

**没有推出的内容：** 跨边界全纯、模变换律、所有方向一致极限、统一高度界或 C_η 属于 F(η)。

## 4. 常数的 Kummer 类与精确扩域次数

令 CGZ 的循环二重对数

\[
D_\eta(x)=\prod_{s=1}^{\ell-1}(1-\eta^sx)^s,
\quad
P_\eta(\beta)=\prod_a
\left(\frac{D_\eta(\zeta^a)}{D_\eta(\zeta^{-a})}\right)^{Mq_a}
\in F(\eta)^\times.\tag{8}
\]

由于 ℓ≡1 mod M，ζ^a 自身就是 ζ^a 的一个 ℓ 次根；所以 CGZ 公式(7)–(8)中的 Kummer 扩张在此不再扩大 F(η)。形式类(1)的总系数为零，D_η(1) 的归一化因子恰好相消。故 R_η(β) 就是式(8)的模 ℓ 次幂类。

将式(6)提升到 2ℓ 次方，消去所有有理指数，得到

\[
C_\eta^{2\ell}
=\prod_a\left[
\left(\frac{1-\zeta^{a\ell}}{1-\zeta^{-a\ell}}\right)^\ell
\left(\frac{D_\eta(\zeta^a)}{D_\eta(\zeta^{-a})}\right)^{-2}
\right]^{Mq_a}.
\]

第一项等于 ∏(-ζ^a)^{ℓMq_a}=1，故

\[
\boxed{C_\eta^\ell=\pm P_\eta(\beta)^{-1}.}\tag{9}
\]

ℓ 为奇数，±1 是 ℓ 次幂，因此符号不影响 Kummer 类。

### 定理 2：假想关系强迫无界次数，而非自动下降

对所有充分大素数 ℓ≡1 mod M，若(H)成立，则实际径向极限满足

\[
\boxed{[F(\eta,C_\eta):F(\eta)]=\ell.}\tag{10}
\]

**证明。** β 非挠及 CGZ 单射给 P_η(β) 在 F(η)×/F(η)×ℓ 中非平凡。F(η) 含全部 ℓ 次单位根，所以式(9)定义的非平凡 Kummer 扩张恰有素数次数 ℓ。证毕。

因此单个关系给出的不是“有限调节子消失”，而是一个很具体的兼容图景：指定复嵌入的反对称调节子坐标为零，同时几乎所有有限 Kummer 检测器非零；量子乘积的真实径向值记录后者，且扩域次数随 ℓ 增长。

## 5. 若能补上一条怎样的定理，才会闭合

例如，若能**独立**从(H)及此特定量子乘积结构证明：存在一个与 ℓ 无关的正整数 b，使 C_η^b∈F(η) 对无限多个充分大 ℓ≡1 mod M 成立，那么取 ℓ∤b，由(9)及 Bézout 指数立即推出 C_η∈F(η)，与(10)矛盾。

等价地，证明这些实际径向值对 F(η) 的扩域次数在无限 ℓ 上有统一上界，也足够。本文没有证明这条下降。

CGZ §7.3 Theorem7.5 在 Nahm 和的情形确实得到类似的有界次幂下降，但那里使用**模性产生的精确变换恒等式**。不能把单个 dilogarithm 行动的消失替代该假设。此处 Ψ_q 也没有被证明属于其 Nahm 和/模函数类别。

## 6. 为什么整系数加有限径向值仍不足以下降

甚至 Z[[w]] 中有界整数系数也不足以强迫 w=1 的代数径向值属于 Q。取任意代数无理 α∈(0,1)，令

\[
a_n=\lfloor(n+1)\alpha\rfloor-\lfloor n\alpha\rfloor\in\{0,1\},
\quad f_\alpha(w)=(1-w)\sum_{n\ge0}a_nw^n\in\mathbb Z[[w]].
\]

其系数在 {−1,0,1} 中。由 ∑_{n<N}a_n=⌊Nα⌋ 及 Abel 求和，lim_{w→1^-}f_α(w)=α∉Q。该例不具有本文量子乘积的全部结构；其作用仅是排除“整系数+有限代数径向极限自动给基域下降”这个逻辑捷径。

同理，Pólya–Carlson 型结论需要真正解析延拓假设，不能由稠密径向极限替代。

## 7. 证明状态与来源核查

本稿新增的是由固定关系得到的具体全局必要后果(7)、与有限 Kummer 类的精确联系(9)、以及非零方向下的次数结论(10)。它没有建立所需的统一下降，因而没有证明主猜想；不能把“指出足够桥梁”登记为完成。

外部输入与实际审读：

- Calegari–Garoufalidis–Zagier, *Bloch groups, algebraic K-theory, units, and Nahm’s Conjecture*, arXiv:1712.04887v3，首稿2017-12-13，v3为2021-04-06。本轮实际读 Theorem1.2、1.6，公式(7)–(8)，§2.2 的定义及 §7.3 Theorem7.5 的模性步骤；没有将模性结论移植给本乘积。https://arxiv.org/html/1712.04887v3
- Neumann–Yang, *Rationality problems for K-theory and Chern-Simons invariants of hyperbolic 3-manifolds*，作者PDF含1996-03五项关系勘误。实际读§2 Borel定理、§4 PDF第9–10页的根单位Bloch基、Conjecture4.1及Prop4.3；它明确保留单个嵌入的单射为猜想。https://www.math.columbia.edu/department/neumann/preprints/cs2.pdf
- Euler–Maclaurin展开(4)、径向常数(6)、次幂恒等式(9)和上述整系数反例均由本稿直接推导。此处不需要有限数值实验，不主张文献首创性。
