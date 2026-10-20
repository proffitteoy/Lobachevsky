# 第十线路的中间推导：阶数全正性与有理节点 Stieltjes 表示

> 阅读维护：2026-10-20。来源：[逐字节原件](../route10_stieltjes_notes.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。中间分析稿；未修改仓库。

**状态。** 以下给出自含的严格表示、正性定理、若干确实存在抵消的整数方向非零证书，以及这些证书的边界。它们没有证明全部有理方向的非零性，也不主张这些表示在既有文献中从未出现。

## 1. 归一化与基本恒等式

本文固定

$$
C_s(\theta)=\operatorname{Cl}_s(\theta)
 =\sum_{n=1}^{\infty}\frac{\sin(n\theta)}{n^s},
\qquad 0<\theta<\pi,\quad s>0.
$$


当 $s>1$ 时级数绝对收敛；当 $s>0$ 时由 Dirichlet 判别收敛，并在复半平面 $\Re s>0$ 的紧集上局部一致收敛。特别地

$$
D(e^{i\theta})=C_2(\theta),\qquad
\Lambda(\theta/2)=\frac12 C_2(\theta).
$$


所有下文出现的 $2\pi$ 常数均针对 $C_2$。改用 Lobachevsky 函数时，整个线性形式再除以 $2$。

对 $0<x<1/2$，记

$$
y=\frac12-x,\qquad t=x(1-x)=\frac14-y^2,\qquad
w=x(1-x)\left(\frac12-x\right)=ty.
$$


于是 $0<y<1/2,\ 0<t<1/4,\ w>0$。

由 $C_2'(\theta)=-\log(2\sin(\theta/2))$ 及 $C_2(\pi)=0$，有

$$
C_2(2\pi x)
 =2\pi\int_0^y\log(2\cos(\pi v))\,dv.
\tag{1.1}
$$


这里被积函数并非处处非负，但全积分在 $0<y<1/2$ 为正。还需使用端点恒等式

$$
\int_0^{1/2}\log(2\cos(\pi v))\,dv=0.
\tag{1.2}
$$


这可由标准 log-sine 积分直接证明：令
$J=\int_0^{\pi/2}\log(\sin u)\,du =\int_0^{\pi/2}\log(\cos u)\,du$，使用
$\sin(2u)=2\sin u\cos u$ 得 $J=-(\pi/2)\log2$。

## 2. 通用 Stieltjes 函数

定义

$$
h(t)=\frac{C_2(2\pi x)}
 {x(1-x)(1/2-x)},\qquad t=x(1-x).
\tag{2.1}
$$


由于 $x\mapsto x(1-x)$ 在 $(0,1/2)$ 上严格递增，此定义无歧义。

**定理 2.1。** 对 $0<t<1/4$，

$$
\boxed{
h(t)=2\pi\int_0^\infty\frac{\rho(u)}{u+t}\,du,
\qquad
\rho(u)=\frac1u\sum_{n=0}^{\infty}
\left(1-\frac{2n+1}{\sqrt{1+4u}}\right)_+.
}
\tag{2.2}
$$


其中 $z_+=\max(z,0)$。每个固定 $u>0$ 的和实际上有限，且 $\rho(u)>0$。

### 2.1 从余弦乘积到正积分

使用余弦的标准无限乘积

$$
\cos(\pi z)=\prod_{n=0}^{\infty}
\left(1-\frac{4z^2}{(2n+1)^2}\right).
\tag{2.3}
$$


由 (1.1) 改变变量 $v=yz$，并减去 (1.2) 的零值，得到

$$
\frac{C_2(2\pi x)}{y}
=2\pi\int_0^1
\log\frac{\cos(\pi yz)}{\cos(\pi z/2)}\,dz.
\tag{2.4}
$$


对 $0\le z<1$，乘积的各比值因子至少为 $1$，并且

$$
\frac{
1-\dfrac{4y^2z^2}{(2n+1)^2}
}{
1-\dfrac{z^2}{(2n+1)^2}
}
=1+t\,c_n(z),
\qquad
c_n(z)=\frac{4z^2}{(2n+1)^2-z^2}.
\tag{2.5}
$$


因而由单调收敛定理，

$$
h(t)=\frac{2\pi}{t}
\sum_{n=0}^{\infty}\int_0^1
\log(1+t\,c_n(z))\,dz.
\tag{2.6}
$$


这一步交换后全部项非负。端点 $n=0,z=1$ 的对数奇性可积，因此整个右端有限；其有限性也由 (2.4) 直接得到。

使用

$$
\frac{\log(1+tc)}{t}
=\int_0^c\frac{dv}{1+tv}
=\int_{1/c}^{\infty}\frac{du}{u(u+t)}
\qquad(c>0),
\tag{2.7}
$$


再次由 Tonelli 定理交换非负积分。条件 $u\ge1/c_n(z)$ 等价于

$$
z\ge\frac{2n+1}{\sqrt{1+4u}}.
$$


对 $z\in[0,1]$ 的积分因此给出
$(1-(2n+1)/\sqrt{1+4u})_+$，恰好得到 (2.2)。

### 2.2 分段公式及边界审计

令

$$
R(u)=\sqrt{1+4u},\qquad
m(u)=\left\lfloor\frac{R(u)+1}{2}\right\rfloor.
$$


则

$$
\rho(u)=\frac{m(u)-m(u)^2/R(u)}{u}.
\tag{2.8}
$$


在端点 $R(u)=2j+1$ 时，多计的最后一项恰等于零，所以向下取整约定不影响函数值。分段区间为

$$
m(m-1)\le u<m(m+1),\qquad m=1,2,\ldots.
\tag{2.9}
$$


特别地，在 $0<u<2$，

$$
\rho(u)=\frac{1-(1+4u)^{-1/2}}u
=2-6u+O(u^2).
\tag{2.10}
$$


在每个正分界点 $u=m(m+1)$，新增项的值为零，因此 $\rho$ 连续。无需假设其导数在这些分界点连续。

大 $u$ 端的常数可以精确审计。写 $m=R/2+\delta$，其中 $|\delta|\le1/2$，则

$$
m-\frac{m^2}{R}
=\frac R4-\frac{\delta^2}{R}.
$$


因此

$$
\boxed{
\rho(u)=\frac{1}{2\sqrt u}+O(u^{-3/2})
\quad(u\to\infty).
}
\tag{2.11}
$$


于是 $\rho(u)/(u+t)$ 在无穷远为 $O(u^{-3/2})$，在原点有界。这也独立证明 (2.2) 对每个 $t>0$ 收敛，并将 $h$ 延拓为整个正半轴上的 Stieltjes 函数。

### 2.3 严格完全单调性

对任意 $j\ge0,\ t>0$，在紧的正 $t$ 区间上可逐项求导：

$$
(-1)^j h^{(j)}(t)
=2\pi j!\int_0^\infty
\frac{\rho(u)}{(u+t)^{j+1}}\,du>0.
\tag{2.12}
$$


严格不等式来自 $\rho(u)>0$ 对每个 $u>0$ 成立。

## 3. 任意 $N$ 的有理多项式接口

令 $S=\{a_1<\cdots<a_k\}\subseteq I_N$ 为任意非空支持，定义

$$
t_j=\frac{a_j(N-a_j)}{N^2},\qquad
w_j=\frac{a_j(N-a_j)(N-2a_j)}{2N^3}.
\tag{3.1}
$$


它们都是正有理数，且 $0<t_1<\cdots<t_k<1/4$。

对 $q=(q_1,\ldots,q_k)\in\mathbb Q^k$，设

$$
D_S(u)=\prod_{j=1}^k(u+t_j),\qquad
P_q(u)=\sum_{j=1}^k q_jw_j
\prod_{\ell\ne j}(u+t_\ell).
\tag{3.2}
$$


于是 $P_q\in\mathbb Q[u]$，且 $\deg P_q\le k-1$。由不同极点的部分分式唯一性，

$$
P_q=0\quad\Longleftrightarrow\quad q=0.
\tag{3.3}
$$


定理 2.1 给出精确表示

$$
\boxed{
\sum_{j=1}^kq_j C_2(2\pi a_j/N)
=2\pi\int_0^\infty
\rho(u)\frac{P_q(u)}{D_S(u)}\,du.
}
\tag{3.4}
$$


等价的 Lobachevsky 归一化为

$$
\boxed{
\sum_{j=1}^kq_j\Lambda(\pi a_j/N)
=\pi\int_0^\infty
\rho(u)\frac{P_q(u)}{D_S(u)}\,du.
}
\tag{3.5}
$$


因此，若非零 $P_q$ 在 $(0,\infty)$ 上保号，则原有理方向严格非零。允许 $P_q$ 有孤立零点；例如非负非零多项式仍产生严格正的积分。

这是充分条件，可使用精确有理多项式算法，例如 Sturm 序列、平方自由分解及符号检查认证。它没有覆盖所有非零 $q$。

### 3.1 保号证书的明确有理积分下界

若 $P_q\ge0$ 于 $(0,\infty)$ 且不恒为零，则在 $0<u<1$ 上仅有 $n=0$ 的密度项，且

$$
\rho(u)=
\frac4{\sqrt{1+4u}\bigl(\sqrt{1+4u}+1\bigr)}
>\frac4{5+\sqrt5}>\frac12.
$$


又有 $D_S(u)<(5/4)^k$。因此

$$
\boxed{
\sum_{j=1}^kq_j\Lambda(\pi a_j/N)
>
\frac{\pi}{2}\left(\frac45\right)^k
\int_0^1P_q(u)\,du
>0.
}
\tag{3.6}
$$


最后的积分为可精确计算的正有理数。所有不等式严格：非负非零多项式在某个子区间上严格为正，而密度及分母估计在该处严格成立。此式对 $P_q=1$ 的 canonical 方向也直接适用；清分母后的整数方向按同一正比例缩放。

**真实增益。** 在 (3.4) 中，节点 $t_j$、权重 $w_j$、分母 $D_S$ 和分子 $P_q$ 全部属于 $\mathbb Q$。所有分母 $N$ 共用同一个正密度 $\rho$。这不同于原 Mellin 核中出现的 $\cos(2\pi a/N)$ 圆分代数节点。

## 4. 显式且有抵消的整数方向

设

$$
q_j^*=
\frac{(-1)^{k-1}}
{w_j\prod_{\ell\ne j}(t_j-t_\ell)}.
\tag{4.1}
$$


这些数有理、非零，符号依次为 $+,-,+,-,\ldots$。部分分式恒等式直接给出

$$
\sum_{j=1}^k\frac{q_j^*w_j}{u+t_j}
=\frac1{D_S(u)}.
\tag{4.2}
$$


故 $P_{q^*}=1$，并且

$$
\boxed{
\sum_{j=1}^kq_j^*\Lambda(\pi a_j/N)
=\pi\int_0^\infty\frac{\rho(u)}{D_S(u)}\,du>0.
}
\tag{4.3}
$$


用正公分母清分母、再除系数最大公因数，即得 primitive 整数方向。此结论适用于任意 $N$ 和任意支持 $S$，不限于有限个例子。

这些方向恰好杀掉 $k-1$ 个有理矩：

$$
\sum_{j=1}^kq_j^*w_jt_j^\ell=0,
\qquad \ell=0,\ldots,k-2.
\tag{4.4}
$$


对 $m\ge1$，Bernoulli 多项式的反射对称性及 $0,1/2,1$ 三处零点说明

$$
(-1)^{m+1}B_{2m+1}(x)
=w(x)\,Q_{m-1}(x(1-x)),
\tag{4.5}
$$


其中 $Q_{m-1}\in\mathbb Q[t]$ 的次数恰为 $m-1$，最高项为正。因此 (4.4) 也等价于

$$
\sum_jq_j^* C_s(2\pi a_j/N)=0,
\qquad s=3,5,\ldots,2k-1.
\tag{4.6}
$$


若 $N=2k+1$ 是奇素数且 $S=I_N=\{1,\ldots,k\}$，则 (4.1) 化简后与

$$
q_a=(-1)^{a-1}\binom Na
\tag{4.7}
$$


成正比例。具体而言

$$
w_a\prod_{b\ne a}(t_a-t_b)
=\frac{(-1)^{k-a}a!(N-a)!}{2N^{2k+1}}.
$$


由此得到例如 $(1,-2)$ 对 $N=5$、$(1,-3,5)$ 对 $N=7$ 的严格正组合。

有理精确运算检查了以下 primitive 方向的全部 (4.4)：

| $N$ | 支持 $S$ | primitive 整数方向 |
|---|---|---|
| 5 | $1,2$ | $1,-2$ |
| 7 | $1,2,3$ | $1,-3,5$ |
| 9 | $1,2,4$ | $5,-8,14$ |
| 12 | $1,5$ | $7,-11$ |
| 17 | $1,2,3,4,5,6,7,8$ | $1,-8,40,-140,364,-728,1144,-1430$ |
| 24 | $1,5,7,11$ | $29393,-111826,187473,-312018$ |

数值级数只作常数检查，不承担这些严格正性结论的证明。

## 5. $N=12$：可以排除哪些方向，哪里仍有缺口

写

$$
A=C_2(\pi/6)=2\Lambda(\pi/12),\qquad
B=C_2(5\pi/6)=2\Lambda(5\pi/12).
$$


此时

$$
(t_1,t_2)=\left(\frac{11}{144},\frac{35}{144}\right),
\qquad
(w_1,w_2)=\left(\frac{55}{1728},\frac{35}{1728}\right).
\tag{5.1}
$$


分子精确为

$$
\boxed{
P_{(q_1,q_2)}(u)=
\frac5{1728}\left[
(11q_1+7q_2)u
+\frac{77}{144}(5q_1+q_2)
\right].
}
\tag{5.2}
$$


因此，对 $q=(m,-n),\ m,n>0$，

- 若 $n/m\le11/7$，则 $mA-nB>0$；
- 若 $n/m\ge5$，则 $mA-nB<0$。

两个端点都严格：一个对应正的常数分子，另一个对应负的 $u$ 倍数。特别地

$$
\frac{11}{7}<\frac AB<5.
\tag{5.3}
$$


### 5.1 分子变号并不表示积分为零

取 $q=(1,-2)$，其 $P_q$ 在 $u=77/144$ 变号。但可独立严格证明

$$
A-2B>0.
\tag{5.4}
$$


令 $G=C_2(\pi/2)$ 为 Catalan 常数，$H=C_2(\pi/3)$。二倍、三倍分配恒等式给出

$$
A+B=\frac43G,\qquad A-B=\frac12H,
$$


故

$$
A-2B=\frac34H-\frac23G.
$$


由于 $C_2$ 在 $(\pi/3,\pi)$ 上严格递减，$H>G>0$，因此

$$
A-2B>\frac1{12}G>0.
\tag{5.5}
$$


对应的 Lobachevsky 界是

$$
\Lambda(\pi/12)-2\Lambda(5\pi/12)>
\frac1{12}\Lambda(\pi/4)>0.
$$


取 $q=(1,-3)$，其 $P_q$ 在 $u=77/720$ 变号。下文定理 6.2 的严格比值单调性给出

$$
\frac{H}{G}
<
\frac{C_1(\pi/3)}{C_1(\pi/2)}
=\frac43.
$$


因此

$$
A-3B=H-\frac43G<0.
\tag{5.6}
$$


这两项给出更好的具体界 $2<A/B<3$，也展示了保号分子充分条件的真实边界。

### 5.2 尚缺的算术信息

设

$$
J_0=\int_0^\infty\frac{\rho(u)}{D_S(u)}\,du,\qquad
J_1=\int_0^\infty\frac{u\rho(u)}{D_S(u)}\,du,\qquad
\mu=\frac{J_1}{J_0}.
$$


由密度两端渐近，两个积分都有限且严格正。式 (5.2) 给出

$$
\frac AB=
\frac{11\mu+385/144}{7\mu+77/144}.
\tag{5.7}
$$


该分式线性变换有非零有理行列式，故

$$
\boxed{
\frac AB\notin\mathbb Q
\quad\Longleftrightarrow\quad
\mu\notin\mathbb Q.
}
\tag{5.8}
$$


并且 (5.5)、(5.6) 给出

$$
\frac{77}{720}<\mu<\frac{77}{144}.
$$


正密度及全正性没有证明这个加权均值的无理性。不能把 (5.8) 登记成已解决的步骤。对所有满足 $2<n/m<3$ 的有理比例，现有保号论证也没有统一决定 $mA-nB$ 的符号或非零性；单个固定小系数方向通常可进一步作严格数值认证，但不能替代全部方向的量词。

## 6. 独立的一般阶数全正性定理

### 6.1 Mellin 核、严格全正性及合流行列式

对 $\Re s>0,\ 0<\theta<\pi$，有

$$
\Gamma(s)C_s(\theta)=
\int_0^\infty t^{s-1}K(\theta,t)\,dt,\qquad
K(\theta,t)=\frac{\sin\theta}{2(\cosh t-\cos\theta)}.
\tag{6.1}
$$


先在 $\Re s>1$ 逐项积分几何级数，再由解析延拓得到整个 $\Re s>0$。积分在 $0$ 端为 $O(t^{\Re s-1})$，在无穷远为 $O(t^{\Re s-1}e^{-t})$。任意 $s$-导数只增加 $(\log t)^j$，仍局部一致可积。

若 $\theta_1<\cdots<\theta_k$ 且 $t_1<\cdots<t_k$，Cauchy 行列式给出

$$
\det[K(\theta_i,t_j)]_{i,j=1}^k
=
\frac{
2^{-k}\prod_i\sin\theta_i
\prod_{i<j}(\cos\theta_i-\cos\theta_j)
\prod_{i<j}(\cosh t_j-\cosh t_i)
}{
\prod_{i,j}(\cosh t_j-\cos\theta_i)
}>0.
\tag{6.2}
$$


对 $s_1<\cdots<s_k$，广义 Vandermonde 行列式
$\det[t_i^{s_j-1}]>0$。可用实指数多项式的 Rolle 归纳证明非零性；将 $t_i$ 合流到同一点时出现正的 Vandermonde 因子，确定符号为正。

连续 Cauchy–Binet 恒等式于是给出

$$
\det[C_{s_j}(\theta_i)]_{i,j=1}^k
=
\frac{
\displaystyle\int_{0<t_1<\cdots<t_k}
\det[K(\theta_i,t_j)]
\det[t_i^{s_j-1}]
\prod_i dt_i
}{
\prod_j\Gamma(s_j)
}>0.
\tag{6.3}
$$


公式使用有序积分域，故没有额外 $1/k!$；若改成整个 $(0,\infty)^k$，则必须乘 $1/k!$。

令 $M_i(s)=\Gamma(s)C_s(\theta_i)$。合流的 Andréief 恒等式直接给出

$$
\det[M_i^{(j-1)}(s)]_{i,j=1}^k
=
\int_{0<t_1<\cdots<t_k}
\det[K(\theta_i,t_j)]
\prod_i t_i^{s-1}
\prod_{i<j}(\log t_j-\log t_i)
\prod_i dt_i>0.
\tag{6.4}
$$


Leibniz 公式给出的右三角变换对角元均为 $\Gamma(s)$，所以

$$
\boxed{
\det\!\left[
\frac{d^{j-1}}{ds^{j-1}}C_s(\theta_i)
\right]_{i,j=1}^k
=\Gamma(s)^{-k}
\det[M_i^{(j-1)}(s)]_{i,j=1}^k>0.
}
\tag{6.5}
$$


对所有有序子集都成立。这给出扩展完全 Chebyshev 系统，因此非零
$F_q(s)=\sum_{i=1}^kq_iC_s(\theta_i)$
在 $s>0$ 至多有 $k-1$ 个零点，按重数计。

**不依赖 ECT 术语的 Rolle 归纳证明。** 以下把
$f_i(s)=C_s(\theta_i)$ 及其前缀 Wronskian 严格为正作为输入。
当 $k=1$ 时，$f_1>0$，结论显然成立。假设结论已对
$k-1$ 个函数成立，并定义

$$
g_j(s)=\left(\frac{f_{j+1}(s)}{f_1(s)}\right)',
\qquad j=1,\ldots,k-1.
$$

Wronskian 的乘积法则和第一行展开给出

$$
W(g_1,\ldots,g_j)
=\frac{W(f_1,\ldots,f_{j+1})}{f_1^{\,j+1}}>0,
\qquad j=1,\ldots,k-1.
$$

具体而言，先将 $f_1,\ldots,f_{j+1}$ 全部除以 $f_1$，
Wronskian 除以 $f_1^{j+1}$；第一个函数变为 $1$，
沿其行展开，剩余行列式恰为
$W((f_2/f_1)',\ldots,(f_{j+1}/f_1)')$。
特别地 $g_1>0$，因此 $g_1,\ldots,g_{k-1}$ 满足归纳假设。

设 $F=\sum_{i=1}^k c_if_i$ 为非零系数组合。正的全阶
Wronskian 已保证这些函数线性无关，所以 $F$ 不恒为零。
若 $c_2=\cdots=c_k=0$，则 $F$ 无零点。否则

$$
\left(\frac{F}{f_1}\right)'
=\sum_{j=1}^{k-1}c_{j+1}g_j
$$

为非零组合，由归纳假设至多有 $k-2$ 个零点，按重数计。
除以处处正的 $f_1$ 保持每个零点的重数；若 $F$ 有至少
$k$ 个零点，按重数计，则从中选取有限多个零点、使总重数至少
为 $k$。带重数的 Rolle 定理使 $(F/f_1)'$ 至少有
$k-1$ 个零点：各重零点贡献其重数减一，相邻不同零点之间
另贡献一个。与上述 $k-2$ 上界矛盾，完成归纳。

若希望不引用 ECT 的一般结论，可以直接作 Mellin 的变号证明。函数

$$
Q(t)=\sum_iq_iK(\theta_i,t)
$$

的分母恒正，分子是 $\cosh t$ 的非零至多 $k-1$ 次多项式，因此 $Q$ 至多有 $k-1$ 次变号。若 $F_q$ 有比变号数更多的零点（按重数），这些零点及重数使 $Q$ 正交于同维的函数 $t^{s_j-1}(\log t)^\ell$。该实指数合流系统是 ECT；选其中的线性组合在 $Q$ 每个变号处恰有一个简单零点，即可使其与 $Q$ 的乘积处处同号，产生非零积分，矛盾。这也说明零点重数已受到控制。

### 6.2 比值严格单调及有理方向零点稠密

若 $0<\theta<\phi<\pi$，定义

$$
k(t)=\frac{K(\theta,t)}{K(\phi,t)}
=\frac{\sin\theta}{\sin\phi}
\frac{\cosh t-\cos\phi}{\cosh t-\cos\theta}.
$$


此函数随 $t>0$ 严格递减。用概率测度

$$
d\nu_s(t)=
\frac{t^{s-1}K(\phi,t)\,dt}
{\Gamma(s)C_s(\phi)}
$$

表示比值，得到

$$
\frac{d}{ds}\frac{C_s(\theta)}{C_s(\phi)}
=\operatorname{Cov}_{\nu_s}(k(t),\log t)<0.
\tag{6.6}
$$


严格性可由对两个独立变量展开协方差看出：一个函数严格递减，另一个严格递增，而测度在整个正轴有正密度。

所以任何非零两项实线性组合在 $s>0$ 至多有一个零点，若存在则简单。另一方面，比值是连续严格递减函数，故任意非空开区间 $J\subset(0,\infty)$ 的比值像包含非空开区间。由 $\mathbb Q$ 稠密，可选正互素整数 $m,n$ 使

$$
mC_s(\theta)-nC_s(\phi)=0
$$

在 $J$ 内有唯一简单根。

**结论。** 所有两项整数方向的实零点在 $s>0$ 稠密。特别地，不能为全部有理方向建立 $s=2$ 的统一零点隔离邻域。有限零点数也不能自动排除指定的算术点 $2$。

## 7. 任意奇阶矩给出的更多证书

选任意互异正奇数 $s_1<\cdots<s_{k-1}$，令

$$
A_{j,i}=
\frac{(-1)^{(s_j+1)/2}}{s_j!}
B_{s_j}(a_i/N)\in\mathbb Q.
$$


Bernoulli Fourier 公式为

$$
C_{s_j}(2\pi a_i/N)
=\frac{(2\pi)^{s_j}}2A_{j,i},
$$

右侧行缩放严格为正。由 (6.3)，每个删去一列后的 $(k-1)$ 阶子式都严格正。因此

$$
q_i=(-1)^{i-1}\det A^{\widehat i}
$$

是非零交错有理方向，清分母得到整数方向。它使 $F_q$ 在 $s_1,\ldots,s_{k-1}$ 消失，已耗尽 ECT 允许的零点数，故 $F_q(2)\ne0$。

直接将 $s=2$ 加入行列式、恢复升序排列，还给出精确符号

$$
\operatorname{sgn}F_q(2)=(-1)^{\#\{j:s_j<2\}}.
$$


所以若所选奇阶全部至少为 $3$，结果严格正；若包含 $1$，结果严格负。固定 $k-2$ 个奇阶并改变最后一个奇阶，得到无限多个不同的有理射影方向：若两次得到同一方向，就会产生 $k$ 个不同的奇阶零点，违反 ECT。

**两套证明的关系。** 第 4 节选择连续奇阶 $3,5,\ldots,2k-1$，在 Stieltjes 接口中对应常数分子；一般奇阶选择由 ECT 给出，不一定对应保号多项式。两者相互兼容，但均没有覆盖任意有理方向。

## 8. 仍不能越过的最后一步

若 $P_q$ 变号，正密度本身不能阻止

$$
\int_0^\infty\rho(u)\frac{P_q(u)}{D_S(u)}\,du=0.
$$


事实上，若放宽到非原始剩余类，已有恰好消失的反例。取 $N=6$、$x_1=1/6,x_2=1/3$、$q=(2,-3)$，分配恒等式给出

$$
2\Lambda(\pi/6)-3\Lambda(\pi/3)=0.
$$

相应节点及权重为

$$
(t_1,t_2)=(5/36,2/9),\qquad
(w_1,w_2)=(5/108,1/27),
$$

而

$$
P_q(u)=\frac{5-18u}{972}.
$$

该分子在正有理点 $u=5/18$ 变号，且积分精确等于零。这里 $a_2=2$ 不属于 $I_6$，所以不构成 Milnor B 的反例；它严格说明一般正密度加一般有理节点不够，原始剩余类条件必须在最终算术步骤实质性使用。

即使支持限制为 $I_N$，也不能期待这种限制排除变号分子：映射 $q\mapsto P_q$ 是 $\mathbb Q^k$ 到次数至多 $k-1$ 的有理多项式空间的线性同构。逆映射由负节点处插值得到

$$
q_j=\frac{P(-t_j)}
{w_j\prod_{\ell\ne j}(t_\ell-t_j)}.
$$

因此当 $k\ge2$ 时，任意 $c\in\mathbb Q_{>0}$ 的 $P(u)=u-c$ 都对应合法的 primitive 支持有理方向。

对任意有限支持，全部非零有理分子都不可正交于此测度，正是所需的有理独立性。即使只有二次元支持，最先未解决的分子已经是具有正有理根的一次多项式；$N=12$ 的 (5.8) 将其精确压缩为某个 Stieltjes 加权均值的无理性。

因此可将本次已完成内容登记为：

1. 一般阶数的严格全正性与全部合流 Wronskian 正性；
2. 支持大小控制的实零点数界；
3. 任意 $N$ 的有理节点 Stieltjes 表示；
4. 可由有理多项式保号检查认证的方向锥；
5. 任意支持的显式交错整数方向及任意奇阶矩的无限方向族；
6. 对统一阶数零点隔离策略的严格排除。

不得登记为全部 $q$ 非零、$N=12$ 独立性或 Milnor 猜想 B 已证明。

## 9. 一手基础来源

- NIST DLMF 4.22.2：余弦无限乘积，https://dlmf.nist.gov/4.22.E2
- NIST DLMF 24.8.2：Bernoulli 奇阶 Fourier 公式及 $s=1$ 的适用说明，https://dlmf.nist.gov/24.8.E2
- NIST DLMF 25.15.1、25.15.2、25.15.4：Dirichlet $L$ 级数、Euler 乘积及非本原特征因子，https://dlmf.nist.gov/25.15

本稿的密度、常数、保号分子接口及特殊方向从上述基本恒等式逐步推导；没有把外部文献中的全 regulator 非退化结论当作单行有理独立性。
