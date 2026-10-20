# 第十线路续研：精确有理乘积、尾项非零性与真实分母障碍

日期：2026-10-18。独立中间分析稿；未修改 Lobachevsky 仓库。

本文承接 `route10_stieltjes_notes.md`，但所有新结论均在下文证明。目标仍是任意固定 \(N\) 的 primitive Lobachevsky 值的有理线性无关性。本文没有完成这个目标。

本轮得到一个比“重写矩问题”更具体的全局辅助对象：**正有理数 \(R_q(M)\)**。假定目标关系成立后，它趋于 \(1\)，且有显式非零首项，因而最终不等于 \(1\)。随后证明它的**实际既约分母**在所有大阶上均有二次指数下界。固定有限阶的乘法外推也不能解决该障碍。这样可以精确区分已经得到的辅助对象和仍缺少的加速机制。

## 1. 归一化及精确对数块

固定

\[
\operatorname{Cl}_2(2\pi x)=2\Lambda(\pi x),
\qquad 0<x<\frac12,
\qquad \delta=1-2x.
\]

约定 \(0\log0=0\)。定义

\[
\begin{aligned}
b_n(x)={}&(n+1-x)\log(n+1-x)-(n+x)\log(n+x)\\
&+\delta\{n\log n-(n+1)\log(n+1)\},\qquad n\ge0.
\end{aligned}
\tag{1.1}
\]

**定理 1.1。** 对所有 \(0<x<1/2\)，有绝对收敛的正项级数

\[
\boxed{\frac{\Lambda(\pi x)}\pi=\sum_{n=0}^{\infty}b_n(x),\qquad b_n(x)>0.}
\tag{1.2}
\]

更精确地，

\[
\boxed{
b_n(x)=\frac\delta2\sum_{j=1}^{\infty}
\frac{1-\delta^{2j}}{j(2j+1)(2n+1)^{2j}}.
}
\tag{1.3}
\]

**证明。** 对 \(0\le k\le1\) 令

\[
I(k)=\int_0^1\log(1-k^2v^2)\,dv
=-\sum_{j\ge1}\frac{k^{2j}}{j(2j+1)}.
\tag{1.4}
\]

端点 \(k=1\) 的积分和级数都收敛，且 \(I(1)=2\log2-2\)。由

\[
\frac{\Lambda(\pi x)}\pi
=\frac12\int_0^\delta\log(2\cos(\pi v/2))\,dv
\]

及 \(\int_0^1\log(2\cos(\pi v/2))\,dv=0\)，使用余弦乘积

\[
\cos(\pi v/2)=\prod_{n\ge0}\left(1-\frac{v^2}{(2n+1)^2}\right)
\]

得

\[
\frac{\Lambda(\pi x)}\pi
=\frac\delta2\sum_{n\ge0}
\left[I\left(\frac\delta{2n+1}\right)-I\left(\frac1{2n+1}\right)\right].
\tag{1.5}
\]

此处每个差项非负，可以用 Tonelli 定理换序；代入 (1.4) 即得 (1.3)。若 \(0<k<1\)，直接积分给出

\[
I(k)=\log(1-k^2)-2+\frac1k\log\frac{1+k}{1-k}.
\]

在 (1.5) 中代入 \(m=2n+1\)，分别使用 \(m+\delta=2(n+1-x)\)、\(m-\delta=2(n+x)\)、\(m\pm1=2(n+1),2n\)，所有 \(\log2\) 项严格抵消，得到 (1.1)。\(n=0\) 按连续极限解释。式 (1.3) 的 \(j=1\) 项正，且对 \(n\ge1\) 有 \(b_n=O(n^{-2})\)，证明完毕。

## 2. 任意原方向的首个非零有理矩

固定 \(N\ge3\)，非空支持 \(S\subset I_N\)，整数方向 \(q=(q_a)_{a\in S}\ne0\)，并记

\[
r=|S|,\quad x_a=\frac aN,\quad \delta_a=1-\frac{2a}N,
\quad L_q=\sum_{a\in S}q_a\Lambda(\pi a/N).
\]

定义

\[
B_q(n)=\sum_aq_ab_n(x_a),\qquad
M_j(q)=\sum_aq_a\delta_a(1-\delta_a^{2j}),
\qquad A_q=\sum_a|q_a|\delta_a.
\tag{2.1}
\]

则

\[
B_q(n)=\frac12\sum_{j\ge1}
\frac{M_j(q)}{j(2j+1)(2n+1)^{2j}}.
\tag{2.2}
\]

**引理 2.1。** 存在首个非零矩 \(M_{j_0}(q)\)，且 \(1\le j_0\le r\)。

**证明。** 写 \(z_a=\delta_a^2\) 和 \(c_a=q_a\delta_a(1-z_a)\)。这些 \(z_a\) 互异，且

\[
M_j=\sum_ac_a(1+z_a+\cdots+z_a^{j-1}).
\]

前 \(r\) 个括号构成次数小于 \(r\) 的多项式空间的一组基。若前 \(r\) 个矩都为零，Vandermonde 可逆性强迫全部 \(c_a=0\)，继而 \(q=0\)，矛盾。

对 \(n\ge1\)，记 \(m=2n+1\)。由 \(|M_j|\le A_q\) 得显式余项界

\[
\left|B_q(n)-\frac{M_{j_0}}{2j_0(2j_0+1)m^{2j_0}}\right|
\le
\frac{A_q}{2(j_0+1)(2j_0+3)}
\frac{m^{-2j_0-2}}{1-m^{-2}}.
\tag{2.3}
\]

因此，当

\[
m^2-1>
\frac{2A_qj_0(2j_0+1)}{|M_{j_0}|(j_0+1)(2j_0+3)}
\tag{2.4}
\]

时，\(B_q(n)\) 与 \(M_{j_0}\) 同号，且其绝对值至少为 (2.3) 所列首项的一半。这是完全有理且可计算的最终非零性阈值。

对整数 \(M\ge1\)，令

\[
T_q(M)=\sum_{n=M}^{\infty}B_q(n).
\tag{2.5}
\]

由递减函数的积分比较，

\[
\sum_{n=M}^{\infty}(2n+1)^{-2j}
\sim \frac{M^{1-2j}}{2^{2j}(2j-1)}.
\]

对 (2.3) 求和遂得

\[
\boxed{
T_q(M)\sim c_qM^{1-2j_0},\qquad
c_q=\frac{M_{j_0}(q)}{2^{2j_0+1}j_0(2j_0-1)(2j_0+1)}\ne0.
}
\tag{2.6}
\]

特别地，\(T_q(M)\) 最终严格非零。此结论不依赖 \(L_q\) 是否为零。

## 3. 正有理数辅助对象

对 \(a\in I_N\)、\(M\ge1\)，定义

\[
\boxed{
R_{N,a}(M)=
\frac{\displaystyle\prod_{n=0}^{M-1}
\frac{(Nn+N-a)^{Nn+N-a}}{(Nn+a)^{Nn+a}}}
{(NM)^{(N-2a)M}}
\in\mathbb Q_{>0}.
}
\tag{3.1}
\]

再令 \(R_q(M)=\prod_aR_{N,a}(M)^{q_a}\)。

**定理 3.1。** 有精确恒等式

\[
\boxed{
\log R_q(M)=\frac N\pi L_q-NT_q(M).
}
\tag{3.2}
\]

**证明。** 将 (1.1) 乘 \(N\) 并对 \(n<M\) 求和。每个 \((n+\alpha)\log(n+\alpha)\) 改写为整数基数的对数；产生的 \(\log N\) 项由最后的 \((NM)^{(N-2a)M}\) 精确吸收。\(n\log n-(n+1)\log(n+1)\) 的和为 \(-M\log M\)。因此

\[
\log R_{N,a}(M)=N\sum_{n<M}b_n(a/N).
\]

结合 (1.2) 与 (2.5) 即得 (3.2)。

**推论 3.2。** 在目标关系 \(L_q=0\) 的假设下，

\[
R_q(M)\longrightarrow1,\qquad
R_q(M)\ne1\quad(M\text{ 充分大}),
\]

并且

\[
\boxed{R_q(M)-1\sim-Nc_qM^{1-2j_0}.}
\tag{3.3}
\]

这是原数域 \(\mathbb Q\) 中的辅助数；没有尚未估计的其他阿基米德共轭。但它仍可能有大的有限处分母，下节计算的是约分后的真实分母。

## 4. Primitive 条件强迫的二次真实分母

将 \(R_q(M)=A_q(M)/D_q(M)\) 写为正的既约分数。这里 \(A_q(M),D_q(M)\) 为互素正整数；不要与第 2 节的常数 \(A_q\) 混淆。记 \(X=NM\)、\(\|q\|_1=\sum_a|q_a|\)。

**定理 4.1。** 固定 \(N,q\ne0\)，有

\[
\boxed{
\liminf_{M\to\infty}\frac{\log D_q(M)}{M^2}
\ge\frac{3N^2}{8\varphi(N)}\|q\|_1.
}
\tag{4.1}
\]

同样的下界也适用于 \(\log A_q(M)\)。

特别地，\(R_q(M)\ne1\) 对所有充分大的 \(M\) **无条件成立**，不需要先假设 \(L_q=0\)：否则其既约分母为 \(1\)，与 (4.1) 矛盾。第 3 节的尾项论证另外提供了关系假设下的符号和首项，而非非零性的唯一来源。

**证明。** 取素数 \(X/2<p<X\)。对充分大的 \(M\)，有 \(p\nmid X\)：若 \(p\mid N\) 则 \(p\le N<X/2\)；若 \(p\mid M\) 则 \(p\le M<X/2\)。

所有移位基数都小于 \(X\)。由于 \(2p>X\)，一个基数被 \(p\) 整除只能是该基数恰为 \(p\)。故

\[
v_p(R_q(M))=
\begin{cases}
-q_ap,&p\equiv a\pmod N,\\
q_ap,&p\equiv-a\pmod N,\\
0,&p\not\equiv\pm a\pmod N\text{ for all }a\in S.
\end{cases}
\tag{4.2}
\]

因为 \(S\subset I_N\)，所有 \(\pm a\) 剩余类两两不同，所以 (4.2) 没有隐藏约消。对 \(q_a>0\) 取 \(r_a=a\)，对 \(q_a<0\) 取 \(r_a=N-a\)，则

\[
\log D_q(M)\ge
\sum_a|q_a|
\sum_{\substack{X/2<p<X\\p\equiv r_a\!\!\!\pmod N}}p\log p.
\tag{4.3}
\]

各 \(r_a\) 与 \(N\) 互素。固定模数的算术级数素数定理及分部求和给出

\[
\sum_{\substack{X/2<p<X\\p\equiv r\!\!\!\pmod N}}p\log p
\sim\frac{3X^2}{8\varphi(N)}.
\tag{4.4}
\]

例如，从 \(\vartheta_r(t)\sim t/\varphi(N)\) 出发，(4.4) 为
\(X\vartheta_r(X)-(X/2)\vartheta_r(X/2)-\int_{X/2}^{X}\vartheta_r(t)dt\) 的渐近值。代入 (4.3) 得 (4.1)。选择相反的剩余类即得分子下界。

### 4.1 高度的同尺度上界

令 \(\psi(X)=\sum_{p^k\le X}\log p\)。则

\[
\boxed{
\max\{\log A_q(M),\log D_q(M)\}
\le \|q\|_1X\{\psi(X)+\log X\}.
}
\tag{4.5}
\]

特别地，由 \(\psi(X)\sim X\)，真实高度为 \(\Theta_{N,q}(M^2)\)。

**证明。** 暂去掉 (3.1) 的端点因子。若 \(p\mid N\)，primitive 基数都不被 \(p\) 整除。若 \(p\nmid N\)，对 \(d=p^k\le X\)，同时满足 \(d\mid z\) 与 \(z\equiv a\pmod N\) 的整数构成公差 \(Nd\) 的一个等差数列；\(-a\) 也给出同公差的另一数列。

两数列计数函数之差在整个正半轴上取 \(\{0,1\}\) 或 \(\{0,-1\}\) 中的值。Abel 求和表明，两数列中 \(z\le X\) 的元素之和相差绝对值至多 \(X\)：若计数差为 \(F(t)\in\{0,1\}\)，其加权差为 \(XF(X)-\int_0^X F(t)dt\in[-X,X]\)；另一符号同理。因此每个 \(d\) 的加权估值成本至多 \(X\|q\|_1\)。对全部素数幂求和，移位乘积的总绝对赋值成本至多 \(X\|q\|_1\psi(X)\)。

端点因子为 \(X^{-M\sum_aq_a(N-2a)}\)，其绝对赋值成本至多 \(X\|q\|_1\log X\)。既约分子或分母的对数都不超过总绝对赋值成本，证明 (4.5)。

### 4.2 对原始前缀的严格结论

若 \(L_q=0\)，由 (3.3)、(4.1) 可得

\[
D_q(M)|R_q(M)-1|\longrightarrow+\infty.
\tag{4.6}
\]

又因 \(\gcd(A_q-D_q,D_q)=1\)，\(R_q-1\) 的真实分母仍是 \(D_q\)。所以对这些**原始有理前缀**，直接把 \(R_q-1\) 整化后要求绝对值小于 \(1\) 的收尾，不仅尚未证明，而且在关系假设下与 (4.6) 相反。所有充分大阶都如此；稀疏子列不能改变这个结论。

## 5. 尾项的精确 Laplace 核与奇 Bernoulli 矩

以下公式把“尚需加速”的内容进一步具体化。

定义

\[
H_q(t)=\sum_aq_a\left[
\delta_a-\frac{\sinh(\delta_at/2)}{\sinh(t/2)}\right].
\tag{5.1}
\]

**定理 5.1。** 对每个实数 \(M\ge0\)，定义 (2.5) 的连续延拓后，有

\[
\boxed{T_q(M)=\int_0^\infty e^{-Mt}\frac{H_q(t)}{t^2}\,dt.}
\tag{5.2}
\]

特别地 \(T_q(0)=L_q/\pi\)。

**证明。** 对单个 \(x\) 定义 (1.1) 的实变量延拓 \(b_y(x)\)，其中 \(y>0\)。两次求导得到

\[
b_y''(x)=\frac1{y+1-x}-\frac1{y+x}
+\delta\left(\frac1y-\frac1{y+1}\right).
\tag{5.3}
\]

利用 \(1/v=\int_0^\infty e^{-vt}dt\)，并对 \(y=M+n\) 求和，几何级数给出

\[
\sum_{n\ge0}b_{M+n}''(x)
=\int_0^\infty e^{-Mt}
\left[\delta-\frac{\sinh(\delta t/2)}{\sinh(t/2)}\right]dt.
\tag{5.4}
\]

当 \(M>0\) 时，上式可在每个 \(M\ge M_0>0\) 的区间一致绝对收敛地求和、微分。两端对 \(M\) 向 \(+\infty\) 积分两次；函数及其一阶导数都趋于零，故积分常数为零，得到 (5.2)。也可先对单个正块使用 Tonelli，再有限线性组合。

对单个 \(0<\delta<1\)，\(\sinh(\delta t/2)<\delta\sinh(t/2)\)，所以中括号为正；其在 \(t=0\) 为 \(O(t^2)\)，在 \(t\to\infty\) 有界。因此 (5.2) 还可由支配收敛延伸到 \(M=0\)，而左边由绝对收敛级数延伸为 \(\sum_{n\ge0}B_q(n)=L_q/\pi\)。

设

\[
\mathcal B_m(q)=\sum_aq_aB_{2m+1}(a/N),\qquad m\ge1.
\tag{5.5}
\]

Bernoulli 多项式的生成函数和 \(B_k(1-x)=(-1)^kB_k(x)\) 给出，在 \(|t|<2\pi\) 内

\[
H_q(t)=2\sum_{m\ge1}\mathcal B_m(q)
\frac{t^{2m}}{(2m+1)!}.
\tag{5.6}
\]

对任意固定 \(K\)，将 (5.6) 截断后代入 (5.2)，以小区间 Taylor 余项和其余区间的指数界估计，可得

\[
\boxed{
T_q(M)=\sum_{m=1}^K
\frac{\mathcal B_m(q)}{m(2m-1)(2m+1)}M^{1-2m}
+O_{N,q,K}(M^{-2K-1}).
}
\tag{5.7}
\]

这只声明每个固定截断阶的严格渐近展开；没有把通常发散的全展开当作收敛级数。

### 5.1 非零方向具有无穷多个非零 Bernoulli 矩

函数 \(H_q\) 亚纯延拓到复平面，可能的非零极点在 \(2\pi i\mathbb Z\)。在 \(t=2\pi i n\) 的分子值由

\[
\sum_aq_a\sinh(\delta_a\pi i n)
=i(-1)^{n+1}\sum_aq_a\sin(2\pi na/N)
\tag{5.8}
\]

给出。

若所有右边的离散正弦变换均为零，则在 \(\mathbb Z/N\mathbb Z\) 上定义的奇函数 \(q(a)=q_a\)、\(q(-a)=-q_a\)、其余为零的全部 Fourier 系数为零，有限 Fourier 可逆性强迫 \(q=0\)。所以非零 \(q\) 至少使某个 (5.8) 非零，\(H_q\) 确有极点。

若 (5.6) 仅有有限个非零系数，则 \(H_q\) 在原点邻域是一个多项式，亚纯恒等定理迫使其处处等于该多项式，与刚才的极点矛盾。因此

\[
\boxed{q\ne0\ \Longrightarrow\ \mathcal B_m(q)\ne0\text{ 对无穷多个 }m.}
\tag{5.9}
\]

这里未使用 Milnor 猜想，也没有要求假定的关系作 Galois 运输；只是有限 Fourier 变换的初等可逆性。

## 6. 固定有限阶乘法外推仍不能闭合

取互异的正整数尺度

\[
1\le c_1<\cdots<c_d,
\qquad k_1,\ldots,k_d\in\mathbb Z\setminus\{0\},
\]

全部参数均与 \(M\) 无关。定义

\[
\widetilde R_q(M)=\prod_{i=1}^dR_q(c_iM)^{k_i}.
\tag{6.1}
\]

**定理 6.1。** 若 \(L_q=0\)，**或者** \(\sum_i k_i=0\)，则存在有限整数 \(m_*\ge1\) 和非零有理数 \(\gamma\)，使得

\[
\log\widetilde R_q(M)\sim\gamma M^{1-2m_*}.
\tag{6.2}
\]

而 \(\widetilde R_q(M)\) 的既约分母 \(\widetilde D_q(M)\) 满足

\[
\boxed{
\liminf_{M\to\infty}\frac{\log\widetilde D_q(M)}{M^2}
\ge
\frac{N^2(c_d^2-\alpha^2)}{2\varphi(N)}
|k_d|\|q\|_1>0,
\quad
\alpha=\max\{c_{d-1},c_d/2\},
}
\tag{6.3}
\]

其中 \(d=1\) 时约定 \(c_0=0\)。于是

\[
\widetilde D_q(M)|\widetilde R_q(M)-1|\to+\infty.
\tag{6.4}
\]

当 \(\sum_i k_i=0\) 时，以上趋于 \(1\) 及其非零幂次渐近完全不需要原关系假设。分母下界 (6.3) 也始终无条件成立，并单独保证 \(\widetilde R_q(M)\ne1\) 对所有充分大的 \(M\) 成立。

**证明。** 精确公式为
\(\log\widetilde R_q=(N/\pi)L_q\sum_i k_i-N\sum_i k_iT_q(c_iM)\)。在上述两种条件中，第一项均为零。由 (5.7)，其第 \(m\) 个渐近系数为

\[
-\frac{N\mathcal B_m(q)}{m(2m-1)(2m+1)}
E_m,\qquad E_m=\sum_i k_i c_i^{1-2m}.
\tag{6.5}
\]

因为最小尺度项支配，
\(E_m/(k_1c_1^{1-2m})\to1\)；故 \(E_m\) 对所有充分大的 \(m\) 非零。(5.9) 表明 \(\mathcal B_m\) 无穷多次非零，所以 (6.5) 有首个非零项。这证明 (6.2)，并给出明确的有理 \(\gamma\)。

为证 (6.3)，设 \(X=NM\)，只使用 \(\alpha X<p<c_dX\) 内的素数。这些素数大于所有较小尺度的基数上界，也大于最大尺度基数上界的一半。因此它们仅在最大尺度 \(R_q(c_dM)^{k_d}\) 内以单个基数 \(p\) 出现。充分大的 \(M\) 还保证它们不整除任何端点 \(Nc_iM\)：它们大于 \(M\) 及所有固定整数 \(Nc_i\)。于是最高尺度的负估值 \(-|k_dq_a|p\) 完整保留。对适当的 primitive 剩余类使用算术级数素数定理，得到

\[
\sum_{\substack{\alpha X<p<c_dX\\p\equiv r\!\!\!\pmod N}}p\log p
\sim\frac{(c_d^2-\alpha^2)X^2}{2\varphi(N)}.
\]

这就是 (6.3)。由 (6.2) 得差值的非零幂次渐近，遂得 (6.4)。

**适用边界。** 定理 6.1 只排除固定有限组尺度、固定整数权、同一个原方向 \(q\) 的这种乘法外推。它没有排除尺度或外推阶随 \(M\) 增长的构造，没有排除更复杂的共同因子，也没有排除不同方向及 distribution 恒等式之间的结构性约消。

## 7. 可核验的新接口及下一步的准确门槛

从 (5.1) 令 \(z=e^{-t/N}\)，并记

\[
C_q=\sum_aq_a(N-2a),\qquad
Q_q(z)=\sum_aq_a(z^a-z^{N-a}).
\]

则

\[
H_q(t)=\frac{K_q(z)}{N(1-z^N)},\qquad
K_q(z)=C_q(1-z^N)-NQ_q(z)\in\mathbb Z[z].
\tag{7.1}
\]

直接求导可见 \((1-z)^3\mid K_q(z)\)，且
\(z^NK_q(1/z)=-K_q(z)\)。因此若令
\(J_q(z)=K_q(z)/(1-z)^3\in\mathbb Z[z]\)，则
\(z^{N-3}J_q(1/z)=J_q(z)\)：它在固定度数 \(N-3\) 下系数对称，允许两端系数同时为零。这提供另一个有限的 Sturm 保号接口，并且 (5.2) 在 \(M=0\) 给出

\[
\frac{L_q}\pi
=\frac1{N^2}\int_0^1
\frac{K_q(z)}{(1-z^N)z\log^2z}\,dz.
\tag{7.2}
\]

式 (7.2) 本身仍不能推出所有变号多项式的非零积分；保号证书也仅是充分条件。

本轮已把一个可能的算术桥梁精确推进到如下状态：

1. 原关系给出显式 \(\mathbb Q\) 中的辅助数及最终非零性，且没有共轭估计缺口。
2. 真实既约高度已确定为二次量级；primitive 条件通过分离新的素数剩余类实质进入证明。
3. 原始前缀以及所有固定有限阶乘法外推都只有非零幂次误差，故其整数矛盾终点严格不能闭合。
4. 若继续使用该有理乘积族，必须引入随阶增长的消去，并同时证明实际约分后的高度与误差满足完整预算；仅仅增加一个固定的 Bernoulli 矩消去阶数无效。

一个足够但尚未构造的终点是：找到由该族构造的非零有理数 \(U_M=A_M/B_M\to1\)，满足同一无限序列上

\[
\log B_M+\log|U_M-1|\longrightarrow-\infty.
\tag{7.3}
\]

式 (7.3) 必须由新的定量定理取得；本文没有将它作为已经证明的性质。

## 8. 外部基础公式及使用范围

- NIST DLMF §4.22，公式 4.22.2：余弦无限乘积。<https://dlmf.nist.gov/4.22#E2>。本文从该基础公式完整推导了对数块与有理乘积，没有援引未验证的 Barnes 特殊值独立性。
- NIST DLMF §27.11 最后一段：固定模数的算术级数素数定理。<https://dlmf.nist.gov/27.11>。本文使用其标准分部求和推论 (4.4)，以及普通素数定理 \(\psi(X)\sim X\)。
- Bernoulli 生成函数与对称性可直接由 \(te^{xt}/(e^t-1)\) 比较系数证明；(5.6) 和所有后续常数均在文中推导。

本文的实际贡献是上述精确构造、非零首项与真实赋值审计的组合，不宣称这些特殊函数表示在既有文献中从未出现。
