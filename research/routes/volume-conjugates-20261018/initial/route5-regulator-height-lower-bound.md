# 线路⑤：随素数增长的共轭窗口与真实高度下界

日期：2026-10-18。输入基线为仓库提交 c1415b65b05e3f5e670587fd0ad5226419b377ad 下的 volume-transforms-20261013/REPORT_ZH.md 与 general-regulator-20261007/REPORT_READABLE_ZH.md。

**状态。** 本轮直接推导得到全参数共轭误差、有限窗口高度下界及固定滤波阶的 \(p\log p\) 下界。它们没有使用指定体积关系为零，也没有把完整 regulator 非退化性冒充单坐标单射性。主猜想没有在此得到证明。

## 1. 固定对象与量词

固定偶数 \(N\ge4\)，\(I_N=\{a:0<a<N/2,\ (a,N)=1\}\)，非零整数方向 \(q=(q_a)_{a\in I_N}\)，以及二次幂 \(n=2^s\)，\(s\ge0\)。沿用原稿的同导子对称位移滤波：

\[
\begin{aligned}
t_r&=\frac r{2n},\qquad
F_{p,a}(t)=
\frac{\prod_{k=0}^{p-1}
2\sin\frac{\pi a(k+t)}{Np}\,
2\sin\frac{\pi a(k+1-t)}{Np}}
{2\sin\pi t},\\
\alpha_p(t)&=\prod_{a\in I_N} F_{p,a}(t)^{a q_a},
\qquad
\Gamma_{n-1,p}=\prod_{r=1}^n\alpha_p(t_r)^{w_r},\\
W&=\sum_{r=1}^n w_r>0,\qquad
R=\sum_{r=1}^n|w_r|,\qquad
A=\sum_{a\in I_N}a|q_a|.
\end{aligned}
\]

整数权 \(w_r\) 为原稿的本原权；以下高度结论只需要 \(W>0\)，不需要使用 Bernoulli 消项。取合法奇素数

\[
p>\max I_N,\qquad p\nmid 2nN,\qquad p\equiv\pm1\pmod{2n}.
\]

记 \(M=2nNp\)、\(L=\mathbb Q(\zeta_M)^+\)。原稿保证 \(\Gamma_{n-1,p}\in L^\times\)。取任意 \(\varepsilon\in\{1,-1\}\)，令 \(Z=\Gamma_{n-1,p}^{\varepsilon}\)。若按原稿的有限赋值规则选取 \(\varepsilon\)，则 \(Z\in\mathcal O_L\)。以下共轭和对数结论对两个符号均成立。

定义

\[
\Xi_b=\sum_{a\in I_N}q_a\Lambda\!\left(\frac{\pi ab}{N}\right),
\qquad
T_q=\sum_{a\in I_N}|\Xi_a|,
\qquad
\mathscr H_\infty(Z;L)
=\sum_{\sigma:L\hookrightarrow\mathbb R}\log^+|\sigma Z|.
\]

\(\Xi_b\) 按 \(N\) 周期延拓，满足 \(\Xi_{-b}=-\Xi_b\)。对 \(Z\in\mathcal O_L\)，\(\mathscr H_\infty(Z;L)=[L:\mathbb Q]h(Z)\)，即相对于指定环境域计重数的对数 Mahler 测度。

## 2. 统一共轭误差

### 定理 2.1

对每个整数 \(1\le b<p\)、\((b,N)=1\)，\(\sigma_b\) 表示 \(\zeta_M\mapsto\zeta_M^b\) 在实子域上的限制，则

\[
\boxed{
\left|
\log|\sigma_b\Gamma_{n-1,p}|
+\frac{2NWp}{\pi b}\Xi_b
\right|
\le AR(2b+3)\log(4nNp).
}
\tag{2.1}
\]

这是对 \(b,n,p\) 同时有显示控制的界。固定滤波分母的共轭对数已包含；穿过内部正弦零点的费用未省略。

### 证明第一步：共轭后的真实有限乘积

因为 \(N\) 为偶数、\(n\) 为二次幂，活跃 \(a\) 和允许的 \(b\) 都与 \(2nN\) 互素；又因 \(a<p,b<p\)，它们都与 \(p\) 互素。故 \((ab,M)=1\)。

每对分子正弦写作两个余弦之差，其共轭的绝对值就是将两个正弦角度同乘 \(b\) 后的绝对值。分母在 \(\sigma_b\) 下可能附带符号，取绝对值后为 \(|2\sin(\pi b t_r)|\)。从而

\[
\begin{aligned}
\log|\sigma_b\Gamma_{n-1,p}|
=\sum_{r=1}^n\sum_{a\in I_N}w_r a q_a
\biggl[
\sum_{k=0}^{p-1}f_{a,b}\!\left(\frac{k+t_r}{p}\right)
+\sum_{k=0}^{p-1}f_{a,b}\!\left(\frac{k+1-t_r}{p}\right)
-\log|2\sin(\pi b t_r)|
\biggr],
\end{aligned}
\tag{2.2}
\]

其中 \(f_{a,b}(x)=\log|2\sin(\pi c x)|\)、\(c=ab/N\)。本证明不依赖每个共轭均为正这一额外性质。

### 证明第二步：采样点与全部奇点的距离

在第一条网格上，

\[
c\frac{k+t_r}{p}=\frac{ab(2nk+r)}{M}.
\]

若它为整数，由 \((ab,M)=1\) 得 \(M\mid 2nk+r\)，但 \(0<2nk+r<2np<M\)，矛盾。所以其到最近整数的距离至少为 \(1/M\)。第二条网格将 \(r\) 换成 \(2n-r\)，论证相同。

对实数 \(u\)，\(|2\sin(\pi u)|\ge4\operatorname{dist}(u,\mathbb Z)\)。故全部采样点上的 \(f_{a,b}\ge-\log M+\log4\)。

### 证明第三步：截断奇点后的总变差

令

\[
g(y)=\log|2\sin(\pi y)|,\qquad
g_M(y)=\max\{g(y),-\log M\}.
\]

在两个网格的采样点，\(g_M=g\)。在每个半整数区间 \([j/2,(j+1)/2]\) 上，\(g_M\) 单调；在 \([0,c]\) 上至多 \(\lceil2c\rceil\) 个此类段。因此

\[
\operatorname{Var}_{[0,c]}g_M
\le(2c+1)\log(2M)<(b+1)\log(2M),
\]

使用了 \(2a<N\)。若 \(u_k\) 是第 \(k\) 个长度 \(1/p\) 子区间中的任一点，逐区间比较该点值与平均值得到

\[
\left|
\sum_{k=0}^{p-1}g_M(cu_k)-p\int_0^1g_M(cx)\,dx
\right|
\le (b+1)\log(2M).
\tag{2.3}
\]

### 证明第四步：截断的积分费用

在 \(0\le y\le1/2\) 上，\(|2\sin\pi y|\ge4y\)。因此

\[
\int_0^1(g_M-g)\,dy
\le2\int_0^{1/(4M)}\log\frac1{4My}\,dy
=\frac1{2M}.
\]

由周期性，区间 \([0,c]\) 的同一积分不超过 \((c+1)/(2M)\)。于是

\[
p\int_0^1(g_M(cx)-g(cx))\,dx
\le\frac{1+1/c}{4nN}
\le\frac{N+1}{4nN}<\frac12.
\tag{2.4}
\]

这里的左侧已经包含求积所需的 \(p\) 倍。将 (2.3)、(2.4) 合并，对每一条网格分别得到

\[
\left|
\sum_{k=0}^{p-1}f_{a,b}\!\left(\frac{k+t}{p}\right)
-p\int_0^1f_{a,b}(x)\,dx
\right|
\le(b+1)\log(2M)+\frac12,
\tag{2.5}
\]

其中 \(t=t_r\) 或 \(1-t_r\)。

### 证明第五步：分母共轭与体积主项

由 \((b,2n)=1\)，\(br\not\equiv0\pmod{2n}\)，故

\[
\frac2n\le |2\sin(\pi b r/(2n))|\le2,\qquad
\left|\log|2\sin(\pi b r/(2n))|\right|\le\log(2n).
\tag{2.6}
\]

带绝对值的 Lobachevsky 定义对任意 \(c>0\) 给

\[
\int_0^1f_{a,b}(x)\,dx
=-\frac{\Lambda(\pi ab/N)}{\pi ab/N}.
\tag{2.7}
\]

所以 (2.2) 的主项为 \(-2NWp\Xi_b/(\pi b)\)。两条网格和固定分母的合计误差至多

\[
AR\{2(b+1)\log(2M)+1+\log(2n)\}
\le AR(2b+3)\log(2M),
\]

因为 \(1+\log(2n)\le\log(2M)\)。这证明了 (2.1)。\(\square\)

## 3. 有限窗口的真实高度下界

### 定理 3.1

对任意整数 \(1\le B<p\)，

\[
\boxed{
\mathscr H_\infty(Z;L)
\ge
\frac{2NWp}{\pi}
\sum_{\substack{1\le b\le B\\(b,N)=1}}
\frac{(-\varepsilon\Xi_b)_+}{b}
-AR(B^2+4B)\log(4nNp).
}
\tag{3.1}
\]

其中 \(x_+=\max(x,0)\)。这是可用于同时增长 \(n,p\) 的显示不等式；没有将 \(n\) 依赖隐藏在 \(O\) 常数中。

**证明。** 所选 \(b\) 模 \(M\) 与模 \(\{\pm1\}\) 后仍表示互异的实嵌入：若 \(b_1+b_2\equiv0\pmod M\)，将与 \(b_1+b_2<2p<M\) 矛盾。

函数 \(x\mapsto x_+\) 是 1-Lipschitz，故

\[
\log^+|\sigma_bZ|
\ge\frac{2NWp}{\pi b}(-\varepsilon\Xi_b)_+
-AR(2b+3)\log(4nNp).
\]

对所选嵌入求和，再用 \(\sum_{b=1}^B(2b+3)=B^2+4B\)，即得结论。\(\square\)

## 4. 固定滤波阶的 \(p\log p\) 下界

### 定理 4.1

固定 \(N,q,n\) 与整数权。令 \(p\to\infty\) 遍历合法素数；\(\varepsilon\) 可以按原规则选取，也可以在两个符号间任意变化。则

\[
\boxed{
\liminf_{p\to\infty}
\frac{\mathscr H_\infty(Z;L)}{p\log p}
\ge\frac W\pi T_q>0.
}
\tag{4.1}
\]

**证明。** 对任意符号，函数
\(b\mapsto\mathbf1_{(b,N)=1}(-\varepsilon\Xi_b)_+\)
为 \(N\) 周期。按 \(b\) 与 \(N-b\) 配对，

\[
\sum_{b\bmod N}
\mathbf1_{(b,N)=1}(-\varepsilon\Xi_b)_+
=\sum_{a\in I_N}|\Xi_a|=T_q.
\]

周期函数的分部求和给

\[
\sum_{\substack{b\le B\\(b,N)=1}}
\frac{(-\varepsilon\Xi_b)_+}{b}
=\frac{T_q}{N}\log B+O_{N,q}(1).
\tag{4.2}
\]

两种符号只有两种误差常数，可对随 \(p\) 变化的符号一致使用。取 \(B=\lfloor p^\eta\rfloor\)、\(0<\eta<1/2\)。此处 \(n\) 与权固定，(3.1) 给

\[
\mathscr H_\infty(Z;L)
\ge\frac{2W\eta T_q}{\pi}p\log p
-O_{N,q,n}(p)-O_{N,q,n}(p^{2\eta}\log p).
\]

除以 \(p\log p\) 取下极限，随后令 \(\eta\uparrow1/2\)，即得 (4.1)。完整 regulator 的非退化性保证 \(q\ne0\Rightarrow T_q>0\)；这里只用全部体积向量不为零，未要求指定坐标非零。\(\square\)

### 显式方向下界

输入报告已给

\[
\|R_Nq\|_2\ge\frac{\pi^2\sqrt3}{10N}\|q\|_2,
\qquad (R_Nq)_b=2\Xi_b.
\]

因此

\[
T_q\ge\frac{\pi^2\sqrt3}{20N}\|q\|_2,\qquad
\liminf_{p\to\infty}
\frac{\mathscr H_\infty(Z;L)}{p\log p}
\ge\frac{W\pi\sqrt3}{20N}\|q\|_2.
\tag{4.3}
\]

若按原规则取 \(Z\in\mathcal O_L\)，由
\([L:\mathbb Q]=\varphi(2nN)(p-1)/2\) 得

\[
\liminf_{p\to\infty}\frac{h(Z)}{\log p}
\ge\frac{2WT_q}{\pi\varphi(2nN)}
\ge\frac{W\pi\sqrt3}{10N\varphi(2nN)}\|q\|_2.
\tag{4.4}
\]

这是实际高度下界。旧式 \(h(Z)\le A(p\log4+\log2)R\) 是粗上界，二者未混用。

## 5. 增长滤波阶的有效范围

本节使用原稿的实际 Lagrange 权，给出上一节固定阶结论的合法增长范围。

### 引理 5.1：归一化权的显式总质量

对所有 \(n\ge2\)，

\[
\boxed{
\frac{R_n}{W_n}
\le\frac{(2n)^{2n-2}}{(2n-2)!}
\le e^{2n}.
}
\tag{5.1}
\]

**证明。** 记 \(m=n-1\)。原稿的归一化权 \(v_k\)、\(0\le k\le m\)，为

\[
v_k=\int_0^1
\prod_{\substack{0\le h\le m\\h\ne k}}
\frac{n^2y^2-h^2}{k^2-h^2}\,dy,
\qquad \sum_kv_k=1.
\]

整数化与除共同因子对所有权同乘一个正数，故 \(R_n/W_n=\sum_k|v_k|\)。每个分子因子的绝对值至多 \(n^2\)；分母绝对值在 \(k=0\) 时为 \((m!)^2\)，在 \(k\ge1\) 时为 \((m-k)!(m+k)!/2\)。因此

\[
\begin{aligned}
\sum_k|v_k|
&\le n^{2m}\left[
\frac1{(m!)^2}
+2\sum_{k=1}^m\frac1{(m-k)!(m+k)!}
\right]\\
&=\frac{n^{2m}}{(2m)!}\sum_{j=0}^{2m}\binom{2m}{j}
=\frac{(2n)^{2n-2}}{(2n-2)!}.
\end{aligned}
\]

再用 \((2m)!\ge(2m/e)^{2m}\) 与
\((1+1/m)^{2m}\le e^2\)，得到第二个不等式。
\(n=1\) 时直接有 \(R_1/W_1=1\le e^2\)，故后续使用的指数上界也覆盖该阶。\(\square\)

### 定理 5.2：增长阶真实高度下界

固定 \(N,q\)。令 \((n_j,p_j)\) 为任意合法参数序列，其中 \(n_j\) 为二次幂、\(p_j\to\infty\)。假定

\[
\rho=\limsup_{j\to\infty}\frac{n_j}{\log p_j}<\frac12.
\]

沿用各阶实际本原权 \(W_j,R_j\)，则

\[
\boxed{
\liminf_{j\to\infty}
\frac{\mathscr H_\infty(Z_{n_j,p_j};L_{n_j,p_j})}
{W_jp_j\log p_j}
\ge\frac{(1-2\rho)T_q}{\pi}>0.
}
\tag{5.2}
\]

特别地，若 \(n_j=o(\log p_j)\)，右侧仍为 \(T_q/\pi\)；若最终
\(n_j\le(1/2-\eta)\log p_j\)，其中 \(\eta>0\)，则下极限至少为 \(2\eta T_q/\pi\)。

**证明。** 可暂时省略下标 \(j\)。取

\[
B=\left\lfloor\frac{\sqrt p\,e^{-n}}{\log p}\right\rfloor.
\]

对任何 \(\rho<\rho'<1/2\)，充分大参数有 \(n\le\rho'\log p\)。因此 \(B\to\infty\)，且

\[
\log B=\frac12\log p-n-\log\log p+o(1).
\]

由 (5.1)，(3.1) 的误差不超过

\[
AW e^{2n}(B^2+4B)\log(4nNp)
\le AW\left[
\frac{p}{(\log p)^2}
+\frac{4\sqrt p\,e^n}{\log p}
\right]\log(4nNp).
\]

因为 \(n=O(\log p)\)、\(\rho'<1/2\)，此式为
\(O_{N,\rho'}(AWp/\log p)\)；尤其是 \(o(Wp\log p)\)。
注意周期求和式 (4.2) 的误差只依赖 \(N,q\)，不依赖 \(n\)。
因此

\[
\frac{\mathscr H_\infty(Z;L)}{Wp\log p}
\ge
\frac{T_q}{\pi}
\left(1-\frac{2n}{\log p}
-\frac{2\log\log p}{\log p}\right)
+o(1),
\]

取下极限即得 (5.2)。\(\square\)

### 引理 5.3：指定嵌入的收缩质量有统一上界

本段额外假定原关系 \(\Xi_1=0\)，并使用原稿的统一非零性证明。记 \(S=\sum_a aq_a\)，选原稿的 \(L_0(N,q)\)，令 \(n\ge L_0\)。若 \(S\ne0\)，取 \(C_q=3\)；若 \(S=0\)，取最大活跃指标 \(a_*\)、\(\lambda_*=N/a_*\)，并取 \(C_q=\lambda_*+1\)。则

\[
\boxed{
|\log Z_{n,p}|
\ge
\frac{p^{1-2n}}
{n(2n+1)(2nC_q)^{2n}}.
}
\tag{5.3}
\]

**证明。** 原稿的误差分解为 \(\log Z=\pm\sum_{\ell\ge n}h_\ell E_\ell\)，其中所有乘积同号；因此绝对值至少为 \(|h_n|(-E_n)\)。

原稿对 \(h_n\) 的统一符号证明以及首批 \(2p\) 个零点给
\(|h_n|\ge C_q^{-2n}p^{1-2n}/n\)：若 \(S\ne0\)，首批分母零点至多 \(3p\)；若 \(S=0\)，首批最大活跃分子零点至多 \((\lambda_*+1)p\)。原稿的因子 \(|S|\) 或 \(|a_*q_{a_*}|\) 均为非零整数，故可从下界中略去。

另一方面，原稿证明 \(E_n<0\)，且

\[
E_n=\sum_rw_r\frac{(r-n)^{2n}}{(2n)^{2n}}
-\frac W{(2n+1)4^n}.
\]

因为 \(4^n\mid(2n)^{2n}\)，其分母整除
\((2n+1)(2n)^{2n}\)。所以
\(-E_n\ge[(2n+1)(2n)^{2n}]^{-1}\)。相乘即得 (5.3)。\(\square\)

令 \(t=|\log Z_{n,p}|\)。因 \(1-e^{-t}\ge\min\{t/2,1-e^{-1}\}\)，(5.3) 推出指定嵌入的收缩质量满足

\[
-\log(1-e^{-t})
\le
(2n-1)\log p+2n\log(2nC_q)
+\log(2n(2n+1)).
\tag{5.4}
\]

所以在 (5.2) 的范围内，指定嵌入自身的收缩为
\(O_{N,q}(n\log p+n\log n)\)，同时真实共轭高度至少为
正的常数乘 \(W_np\log p\)。全共轭闭合仍须来自其他嵌入的联合收缩。

## 6. 范围与对下一步估计的要求

固定 \(n\) 时，指定实嵌入的既有消项误差为逆幂 \(p^{1-2n}\)；真实共轭正对数总质量至少具有 \(p\log p\) 的规模。因此，若要闭合真实范数，其他趋近 1 的共轭必须提供相应规模的联合收缩。

本报告没有证明 \(\log|N(Z-1)|\) 的正下界。真实高度是各共轭 \(\log^+|\sigma Z|\) 之和，而 \(\log|\sigma Z-1|\) 在 \(\sigma Z\) 接近 1 时具有负贡献，两者不可互换。因此 (4.1) 本身不排除某个有限参数成功，也不排除增长的 \(n=n(p)\)。

若 \(n\) 增长，(5.2) 已覆盖 \(\limsup n/\log p<1/2\)；超出这一范围须回到显示有限界 (3.1)，并重新分析 \(R_n/W_n\) 的成本。这里没有排除任意增长阶。

## 7. 从完整 regulator 到单坐标的文献复核

**Neumann–Yang，作者修订稿。** *Rationality problems for K-theory and Chern–Simons invariants of hyperbolic 3-manifolds*，§4、PDF 第 9–10 页，将 Milnor 猜想准确写为圆分 Bloch 群上的单个体积映射单射性；Proposition 4.3 说明 CM 情形下复 regulator 的实部不会自动补出新约束。实际读取上述范围。来源：<https://www.math.columbia.edu/department/neumann/preprints/cs2.pdf>。

**Calegari–Garoufalidis–Zagier。** *Bloch groups, algebraic K-theory, units, and Nahm's conjecture*，作者站 43 页修订稿，Theorem 1.2 与 §7.3/Theorem 7.5：良好模数下，Bloch 群模 \(n\) 到圆分扩域单位模 \(n\) 次幂的映射单射；其 Nahm 证明使用模变换约束渐近系数，继而使单位类在无穷模数下消失。实际读取上述范围。来源：<https://people.mpim-bonn.mpg.de/zagier/files/preprints/bloch-groups-and-units.pdf>。

可辨认的额外接口是：从原体积关系推出相应单位模幂类消失，或使其某个固定非零整数幂的类在无穷模数下消失。指定实嵌入趋近 1 不提供该结论；本报告没有构造模变换，也没有把“单位在扩域内”误写成“它的 \(n\) 次根也在扩域内”。

## 8. 实际平方根的共轭符号分流

本节采用独立整数审查报告
route5-audit/DYADIC_SQUARE_ROOT_ZH.md
的新输入：对 \(n=2^s\ge2\)，存在指定嵌入为正的
\(Y\in\mathcal O_L\)，满足 \(Y^2=Z\)，而 \(Y\) 的其他共轭可能为负。
以下只推导这一输入的精确解析后果。

假定 \(Z\ne1\)，对每个实嵌入记

\[
x_\sigma=\log(\sigma Z),\qquad
t_\sigma=\frac{|x_\sigma|}{2}=|\log|\sigma Y||,
\qquad s_\sigma=\operatorname{sgn}(\sigma Y).
\]

因为 \(Z\ne1\)，每个 \(t_\sigma>0\)。定义

\[
c(t)=-\log(1-e^{-t}),\qquad
e(t)=\log(1+e^{-t}).
\]

直接逐因子分离大于 1 的模长，得到

\[
\boxed{
\begin{aligned}
\log|N(Y-1)|
&=\frac12\mathscr H_\infty(Z;L)
-\sum_{s_\sigma=+1}c(t_\sigma)
+\sum_{s_\sigma=-1}e(t_\sigma),\\
\log|N(Y+1)|
&=\frac12\mathscr H_\infty(Z;L)
-\sum_{s_\sigma=-1}c(t_\sigma)
+\sum_{s_\sigma=+1}e(t_\sigma).
\end{aligned}
}
\tag{8.1}
\]

所以负共轭完全不为 \(Y-1\) 提供小因子：
\(|\sigma Y-1|=1+|\sigma Y|>1\)。
平方根将高度减半，但 \(Y-1\) 的收缩只来自正共轭；
不能把所有 \(c(t_\sigma)\) 都计作它的收缩。

因为 \(c(t)-e(t)=c(2t)\)，两式相加恰好给

\[
\log|N(Z-1)|
=\mathscr H_\infty(Z;L)
-\sum_\sigma c(|x_\sigma|).
\tag{8.2}
\]

这与代数恒等式 \(N(Z-1)=N(Y-1)N(Y+1)\) 一致。
上述分流没有假定任何共轭体积关系传播，也没有使用全正
AM–GM 于可能变号的 \(Y\)。

### 共轭符号的直接整数公式

令 \(e_a=aq_a\)、\(S=\sum_ae_a\)，并记
\(\chi_8(b)=(-1)^{(b^2-1)/8}\)（\(b\) 为奇数）。对任意实共轭代表
\((b,M)=1\)，有

\[
\boxed{
\operatorname{sgn}\sigma_b(Y)
=\chi_8(b)^S
(-1)^{\,S(b-1)/2+
\sum_a e_a\sum_{k=1}^p
\left\lfloor\frac{ab(2k-1)}{2Np}\right\rfloor}.
}
\tag{8.3}
\]

**证明。** 平方根报告给
\(\operatorname{sgn}\sigma_bY=\operatorname{sgn}\sigma_b C_p\)，
其中 \(C_p=(\sqrt2)^{-S}\prod_aP_p(\theta_a)^{e_a}\)。
有 \(\sigma_b(\sqrt2)=\chi_8(b)\sqrt2\)；每个中点正弦因子在共轭下
附带 \((-1)^{(b-1)/2}\)，其角度同乘 \(b\) 后的符号则为所示
floor 的奇偶性。全部正弦共轭均非零；因 \(p\) 为奇数，
总附带符号的指数 \(pS(b-1)/2\) 与 \(S(b-1)/2\) 同奇偶。
倒数不改变非零实数的符号，因此两个整化选择均满足 (8.3)。\(\square\)

## 9. 验证边界

全参数命题依据第 2–5 节的直接不等式证明。另独立审读了
route5-research/all_embeddings.py：
共轭弦对数表、分母指数 \(Npr\)、实嵌入去重、体积主项系数、
显式误差常数及全正 \(Z\) 下的高度—收缩分解均与本报告一致。
有限数值检查只用于归一化诊断；它们不替代 \(b\) 随 \(p\)
增长时的统一界，也不证明主猜想。

