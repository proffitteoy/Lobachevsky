# N12 自然矩阵的四阶固定块：真实分母下界 35/13

2026-10-18。本地精确代数证书及推导；主猜想未证明。
严格保持[旧 N12 自然矩阵](../n12-full-certificate-20261013/REPORT_ZH.md)的 $A_n$、固定有理方向 $(a,b)$ 和完整分母理想。
不改写旧冻结二阶／三阶证据。本稿把真实分母下界 $92/39$ 提高到 $35/13$，对所有充分大阶成立。

## 1. 十二个四阶块对全部非零有理方向非零

固定 $v\in\{0,\ldots,11\}$。沿旧稿记号令
$T_\nu(t)=\sum_{h=1}^tU(h)/h^\nu$，其中

$$
(U(0),\ldots,U(11))=(0,a,\sqrt3b,2a,\sqrt3b,a,0,-a,-\sqrt3b,-2a,-\sqrt3b,-a).
$$

定义 $0\le i,j<4$ 的固定块

$$
(D_{v,4})_{ij}=
\begin{cases}
-T_2(12i+v),&i=j,\\
\dfrac{T_1(12j+v)-T_1(12i+v)}{12(j-i)},&i\ne j.
\end{cases}
\tag{1.1}
$$

先取 $a=1$，把 $\sqrt3b$ 替换为一个形式变量 $x$。
于是 $P_v(x)=\det D_{v,4}$ 是四次有理多项式。
清除有理分母并约去正整数 content 后，写

$$
P_v(x)=s_v\,[c_0+c_1x+c_2x^2+c_3x^3+c_4x^4],
\quad s_v\in\mathbb Q_{>0},\quad c_i\in\mathbb Z.
\tag{1.2}
$$

所有五个整数系数、$s_v$ 及下列精确常数保存在
[fourth_blocks.json](fourth_blocks.json)。输入仅为长度至多47的有理有限和 (1.1)。
设

$$
E_v(y)=c_0+c_2y+c_4y^2,\qquad O_v(y)=c_1+c_3y,
$$

$$
R_v=c_0c_3^2-c_2c_1c_3+c_4c_1^2.
\tag{1.3}
$$

十二个精确系数记录给出：

| $v$ | $\operatorname{sgn}c_0$ | $\operatorname{sgn}c_4$ | $\operatorname{sgn}R_v$ |
|---|---:|---:|---:|
| 0 | $-$ | $-$ | $+$ |
| 1 | $+$ | $-$ | $-$ |
| 2,…,11 | $+$ | $+$ | $-$ |

每项还满足 $c_3\ne0$。这里没有测试或枚举关系方向。
关键证书是可直接逐系数验算的 Bézout 恒等式

$$
\boxed{c_3^2E_v(y)-(c_4c_3y+c_2c_3-c_4c_1)O_v(y)=R_v\ne0.}
\tag{1.4}
$$

故 $E_v,O_v$ 没有共同复根。
若 $a,b\in\mathbb Q$、$ab\ne0$ 且 $\det D_{v,4}(a,b)=0$，齐次性给
$P_v(\sqrt3b/a)=0$。令 $y=3(b/a)^2\in\mathbb Q$，分离 $1,\sqrt3$ 得
$E_v(y)=O_v(y)=0$，与 (1.4) 矛盾。
$b=0,a\ne0$ 由 $c_0\ne0$ 排除；$a=0,b\ne0$ 由 $c_4\ne0$ 排除。
因此

$$
\boxed{\det D_{v,4}(a,b)\ne0\quad\text{对全部 }(a,b)\in\mathbb Q^2\setminus\{(0,0)\}.}
\tag{1.5}
$$

[check_fourth_blocks.py](check_fourth_blocks.py)从 (1.1) 独立重建全部多项式，
另用24项 Leibniz 展开核对每个行列式，并验证 (1.4)。
有限证书只涉及十二个固定有理多项式；对全部有理方向的结论来自上述分离及 Bézout 证明。

## 2. 同一个完整分母理想的全大阶下界

固定 $a\ne0$ 的原方向 $q$。把十二个固定四阶块行列式的清分母范数加入旧稿的固定坏素数集合。
由 (1.5) 这些范数是非零整数，所以坏集合仍是只依赖 $q$ 的有限集合。

对非坏素数

$$
\frac n4<p<\frac{12n}{13},\qquad p^2>12(n-1),\qquad p>47,
\tag{2.1}
$$

按矩阵下标模 $p$ 分块。因 $n<4p<p^2$，不同模类之间的 $p^2A_n$ 元素均为零；
每个类含至多四个下标，块为
$\nu_p\sigma_p(D_{v,m})$、$m\in\{1,2,3,4\}$。
这使用旧稿已证的所有素数 Frobenius 身份；没有只取分裂素数。

$p>n/3$ 的块由旧稿处理。
$n/4<p\le n/3$ 时所有非空模类含三个或四个下标，因而无新的单块问题。
四阶块的单位性由 (1.5) 及固定坏集合保证。
所有块在每个 $\mathfrak p\mid p$ 上可逆，故

$$
v_{\mathfrak p}(\det A_n)=-2n.
\tag{2.2}
$$

所有充分大的 $n$，区间内存在非坏素数，故仍有全大阶非零。
令 $\alpha_n=\det A_n$，$\mathfrak d(\alpha_n)$ 为同一个完整分母理想。
对 $p\nmid12$，不论分裂或惰性，$\sum_{\mathfrak p\mid p}f_{\mathfrak p}=2$。
每个这样的素数贡献 $4n\log p$；素数定理给

$$
\boxed{
\log N\mathfrak d(\alpha_n)
\ge4n\!\sum_{n/4<p<12n/13\atop p\text{ 非坏}}\!\log p
=\left(\frac{35}{13}+o(1)\right)n^2.}
\tag{2.3}
$$

条件 $p^2>12(n-1)$、$p>47$ 对该区间内所有素数最终自动满足。
端点、有限坏素数只影响低阶项。
这一论证不使用 $\xi_q=0$，所以对全部可能关系方向保持成立。

## 3. 严格适用范围

若同一个 $\alpha_n$ 的一套明确完整证书只提供实处总衰减
$\exp(-c n^2+o(n^2))$，其中 $c<35/13$，那么该**证书表达式**
$N\mathfrak d(\alpha_n)\exp(-c n^2+o(n^2))$ 趋于无穷，不能沿任何无限子列趋零。
这不把实际范数的上界倒读成下界，也不排除更强实处估计。
例如 $35/13>239/100$，有精确余量 $393/1300$。

本稿未证明真实完整分母成本的匹配上界，没有完成主猜想，也不作用于原 MAIN 的 Rodrigues 数族。
