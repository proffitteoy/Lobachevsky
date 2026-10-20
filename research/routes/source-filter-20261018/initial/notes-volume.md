# 线路 8：圆分乘积的加性对数消项

本稿以仓库提交 `c1415b65b05e3f5e670587fd0ad5226419b377ad` 的 `research/routes/volume-transforms-20261013/REPORT_ZH.md` 为输入。下述推导是本轮组合路线的数学记录；没有得到 Milnor 猜想的完整证明。其新增内容是：不用巨大整数权作为圆分单位的指数，而将同一对数求积改为代数整数的有限加法；这个新对象具有完整整性、显式误差和可认证的增长阶非零性。

## 1. 固定对象

固定偶数 $N\ge4$、$0\ne q\in\mathbb Z^{I_N}$，记

\[
\theta_a=\frac{\pi a}{N},\quad \Xi=\sum_aq_a\Lambda(\theta_a),\quad
e_a=aq_a,\quad S=\sum_ae_a,\quad A=\sum_a|e_a|.
\]

若 $S>0$，将整个方向替换为 $-q$，故以下取 $S\le0$。这不改变待排除的零关系。取 $n=2^s$，节点 $t_r=r/(2n)$，$1\le r\le n$。使用原稿 §3.2 的本原整数权 $w_r$，其正总和和绝对值总和分别为

\[
W=\sum_rw_r>0,\qquad R=\sum_r|w_r|.
\]

对 $p>\max I_N$、$p\nmid2nN$、$p\equiv\pm1\pmod{2n}$ 的奇素数，令

\[
F_{p,a}(t)=
\frac{\prod_{j=0}^{p-1}
2\sin\!\left(\frac{\theta_a(j+t)}p\right)
2\sin\!\left(\frac{\theta_a(j+1-t)}p\right)}{2\sin\pi t},
\qquad a_r=\alpha_p(t_r)=\prod_aF_{p,a}(t_r)^{e_a}.
\]

这些是同一数域 $L=\mathbb Q(\zeta_{2nNp})^+$ 中的实代数数，在指定嵌入均严格为正。以下所有幂、有限和、范数均作用于这些实际代数数。

设

\[
T_k(X)=\sum_{j=1}^k\frac{(-1)^{j+1}}j(X-1)^j,
\qquad D_k=\operatorname{lcm}(1,\ldots,k).
\]

新增辅助数为

\[
\boxed{B_{n,p}=D_{2n}\sum_{r=1}^n w_rT_{2n}(a_r).}
\tag{A1}
\]

归一化版本为 $b_{n,p}=B_{n,p}/(WD_{2n})$。$B$ 的整权只作为加法系数出现；它们没有成为 $a_r$ 的指数。

## 2. 每个节点已经可以同时整化

**命题 1。** 在上述条件和 $S\le0$ 下，每个 $a_r$ 都属于 $\mathcal O_L$，故 $B_{n,p}\in\mathcal O_L$。若 $S=0$，各 $a_r$ 还是单位。

**证明。** 原稿式 (23) 逐节点给 $a_r/\alpha_1(t_r)$ 为单位。因此只需计算基准节点。写 $N=2^e u$，$u$ 为奇数，$n=2^s$。原稿式 (25) 的逐节点版本给：奇素数处赋值全部为零；对每个 $\mathfrak P\mid2$，有

\[
v_{\mathfrak P}(\alpha_1(t_r))
=e(\mathfrak P/2)S\,b_r,
\qquad
b_r=2^{v_2(r)-s}
\left(\frac{\mathbf1_{u\mid r}+\mathbf1_{u\mid(2n-r)}}{2^e}-1\right).
\tag{A2}
\]

这里根阶与活跃 $a$ 无关，因为 $a$ 为奇数，且 $(a,N)=1$。若 $u=1$，由 $N\ge4$ 得 $e\ge2$，括号为 $2/2^e-1<0$。若 $u>1$，两个指标不可能同时为 1，否则 $u\mid2n$，与 $u>1$ 为奇数矛盾；括号至多为 $1/2^e-1<0$。故所有 $b_r<0$。于是 $S\le0$ 使全部赋值非负，且 $S=0$ 时全部为零。

$D_{2n}T_{2n}(X)\in\mathbb Z[X]$，所以 (A1) 为代数整数。归一化数 $b$ 的真实分母理想整除 $(WD_{2n})\mathcal O_L$；此处只声明整除，不将它误写为等式。证毕。

## 3. 零关系下，各节点一致接近 1

令 $g_p(t)=\log\alpha_p(t)$。原稿 §3.2 在 $u=t-1/2$ 上给

\[
g_p(t)=H_0+\sum_{l\ge1}h_lu^{2l},\qquad
|h_l|\le\frac{4A}{l}p^{1-2l},\qquad
\int_0^1g_p(t)\,dt=-\frac{2Np}{\pi}\Xi.
\]

所有级数在 $0\le t\le1$ 一致绝对收敛。在 $\Xi=0$ 下消去 $H_0$，得到

\[
g_p(t)=\sum_{l\ge1}h_l
\left(u^{2l}-\frac{1}{(2l+1)4^l}\right).
\]

因为 $0\le u^{2l}\le4^{-l}$，括号绝对值至多 $4^{-l}$。故有与节点数无关的估计

\[
\boxed{|g_p(t)|\le-4Ap\log\left(1-\frac1{4p^2}\right)
\le\frac{4Ap}{4p^2-1}\le\frac{4A}{3p}.}
\tag{A3}
\]

若 $p\ge4A$，则 $|g_p(t)|\le1/3$。由 $|e^x-1|\le |x|/(1-|x|)$（$|x|<1$）得

\[
\boxed{|\alpha_p(t)-1|\le\frac{4A}{3p-4A}\le\frac{2A}{p}\le\frac12.}
\tag{A4}
\]

这一步允许 $n$ 增长，因为常数没有依赖最小节点 $1/(2n)$。

对 $|X-1|\le1/2$，对数 Taylor 级数的尾和满足

\[
|T_k(X)-\log X|
\le\frac{|X-1|^{k+1}}{(k+1)(1-|X-1|)}
\le\frac{2(2A)^{k+1}}{(k+1)p^{k+1}}.
\tag{A5}
\]

因此取 $k=2n$，由原稿式 (8a) 得

\[
\boxed{|B_{n,p}|\le D_{2n}R
\left[
\frac{32Ap}{3n(4p^2)^n}
+\frac{2(2A)^{2n+1}}{(2n+1)p^{2n+1}}
\right].}
\tag{A6}
\]

这是同一代数整数的指定嵌入上界，没有减去不可识别为代数数的周期值。

## 4. 增长阶的显式非零性

保持原稿的精确余矩

\[
E_l=\sum_rw_r\left(\frac{r-n}{2n}\right)^{2l}
-\frac{W}{(2l+1)4^l}.
\]

原稿 §3.3 证明 $E_l=0$（$l<n$）和 $E_l<0$（$l\ge n$）。它还给可计算阈值 $L_0(N,q)$，使 $h_l$ 对 $l\ge L_0$ 具有一致非零符号。

以下给从原稿正尾和中可直接抽出的定量下界。若 $S\ne0$，置 $c_0=|S|$、$C_0=3$。若 $S=0$，取最大的活跃指标 $a_*$，置 $c_0=|e_{a_*}|$、$C_0=N/a_*+1$。对 $n\ge L_0$，有

\[
|h_n|\ge\frac{c_0}{nC_0^{2n}}p^{1-2n}.
\tag{A7}
\]

**(A7) 的证明。** 原稿在 $S\ne0$ 时给 $|h_n|\ge |S|T_0(n,p)/(2n)$。$T_0$ 中取 $j=1$ 的 (2p) 项，其分母为 $p+1/2+r\le3p$，所以 $T_0\ge2p(3p)^{-2n}$。在 $S=0$ 时同理使用 $T_{a_*}$：首组 (2p) 个分母为 $(N/a_*-1)p+1/2+r\le(N/a_*+1)p$。两式分别代入即得。

由于所有 $h_lE_l$ 同号，$\Xi=0$ 时

\[
\left|\sum_rw_r\log a_r\right|
=\left|\sum_{l\ge n}h_lE_l\right|
\ge\frac{c_0|E_n|}{nC_0^{2n}}p^{1-2n}.
\tag{A8}
\]

由 (A5)，用多项式替换对数的加权误差至多

\[
\frac{2R(2A)^{2n+1}}{(2n+1)p^{2n+1}}.
\]

因此只要

\[
\boxed{p\ge4A,\qquad
p^2>\frac{4nR(2A)^{2n+1}C_0^{2n}}
{(2n+1)c_0|E_n|},}
\tag{A9}
\]

该误差严格小于 (A8) 的一半，得到

\[
\boxed{0<\frac{D_{2n}c_0|E_n|}{2nC_0^{2n}}p^{1-2n}
\le |B_{n,p}|.}
\tag{A10}
\]

所以 (A1)、(A6)、(A9)、(A10) 给出一个完整的、新的、允许增长 $n$ 的代数整数辅助族。它没有使用旧 Mellin 商的解析率或分母。选取素数还须同时满足第 1 节的同余条件；固定 $n$ 时，允许同余类中有任意大的素数，因而这些显式阈值可以同时满足。

## 5. 固定阶可进一步去掉 $L_0$ 限制

这一节给独立的固定阶非零机制。它对增长 $n$ 不提供统一阈值。

**命题 2。** 固定任意 $n\ge1$。令

\[
c_n=\frac{(\pi/N)^{2n-1}}{n(2n-1)!}
\sum_a a^{2n}q_a\cot^{(2n-2)}(\theta_a).
\tag{A11}
\]

则 $c_n\ne0$。在 $\Xi=0$ 下，当 $p\to\infty$ 时，

\[
\sum_rw_r\log a_r=c_nE_n p^{1-2n}+O_{N,q,n}(p^{-2n-1}),
\qquad
B_{n,p}=D_{2n}c_nE_n p^{1-2n}+O_{N,q,n}(p^{-2n-1}).
\tag{A12}
\]

因此任意固定的二幂阶 $n$ 都给充分大允许素数上的非零 $B_{n,p}$，无须先使 $n\ge L_0$。

**系数渐近的证明。** 令 $\lambda_a=N/a>2$。原稿的精确正尾和为

\[
T_0(l,p)=\sum_{j\ge1}\sum_{r=0}^{2p-1}
((2j-1)p+1/2+r)^{-2l},
\]

\[
T_a(l,p)=\sum_{j\ge1}\sum_{r=0}^{2p-1}
(j\lambda_ap-p+1/2+r)^{-2l},
\quad
h_l=\frac{ST_0(l,p)-\sum_ae_aT_a(l,p)}l.
\]

固定 $l$ 时，这些是步长 $1/p$ 的中点和。各段二阶导数的积分绝对值总和有限，故中点误差在缩放后为 $O(p^{-2})$。于是

\[
T_0(l,p)=p^{1-2l}\left[\frac1{2l-1}+O(p^{-2})\right],
\]

\[
T_a(l,p)=\frac{p^{1-2l}}{2l-1}
\left[\sum_{j\ge1}\left((j\lambda_a-1)^{1-2l}-(j\lambda_a+1)^{1-2l}\right)+O(p^{-2})\right].
\]

配对的余切部分分式给

\[
\sum_{j\ge1}\left((j\lambda_a-1)^{1-2l}-(j\lambda_a+1)^{1-2l}\right)
=1-\frac{\theta_a^{2l-1}\cot^{(2l-2)}\theta_a}{(2l-2)!}.
\]

因此 $h_l=c_lp^{1-2l}+O(p^{-2l-1})$。固定 $n$ 的其余 $l\ge n+1$ 项由原统一系数界及 $|E_l|\le2R4^{-l}$ 求和为 $O(p^{-2n-1})$。这证明第一条 (A12)；(A5) 的 $k=2n$ 误差给第二条。

**$c_n\ne0$ 的证明。** $n=1$ 是原稿复用的余切有理无关性。对 $n\ge2$，置 $r=2n-2$、$z=e^{2i\theta}$。由于 $r$ 为偶数，

\[
i\cot^{(r)}\theta=(2iz\,d/dz)^r\frac{1+z}{1-z}
\]

是 $z$ 的有理系数有理函数。故有理关系 $\sum_ab_a\cot^{(r)}\theta_a=0$ 可乘 $i$ 后合法作全部圆分共轭，得到单位群上的奇卷积关系。对奇 Dirichlet 特征 $\chi$，其谱值为

\[
\sum_{a\in(\mathbb Z/N\mathbb Z)^*}\chi(a)\cot^{(r)}(\pi a/N)
=2r!\left(\frac N\pi\right)^{r+1}L(r+1,\chi)\ne0.
\]

等式来自绝对收敛的部分分式；非零性来自 $r+1\ge3$ 的绝对收敛 Euler 乘积，非本原特征也包括在内。全部奇谱值非零，故奇卷积算子可逆，所有 $b_a=0$。取 $b_a=a^{2n}q_a$，便得 (A11) 非零。这里共轭的是明确代数有理函数，没有对未知的体积零关系作 Galois 共轭。证毕。

## 6. 尚未完成的同对象收尾

对 (A9) 的允许参数，严格已有

\[
1\le|N_{L/\mathbb Q}B_{n,p}|
=|B_{n,p}|\prod_{\sigma\ne\mathrm{id}}|\sigma(B_{n,p})|.
\tag{A13}
\]

需要证明 (A6) 与其余嵌入的真实联合乘积使右端小于 1。新增对象将整数权从指数成本变为加法系数成本，允许使用其他加性消去、Padé 或行列式方法研究它；但 (A13) 的获胜估计尚未建立。对 $b=B/(WD_{2n})$ 的分母核算，或对 $B$ 的整性核算，不能替代这个问题。

也不能对新 $B$ 直接引用旧 Bézout–Mellin 的二次衰减常数。它们是不同对象，旧对象的分母和解析估计没有自动移植。

## 7. 原乘法滤波的两项精确补充

以下补充适用于原 $\Gamma=\prod_ra_r^{w_r}$，可用于比较新旧对象。

### 7.1 整数权的必付总质量

偶矩精确性给，对 $0\le l<n$，

\[
(2l+1)\sum_rw_r(n-r)^{2l}=Wn^{2l}.
\]

因 $n$ 为二幂，$(2l+1,n)=1$，所以

\[
\operatorname{lcm}(1,3,\ldots,2n-1)\mid W.
\tag{A14}
\]

还有不依赖素数定理的下界

\[
W\ge\frac{4^n}{2n(2n+1)}.
\tag{A15}
\]

证明：对任意素数 $\ell$，Legendre 公式中

\[
v_\ell\binom{2n}n
=\sum_{j\ge1}\left(\lfloor2n/\ell^j\rfloor-2\lfloor n/\ell^j\rfloor\right)
\le\lfloor\log_\ell(2n)\rfloor.
\]

所以 $\binom{2n}n$ 整除 $\operatorname{lcm}(1,\ldots,2n)$。因 $n$ 为二幂，后者等于 $2n\operatorname{lcm}(1,3,\ldots,2n-1)$。再用 $\binom{2n}n\ge4^n/(2n+1)$ 即得。

### 7.2 二幂本原权的奇偶性与全正性

令 $v_k=w_{n-k}/W$，$0\le k<n$。它是节点 $k/n$ 的归一化插值积分权。对于 $k=0$，其 Lagrange 多项式为

\[
L_0(y^2)=\prod_{h=1}^{n-1}\left(1-\frac{n^2y^2}{h^2}\right).
\]

$n=2^s$ 时，所有非恒定系数均被 $4$ 整除于 $\mathbb Z_{(2)}$。对 $k>0$，分母的绝对值为

\[
|d_k|=\frac{(n-1-k)!(n-1+k)!}{2}.
\]

若 $t=v_2(k)$，Legendre 公式和二进制位数恒等式给 $v_2(d_k)=2n-3-s-t$。最低非零 $y^2$ 系数的分子为 $n^2((n-1)!)^2/k^2$，赋值为 $2n-2-2t$，所以该系数赋值为 $s+1-t\ge2$。更高系数相对最低项只增加若干 $n^2/h^2$ 因子，每项至少再增加 2，求和不会降低此下界。故 $L_k\in4\mathbb Z_{(2)}[y^2]$。

积分仅除以奇数 $2j+1$，于是 $v_0\equiv1\pmod4$、$v_k\equiv0\pmod4$（$k>0$）。这些权的分母均为奇数，本原整化后 $W$ 为奇数，并有

\[
w_r\equiv0\pmod4\quad(r<n),\qquad w_n\equiv W\pmod4.
\tag{A16}
\]

非中点 $a_r$ 的实共轭可能为负，但在 $\Gamma$ 中皆取偶次幂；中点 $a_n=\alpha_p(1/2)$ 本来全正。因此 $\Gamma$ 和其任意倒数均全正。

若 $Z=\Gamma^{\varepsilon}$ 按原稿整化，令 $\ell_\sigma=\log\sigma Z$。在 $Z\ne1$ 时没有任何 $\ell_\sigma=0$，且有精确式

\[
|N(Z-1)|=N(Z)^{1/2}\prod_\sigma2|\sinh(\ell_\sigma/2)|.
\tag{A17}
\]

特别地 $S=0$ 时 $Z$ 为全正单位，$\sum_\sigma\ell_\sigma=0$，(A17) 不含额外范数因子。这是合法的全共轭乘积改写；单独的 regulator 非退化或对数向量二范数下界仍不控制右侧，因为坐标可以很小。

## 8. 不产生净范数收益的简单组合

如果 $x\in\mathcal O_L\setminus\{0\}$，给 $x$ 乘单位 $u$ 严格保持 $|N(ux)|=|Nx|$。先作相对范数再作绝对范数也严格保持原值。它们可以整理局部估计，但本身没有新的算术抵扣。

若 $P\in\mathbb Z[T]$ 在 $T=1$ 有 $k$ 重零点，则 $P(T)=(T-1)^kQ(T)$、$Q\in\mathbb Z[T]$。若 $P(Z)\ne0$，整性直接给

\[
|N P(Z)|=|N(Z-1)|^k|NQ(Z)|\ge|N(Z-1)|^k.
\]

因此只对同一个整化 $Z$ 作这种多项式消项，不会降低真实整数范数。新增 (A1) 绕过的是这个具体限制：它联合不同位移节点的多个代数数，并对其对数关系作加性近似；它没有宣称自动解决 (A13)。

## 9. 本轮独立核对范围

本代理以纯标准库 Fraction 独立重建了 $n=1,2,4,8,16$ 的插值积分权，核对了 (A14)、(A15)、(A16)。总权分别为 $1,3,945,1915538625,28304394023345413370350078125$。

另以 85 位 Decimal 对 (A11)–(A12) 作非区间诊断。取 $N=12,q=(1,-2)$，使用实际无条件量 $2\log\Gamma_{n-1,p}-\log\Gamma_{n-1,2p}$ 消去线性的体积主项；未假定此方向为零关系。该量与 $c_nE_n(2-2^{1-2n})p^{1-2n}$ 的比值如下。

| $n$ | $p=16$ | $p=32$ | $p=64$ |
|---|---:|---:|---:|
| 1 | 0.9993885003 | 0.9998469301 | 0.9999617203 |
| 2 | 0.9978765345 | 0.9994677097 | 0.9998668379 |
| 4 | 0.9915594783 | 0.9978740671 | 0.9994675166 |

这里的采样阶数不必为素数，因为只核对解析渐近。误差符合已证的相对 $O(p^{-2})$；有限数字不替代一般证明。

同时审读了主代理编写的 verify_route8.py：正弦双因子的余弦环表达、基准分母的根单位指数、有限赋值枚举和 resultant 递推均与定义一致。$N=4,n=2,p=3$ 的环境导子为 48，完整圆分域次数 16，实环境域次数 8；对实代数数 $B$，完整域范数为实环境域范数的平方。因此代码从正平方 resultant 取整数平方根计算绝对实环境范数的做法正确。该例原方向有非零体积，未被用于假设关系下的小量结论。
