# 原 triangle forcing 的固定维 Cartier frame 与必须保留的边界

2026-09-30。全文通过独立逐式审定，见 [PRIMITIVE_RELATIVE_CARTIER_FRAME_REVIEW_ZH.md](PRIMITIVE_RELATIVE_CARTIER_FRAME_REVIEW_ZH.md)。本文使用同一 PRIMITIVE_RELATIVE_EVEN_ZH.md §4 的已推显式 forcing；不把下述固定维像空间称为已经完成的 raw p-adic 运输。

## 0. 结论

固定 M≠4，R=2r≥2、d=2r+1，最终固定偶齐次次数 0≤s≤R。原角 θ 满足 0<θ<π，c=cosθ∈K、b_θ=1−c，

\[
x(v)=1-b_\theta v,\qquad
q(v)=1-2b_\theta v(1-v),\qquad
X(v)=2x(v)/\sqrt{q(v)},
\]

\[
H(v)=q(v)^d W(X(v))\in K[v],\qquad\deg H\le2d.
\]

同一 triangle 传递的 forcing 是

\[
C_n(k)=\int_0^1 H(v)^n c_k(n,v)\,dv,
\quad 0\le k\le r,
\tag{0.1}
\]

其振幅 c_k 见下一节。排除固定的坏素数，并先在所用 n 的实际整格中确保 c_k 系数可约化。取 p>3r+1+s，写 n=ap+b，0≤b<p。

对无根式、系数保留到 Frobenius twist 的 Cartier 算子 𝒦_p，精确有

\[
\boxed{\mathcal K_p(H(v)^n c_k(n,v)dv)
=H^{[p]}(V)^a\,\eta_{p,b,k}(V),}
\tag{0.2}
\]

其中 [p] 表示对多项式系数作 Frobenius，V 是 target 坐标。每个 η 落在同一个至多 2d+4 维的空间

\[
\boxed{\operatorname{span}\left\{
V^j dV\ (0\le j<2d),\ 
\frac{dV}{V},\frac{dV}{V-1},\frac{dV}{q^{[p]}(V)},
\frac{VdV}{q^{[p]}(V)}\right\}.}
\tag{0.3}
\]

该 frame 完整保留 q 的两个复零点。维数与 p,b 无关；它没有断言相关矩阵满秩。若 a 在比例素数窗口上有界，不抽出 H^[p]^a 的完整像也仍在固定维有理微分空间内。

## 1. 原 forcing 的统一 pole 账本

原圈降度为

\[
WX^{2k}=\sum_{l=0}^r\mathsf A^+_{lk}(n)X^{2l}
+\mathcal T_n(Q_k),
\]

其中 Q_k 奇，degree≤d+2k≤4r+1。完整振幅是

\[
c_k(n,v)=q^{(s-1)/2}v f(X)Q_k(X)\frac{q'}{1-q}
-\frac12\sum_{j=1}^d
\frac{q^{s/2+j-1}W(X)X^{2k}}{dn+s/2+j}.
\tag{1.1}
\]

所有 q、X 在 (1.1) 中按 v 代入。由于 f 偶、Q_k 奇、s 偶，根式成对消去，故 c_k∈K(n,v)。下面不单独丢掉任何两项之间的抵消；仅给包含全部项的统一上界。

第一项中 degree(fQ_k)≤6r+1。每个奇次 X^u 连同 q^((s−1)/2) 产生整数幂 q^((s−1−u)/2)，所以 q 的 pole 阶至多

\[
L_\theta=3r+1-s/2.
\tag{1.2}
\]

其余显式分母 1−q=2b_θv(1−v) 至多在 0、1 各给一阶 pole。尽管原表达式可进一步消去部分端点因子，本 frame 保守保留这两个点。

第二项中 deg(WX^(2k))≤2d+2k，最大 q-pole 阶发生于 j=1、k=r，也不超过 3r+1−s/2。分母 dn+s/2+j 与 v 无关，不能为此省去其实际 p-adic 格费用。

在 v=∞，X(v) 有有限值；第一项增长阶至多 s−1，第二项至多 s+2d−2。因此将 dv 计入后，振幅微分在∞的 pole 阶至多 s+2d。结论是

\[
\operatorname{poles}(c_kdv)\le
L_\theta[\operatorname{div}(q)]+[0]+[1]+(s+2d)[\infty].
\tag{1.3}
\]

此处 div(q) 只表示两个有限零点各一次。好素数需保持 q 的次数2、平方自由及 q(0)q(1)=1；所需排除条件为固定数域中 b_θ 与 sin²θ 的范数所含有限素数，连同原 f、2T 的坏素数。

## 2. Cartier 的 pole 缩减，引出固定维数

在任何局部参数 u 中，一阶微分 Laurent 展开为 Σ_j a_j u^jdu。Cartier 只读取 j=ep−1，输出 exponent e−1。因此一处 pole 阶 m≥1 变为至多

\[
1+\left\lfloor\frac{m-1}p\right\rfloor
=\left\lceil\frac mp\right\rceil.
\tag{2.1}
\]

这是 Cartier 的坐标相容性质；无根式相对版本把该点送到其 Frobenius twist。regular 点不会凭空产生 pole。

H 多项式不会增加有限 pole。对 H^b c_kdv，q 两点和0、1的 pole 经 (2.1) 后至多都是简单 pole，因为 p>L_θ。∞的输入 pole 阶至多

\[
2db+s+2d\le2dp+s.
\]

p>s，故输出∞ pole阶至多2d+1。于是 η 属于 P¹ 上“4个允许的有限简单 pole、∞ pole≤2d+1”的微分空间。部分分式直接给基 (0.3)：polynomial 部分 degree≤2d−1，q 的两个简单 pole 以原域的分子 a+bV 一起表示，无需选平方根或扩域。其维数至多2d+4。

有些端点 pole 可证明不存在、某些方向还会抵消，只会降低维数；本结论不依赖这些额外消去。

## 3. 无根式规范与可执行有限矩阵

对 rational differential ω，唯一写为

\[
\omega=\sum_{i=0}^{p-1}r_i(v^p)v^i\,dv,
\qquad r_i\in k(V),
\]

则定义

\[
\mathcal K_p(\omega)=r_{p-1}(V)\,dV.
\tag{3.1}
\]

这是 residue field k 上线性的相对 Cartier 写法；没有逐项开 p 次根。对 g∈k[v]，

\[
\mathcal K_p(g(v)^p\omega)=g^{[p]}(V)\mathcal K_p(\omega),
\]

所以 n=ap+b 给 (0.2)。若改用 perfect residue field 上半线性的 absolute Cartier，则可识别 target，(0.2) 写成 H^aC_p(H^b c_kdv)；两种写法不能混淆其系数作用。

实际矩阵可按 (3.1) 做 p-basis 展开，再对固定 frame (0.3) 作部分分式取坐标。输入有 r+1 个真实 forcing 分量，输出至多2d+4个坐标。每个坐标是完整有理函数的一次提取，不能先拆开 q 的两个根后丢掉某一个，也不能省略其 Frobenius 作用。

这给表示维数界，不给计算复杂度与 p 无关的承诺。坐标本身仍可依赖 b 和 p 的移动有限和；正是需要进一步研究的对象。

## 4. 与圈共振、period、raw 余项的边界

(0.2) 前的“实际整格可约化”是实质条件。在 n 的奇异步，c_k 和圈 inverse transfer 可能有极点；必须先按同一 scalar/同一局部格处理，再应用 Cartier，不能用本 frame 抹去这些 p 因子。GENERIC_P_STEP 的 ε 共振模型可组织圈部分，但尚未证明将全部 forcing 整合后所有目标方向的具体配对。

此外 Cartier 杀掉 exact 微分，但 relative 积分仍有 primitive 的端点差。即使 ω=dF，单凭 C_p(ω)=0 也不能恢复 F(1)−F(0)；在特征 p 还可向 F 添加任意 G(v)^p 而不改 dF。故需要原特征零/p-adic lift 指定的边界数据。固定维 frame 不自动提供这些 lift，更没有证明复杂 pole 项的 log/residue 在指定关系方向中如何全部抵消。

同一完整族仍满足

J_(n+1)−J_n=C_n A_+^(−1)s_n^+，J_n=ξ_q−a_n(q)。

差分消掉的是 period 常项 ξ_q；恢复原 J_n 时必须保留它及初值。不能把 forcing 的绝对 Cartier 矩阵单位性当作 period 存活或 raw A 的有限处单位性。

## 5. 当前已关闭的步骤与确切剩余

已关闭的是“移动指数导致输出 Cartier 维数必须随 p 增长”的疑问：对同一个显式 forcing，保持两个复 pole 后，输出有统一至多2d+4维 frame。

尚未关闭的是：各共振步骤的实际系数整格、从 char-0 lift 继承的端点与 log/residue 数据、完整 q 方向配对，以及该配对在比例素数窗口上的非零分布。没有得到一般 nonkernel 密度或 B²/线性范数净收益。

Cartier 的局部 pole 规则可由上述 Laurent 系数证明；其坐标相容和相对 Frobenius 背景参见 Katz 1970 Theorem7.2（原 PDF 已在本目录 sources）。本稿只用此确切规则，不援引一般 Gauss–Manin generic nonvanishing。
