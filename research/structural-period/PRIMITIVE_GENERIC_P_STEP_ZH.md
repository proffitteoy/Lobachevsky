# 同一 primitive 圈传递的 generic p 步谱与实际共振

2026-09-30。全文已通过独立审定，见 [PRIMITIVE_GENERIC_P_STEP_REVIEW_ZH.md](PRIMITIVE_GENERIC_P_STEP_REVIEW_ZH.md)。本稿只研究同一个圈算子；不把其 generic 谱解释为 triangle raw 余项的单位性。

## 0. 可直接使用的结构

固定首一整数多项式 f=f_M，R=deg f，d=R+1，记

\[
A=4-X^2,\quad F=Af,\quad W=Af^2,
\quad g=Xf-Af',\quad \deg g=d,\quad\operatorname{lc}(g)=d.
\]

取奇素数 p>2d。为同时使用后面的光滑与半单结论，可统一排除

\[
p\mid 2d\, f(2)f(-2)\operatorname{disc}(f)\operatorname{disc}(g).
\tag{0.1}
\]

实际 f_M 的这些非零整数固定，只排除有限素数。determinant 恒等式本身不需要 disc(g)；它仅用于 g 的互异根与乘 Z 的半单性；W(x_i) 可以重复，不能由此宣称 p 步传递的特征值互异。

令 t 为超越参数、k=F_p(t)、Z=X^p。原圈算子为

\[
\mathcal T_t(Q)=FQ'+(2t+1)(Af'-Xf)Q
=FQ'-(2t+1)gQ.
\tag{0.2}
\]

它是 k[Z]-线性算子，按 1,X,…,X^(p−1) 基写成 p 阶多项式矩阵。精确有

\[
\boxed{\det_{k[Z]}\mathcal T_t
=-\bigl((2t+1)^p-(2t+1)\bigr)g(Z).}
\tag{0.3}
\]

其 generic 余空间 V_t=k[X]/im T_t 有 k 维数 d。乘 Z 的特征多项式恰为 g(z)/d。对原有理圈传递矩阵 𝔄(t)，按正确顺序形成

\[
\mathsf P_p(t)=\mathsf A(t)\mathsf A(t+1)\cdots\mathsf A(t+p-1).
\]

则

\[
\boxed{\det(\lambda I-\mathsf P_p(t))
=\operatorname{Res}_z\bigl(g(z)/d,\lambda-W(z)\bigr).}
\tag{0.4}
\]

右侧与 t 无关，全部 degree 均为固定 d。它是 generic 有理函数恒等式，不是实际整数 t 的逐步 unit 定理。

实际 b∈F_p 时，(0.3) 前因子恒为零；在 F_p(Z) 上 T_b 的 rank 恰 p−1。特别，F_p[X]/im T_b 包含一个自由 F_p[Z] 方向，不能通过普通特化继承 generic 的 d 维 quotient。

## 1. rank-one p-curvature 的自足计算

置 a=2t+1，

\[
\ell=\frac{A'}{2A}+\frac{f'}f=-\frac gF,
\qquad\nabla_a=\partial_X+a\ell,
\qquad\mathcal T_t=F\nabla_a.
\]

在 k(X) 上 ∂_X^p=0。Leibniz 公式给 ∇_a^p 与每个乘法算子可交换，因此 ∇_a^p 本身是乘法算子；其乘子是 a 的次数至多 p 的多项式，最高项为 a^p ℓ^p。

对每个 a₀∈F_p，在可分二次扩张 y²=A 中，ℓ=(yf)'/(yf)，故

\[
\nabla_{a_0}=(yf)^{-a_0}\partial_X (yf)^{a_0}.
\]

∂_X^p 在该可分扩张上仍为零：它是导子并在 k(X) 上为零，故在可分代数扩张上只能为零。因此 ∇_(a₀)^p=0。上述 degree≤p 的乘子在所有 a₀∈F_p 消失，得到

\[
\boxed{\nabla_a^p=(a^p-a)\ell^p.}
\tag{1.1}
\]

这是明确的 p-curvature 计算，不使用任何非零密度或 generic rank 假设。

将 k(X) 视为 k(Z) 上 p 维空间。(1.1) 的 determinant 给

(det ∇_a)^p=((a^p−a)ℓ^p)^p，

由域中 Frobenius 单射可得 det∇_a=(a^p−a)ℓ^p。乘 F 的 determinant 为其纯不可分 norm F^p=F(Z)，于是

\[
\det\mathcal T_t=F^p(a^p-a)(-g/F)^p=-(a^p-a)g(Z).
\]

该式两边已在 k[Z] 中，故从分式域返回即为 (0.3)。

## 2. 同一个 degree-d quotient 及 Z 的谱

对任意整数 k₀≥0，

\[
\mathcal T_t(X^{k_0})
=-[k_0+d(2t+1)]X^{d+k_0}+\text{低次项}.
\]

由于 t 超越，首系数非零；逐最高项消去给 V_t 的基 1,…,X^(d−1)。这里模掉的是线性像，而非多项式理想。

乘 X^p 保持 im T_t，因为 ∂X^p=0，所以 V_t 自然为 k[Z] 模。p 阶 presentation 的 determinant 为非零常数乘 degree-d 的 g(Z)。在 PID k[Z] 上作 Smith 分解，有限 torsion 模各 invariant factor 的乘积为 g/d；Z 在该 d 维 k 空间上的特征多项式正是这个乘积。因此

\[
\chi_{Z|V_t}(z)=g(z)/d.
\tag{2.1}
\]

若 disc(g) 非零 mod p，该乘法算子半单，特征值为 g 的互异根；若不排除此素数，(2.1) 仍成立，但不得宣称半单。

## 3. 原传递的完整 p 步，与独立的 determinant 核验

乘积法则给准确 intertwining：

\[
\mathcal T_t(WQ)=W\mathcal T_{t+1}(Q).
\tag{3.1}
\]

所以乘 W 从 V_(t+1) 到 V_t 的矩阵，正是原定义的 𝔄(t)。连乘 p 次以后 T_(t+p)=T_t，而 W(X)^p=W(Z)，故 P_p(t) 正是 V_t 上乘 W(Z)。由 (2.1) 的线性代数函子性即得 (0.4)，不需要猜测每个 entry。

令 V=|f(2)f(−2)|、Δ=disc(f)。旧 Dixon–Anderson 的同一 determinant ratio 为

\[
r(t)=\frac{V^3\Delta^2[(2t+1)(2t+2)]^{d+1}}
{(t+1)^2\prod_{j=1}^{2d}(2dt+d-1+j)}.
\]

在 F_p(t) 中使用 ∏_(j∈F_p)(t+j+c)=t^p−t（c∈F_p），直接得

\[
\prod_{j=0}^{p-1}r(t+j)
=\frac{4V^3\Delta^2}{d^{2d}}=\prod_{g(x_i)=0}W(x_i).
\tag{3.2}
\]

这与 (0.4) 的 determinant 完全一致。约分发生在有理函数域中；不得先把 t 取为 F_p 元素而做 0/0 消去。

## 4. 实际 b 的共振，以及为什么普通特化不合法

实际 b∈F_p 时 a=2b+1∈F_p。取 e∈{0,…,p−1} 满足 e=a/2，并取 a 的任一整数代表，令 H=A^e f^a。则 ∇_a=H^−1∂H。在 F_p(X) 作为 F_p(Z) 上 p 维空间的意义下，∂ 的核就是 F_p(Z)、维数1，因此 T_b 的 rank 恰 p−1。

故 T_b 在 F_p[Z] 上的 cokernel 具有自由 rank1；其 F_p 维数无限。这个 free 方向正是 ordinary Cartier 所读出的方向。generic quotient 的固定 d 维数、(0.4) 的固定谱，均不能替代对该方向和整格的特化分析。

若置 t=b+ε，则

\[
(2t+1)^p-(2t+1)=2(\varepsilon^p-\varepsilon),
\]

\[
\boxed{\det\mathcal T_{b+\varepsilon}
=2\varepsilon(1-\varepsilon^{p-1})g(Z).}
\tag{4.1}
\]

因此在 F_p(Z)[[ε]] 中 determinant 的 ε 赋值恰1。但在未倒 g 的 F_p[Z][[ε]] 格中，g(Z) 不是单位，必须保留。准确 kernel、cokernel 和 Bockstein 的整格分析另稿进行；不能只凭 (4.1) 猜测所有 principal minors、任意给定向量或 raw 配对的赋值。

此外，原 𝔄(t) 的 char-0 rational formula 自身具有坐标奇异步；已审 CIRCLE_RELATIVE_FROBENIUS §4 给其约分 determinant 的全部显示零/极点。完整 F_p 周期不可避开它们。逆传递改选的 CRT 格可能减少可见极点，但仍须在相应格上证明运输，不能与 generic product 混用。

## 5. period 与相对边界必须放回的位置

本稿 quotient 的 period 输入仍是同一圈条件 M_n s_n=ℓ；真实 triangle J_n=V_n s_n 的 period coefficient 为1。非kernel Hermite 桥已由 CIRCLE_RELATIVE_FROBENIUS 严格给出

pS_n=(−1)^n T_n(C) mod p。

它只使圈微分 exact，不把 triangle 的弦项变成零。实际 central-carry 存在完整比例区间，其物理偶空间的 circle Cartier 全为零；M4 上同一 primitive raw A 却有真实 p^(−2) 分母。故即使 (0.4) 或 ε-Smith 完全明确，也不能单独解决原 raw 的单位性。

同一 triangle 已有显式非齐次结构

V_(n+1)=V_n A_+(n)+C_n，

C_n(k)=∫₀¹H(v)^n c_k(n,v)dv，c_k∈K(n,v)。

其中 q(v)=0 的两个复点、弦端点与 H 的根必须在相对有理余式中保留。下一具体问题是：将这组 forcing 按与圈同一个整格送入 (4.1) 的共振方向，并证明所需 q 方向的实际配对；不是只取 generic 谱，也不是对未知实 period 关系做非法共轭。

## 6. 一手来源的实际使用

已下载并阅读 N. Katz, *Nilpotent connections and the monodromy theorem*, Publ. Math. IHÉS39 (1970), §§5.0–5.1 与 Theorem7.2：
<https://web.math.princeton.edu/~nmk/old/nilpconn.pdf>。

该文定义 p-curvature，区分零 p-curvature 的 Cartier descent，以及光滑情形的 relative-Frobenius Cartier 同构。本稿的关键 rank-one 公式 (1.1) 用自足多项式插值证明，并且实际整数 b 正是零 p-curvature 而非 generic 情形。Katz 的 relative 指基底 Frobenius twist，不自动构成 triangle/boundary pair 的相对运输。

原 moment quotient、Dixon–Anderson ratio、period coefficient 和 triangle forcing 使用本项目同对象报告的准确公式。没有援引一般 Hasse–Witt generic 可逆结论，没有给任何移动素数非零密度，也未证明主猜想。
