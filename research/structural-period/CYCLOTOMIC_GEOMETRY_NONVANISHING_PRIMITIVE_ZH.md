# 全参数非零性、最小角频率与本原边界投影

相关：[几何线性形式](CYCLOTOMIC_GEOMETRIC_FORMS_ZH.md)、[任意方向非零与本原权重](CYCLOTOMIC_GEOMETRY_NONVANISHING_PRIMITIVE_ZH.md)、[正化成本](CYCLOTOMIC_GEOMETRY_POSITIVIZATION_ZH.md)、[完整审定](CYCLOTOMIC_GEOMETRY_REVIEW_ZH.md)。

日期：2026-09-30。本文补充已冻结的 `CYCLOTOMIC_GEOMETRIC_FORMS_ZH.md`。主猜想仍未证明。

## 0. 对冻结稿的三点范围精确化

独立审读提出的准确表述如下，均不改变第 3—6 节结构结果：

- 冻结稿 §1.1 的负半整数零点按**重数**计数
- §1.2 式 (1.3) 作为形式恒等式适用于任意 $B>S>0$；称其中 $\mathcal U_B$ 为已证分母上界时，需保留 Sun §5 实际使用的 $B\ge20,S\le B/20$ 范围
- §7 对任意非空 torsion 边界子集作 pair 时，应在该子集的定义域上工作；非 Galois 稳定子集不能无说明视为 $\mathbb Q$ 上的 pair

## 1. 正族所需的最小角频率

设
\[
M\ge3,\quad L=M/\gcd(M,2),\quad
H_L(x,y)=\operatorname{Im}(x+iy)^L,\quad F_n=H_L^{2n}.
\]
旋转 $2\pi/M$ 时 $H_L$ 变成自身或其负值，所以 $F_n$ 仍为 $M$ 阶旋转和反射不变的整数多项式。对 $a\in I_M$，$L\theta_a\in\pi\mathbb Z$，两个圆顶点均为 $H_L$ 的零点。又 $L\ge2$，故 $0\le t\le2n\le Ln$。

因此冻结稿高极点全参数证明原样适用，只把**次数相关**的 $M$ 换成 $L$：
\[
d=2Ln,\quad
b_{n,t}=(-1)^t\binom{Ln}{t}\binom{2n}{n}/4^n\ne0,
\]
\[
J_{n,t}(c_a)=b_{n,t}J_0(c_a)+A_{n,t,a}.
\tag{1.1}
\]
这里基域、圆分多项式和顶点元素仍是原来的 $M$，没有换域：
\[
K=\mathbb Q(\zeta_M+\zeta_M^{-1}),\quad
\alpha=2-\zeta_M-\zeta_M^{-1},\quad
N_K(\alpha)=\Phi_M(1).
\]
令 $D_0=4^nL_{2Ln+2}^2$。$t=0$ 时 $D_0$，$t\ge1$ 时
\[
\delta_{n,t}=2L_tD_0\alpha^t
\tag{1.2}
\]
同时清掉全部 $A_{n,t,a}$。固定域里任意整数关系方向的代数辅助数
\[
a_{n,t}(q)=-\sum_{a\in I_M}q_a\nu_aA_{n,t,a},\quad
\nu_a=\sin\theta_a/\sin(2\pi/M)\in\mathcal O_K
\]
仍由同一个 $\delta_{n,t}$ 清分母。理由是 $\alpha_a/\alpha$ 为单位，而非仅声称各嵌入分别可清分母。

特别地 $M=4$ 时 $L=2$，$H_2=2xy$，恢复 EMN 的基本单项式族。偶 $M$ 没有必要使用次数加倍的 $H_M$。

## 2. 所有固定比例高极点族的任意关系方向最终非零

本节填补冻结稿 §6 留下的**新正积分族**非零性；没有借用 Rodrigues 非零引理。

固定任意 $\kappa\in[0,2]$，令 $t_n=\lfloor\kappa n\rfloor$。对每个 $a\in I_M$ 写
\[
\theta=\theta_a=2\pi a/M,\quad s=\sin\theta>0,\quad
T_\theta=\operatorname{conv}\{0,1,e^{i\theta}\},
\]
\[
g=1-r^2,\qquad
W_{\theta,\kappa}(r,\phi)=\frac{r^{2L}\sin^2(L\phi)}{(1-r^2)^\kappa}.
\tag{2.1}
\]
对 $\kappa=0$ 按通常方式取分母 1。

### 引理 1：全域最大率归到同一半个 lobe

三角形的径向边界是
\[
R_\theta(\phi)=\frac1{\cos\phi+\tan(\theta/2)\sin\phi},\qquad0\le\phi\le\theta.
\tag{2.2}
\]
在固定 $\phi$ 下，$r^{2L}/(1-r^2)^\kappa$ 随 $r$ 严格增加。因此 essential supremum 由弦上函数给出：
\[
f_{\theta,\kappa}(\phi)
=\frac{R_\theta(\phi)^{2L}\sin^2(L\phi)}{(1-R_\theta(\phi)^2)^\kappa}.
\]
由于 $L\theta\in\pi\mathbb Z$，其关于 $\phi\leftrightarrow\theta-\phi$ 对称。只需考虑 $0\le\phi\le\theta/2$，在此 $R_\theta$ 严格递减（右端导数可以为零，但函数仍严格递减）。

$|\sin L\phi|$ 的周期为 $\pi/L$。任意后续 lobe 的点可减去整数个周期移到第一 lobe，保持正弦绝对值而增加 $R_\theta$。第一 lobe 的后半再反射至前半，同样增加 $R_\theta$。因为
\[
\theta/2=\pi a/M\ge\pi/(2L),
\]
所有最大率都可在共同闭区间
\[
0\le\phi\le\pi/(2L)
\tag{2.3}
\]
上取得，含相应端点极限。这里不声称最大点总在开区间内：最小角且偶 $M$ 时，右端恰是三角形的角平分线，最大点可以在此。

### 引理 2：$\kappa=2$ 的角点处理

当 $\phi\downarrow0$，
\[
R_\theta(\phi)=1-\tan(\theta/2)\phi+O(\phi^2),
\]
故
\[
f_{\theta,\kappa}(\phi)\sim
\frac{L^2}{(2\tan(\theta/2))^\kappa}\phi^{2-\kappa}.
\]
若 $\kappa<2$，左端极限为 0；若 $\kappa=2$，则为
\[
f_{\theta,2}(0)=\frac{L^2}{4\tan^2(\theta/2)}.
\tag{2.4}
\]
$W_{\theta,2}$ 在二维顶点可能依接近方向而没有单值连续延拓；本证明不使用这种延拓。径向单调性给出弦边界极限作为该顶点附近的上确界，而且从内部可任意逼近它。$H_L$ 在顶点的一阶消失与 $g$ 在三角形内的线性下界保证 $W_{\theta,\kappa}$ 有界，$0\le\kappa\le2$。

### 引理 3：不同本原角的指数率严格排序

令
\[
\mathcal R_{a,\kappa}=\operatorname*{ess\,sup}_{T_{\theta_a}}W_{\theta_a,\kappa}>0.
\]
若 $a_1<a_2$，则
\[
\boxed{\mathcal R_{a_1,\kappa}>\mathcal R_{a_2,\kappa}.}
\tag{2.5}
\]
证明：在共同区间 (2.3) 的每个 $\phi>0$ 上，$\tan(\theta/2)$ 随 $\theta$ 增大，故 $R_\theta$ 严格减小，进而 $R^{2L}/(1-R^2)^\kappa$ 严格减小。在 $\kappa<2$ 时最大值为正而左端值为零，所以选较大角的任一最大点即可作严格比较。$\kappa=2$ 时，即使最大点在左端，(2.4) 也随角严格递减。连续的弦上函数在紧区间达到最大值，完成比较。

### 定理 1：正积分的精确指数率

取有限正测度
\[
d\mu_\theta=\frac{dxdy}{s\,g}.
\]
其总量为 $J_0(c)<\infty$；$g\,d\mu_\theta=dxdy/s$ 亦有限，且二者在三角形内部有相同支撑。由
\[
J_{n,t_n}(c)=\int W_{\theta,\kappa}^{\,n}
 g^{\kappa n-\lfloor\kappa n\rfloor}\,d\mu_\theta
\]
以及 $g\le g^{\kappa n-\lfloor\kappa n\rfloor}\le1$，得到
\[
\int W^n g\,d\mu_\theta\le J_{n,t_n}(c)\le\int W^n d\mu_\theta.
\]
对有限正测度的 $L^n$ 范数极限，两边的 $n$ 次根都趋于相同的 essential supremum。因此
\[
\boxed{\lim_{n\to\infty}J_{n,t_n}(c_a)^{1/n}=\mathcal R_{a,\kappa}.}
\tag{2.6}
\]
没有使用鞍点非退化性、有限拟合或未知常数下界。

### 定理 2：任意固定有理关系方向的全阶非零

固定 $q\in\mathbb Z^{I_M}\setminus\{0\}$，令 $a_0$ 为 $q_a\ne0$ 的最小指标。由于 $\nu_a>0$，由 (2.5)—(2.6)
\[
\frac{J_{n,t_n}(c_a)}{J_{n,t_n}(c_{a_0})}\longrightarrow0
\quad\text{指数地，对所有 }a>a_0.
\]
所以
\[
\boxed{\sum_aq_a\nu_aJ_{n,t_n}(c_a)
=q_{a_0}\nu_{a_0}J_{n,t_n}(c_{a_0})(1+o(1))}
\tag{2.7}
\]
且最终符号为 $q_{a_0}$，对所有充分大的 $n$ 非零。

在仅指定嵌入的关系假设 $\xi_q=0$ 下，
\[
a_{n,t_n}(q)=-\sum_aq_a\nu_aJ_{n,t_n}(c_a)\ne0
\]
对全部充分大 $n$ 成立。**没有共轭这个未知 period 关系。** 其余嵌入始终保留 $b_{n,t_n}\Xi_\sigma(q)$ 的未消主项，按冻结稿式 (6.2) 处理。

### 精确停点

本节闭合新正族的非零性，但没有闭合整数范数净量。此时需要证明同一 $n,t_n$ 上
\[
N\mathfrak d(a_{n,t_n}(q))\,|a_{n,t_n}(q)|
\prod_{\sigma\ne\mathrm{id}}|\sigma a_{n,t_n}(q)|<1
\]
在充分大阶成立。现有全理想上界仍不足。不能把“非零且一个嵌入指数率已知”替换成“完整整数范数趋零”。

## 3. 端点去 log 真正只需要圆分商中的消失

这一节不假设旋转不变，回答能否只围绕本原角构造权重。

设 $F\in\mathbb Z[x,y]$ 为偶数次数 $d=2m$ 的齐次多项式，且 $F(x,-y)=F(x,y)$。写
\[
F=\sum_{k+l=d}\lambda_{kl}z^kw^l,\quad
\lambda_{kl}=\lambda_{lk}\in2^{-d}\mathbb Z,
\quad b_F=\lambda_{mm}.
\]
定义奇多项式
\[
\mathcal L_F(X)=\sum_{k>l}\frac{\lambda_{kl}}{k-l}
U_{k-l-1}(X/2),
\tag{3.1}
\]
其中 $U_j$ 为第二类 Chebyshev 多项式。

### 定理 3：任意偶齐次反射权重的 period–log 分解

存在 $\mathcal B_F(X)\in\mathbb Q[X]$，使所有 $0<\theta<\pi$ 均有
\[
\boxed{\frac1{\sin\theta}\int_{T_\theta}\frac{F\,dxdy}{1-r^2}
=b_FJ_0(\cos\theta)+\mathcal B_F(2\cos\theta)
-\mathcal L_F(2\cos\theta)\log(2-2\cos\theta).}
\tag{3.2}
\]
并且 $2^dL_{d+2}^2$ 同时清掉 $b_F,\mathcal B_F,\mathcal L_F$ 的全部系数。

**证明。** 冻结稿 (4.3) 的 primitive 仍适用，但两条径向边这次不抵消。对 $k>l$、$h=k-l$、$Z=e^{i\theta}$，截到 $r^2\le1-\varepsilon$ 后，两条径向边贡献为
\[
\frac{Z^h-1}{2ih}\int_0^{1-\varepsilon}\frac{T^m}{1-T}dT
=\frac{Z^h-1}{2ih}(-\log\varepsilon-H_m+o(1)).
\]
弦积分用完整端点插值分解
\[
f_{kl}(Z,v)=1+v(Z^h-1)+v(1-v)C_{kl}(Z,v).
\]
弦端截点满足 $v_\varepsilon\sim\varepsilon/(2-2\cos\theta)$。常数部分对称抵消，线性部分给
\[
\frac{Z^h-1}{2ih}\bigl(2+\log\varepsilon-\log(2-2\cos\theta)\bigr).
\]
相加，再将 $(k,l)$ 与 $(l,k)$ 配对并除以 $s$，得到
\[
\frac{U_{h-1}(X/2)}h\left(2-H_m-\log(2-X)\right)
+\text{冻结稿 (4.6) 的多项式部分}.
\]
对角项由径向矩处理。这证明 (3.2)。$H_m$ 的分母整除 $L_m$，$h$ 整除 $L_d$，弦多项式积分分母整除 $L_d$，故总系数分母整除所列统一因子。

令 $\Psi_M(X)$ 为 $\zeta_M+\zeta_M^{-1}$ 的实圆分最小多项式。**显式 log 系数**在全部本原角消失当且仅当
\[
\Psi_M(X)\mid\mathcal L_F(X).
\tag{3.3}
\]
这是针对已写出的系数的陈述，不声称某个含 log 的数值不能因未知 period 关系偶然落入别的数域。特别是 $\log1=0$ 的退化值也不能拿来倒推系数为零。

因为 $\mathcal L_F$ 是奇多项式，可等价使用首一平方自由多项式
\[
f_M(X)=\operatorname{lcm}\bigl(\Psi_M(X),(-1)^{\deg\Psi_M}\Psi_M(-X)\bigr)\in\mathbb Z[X].
\tag{3.4}
\]
其根在取负下稳定，度数 $R\le\varphi(M)$。因此真正足够的是**圆分商中的 log 系数为零**，远弱于每个 Fourier 频率都是 $M$ 的倍数。

## 4. 一个保持 period 系数的有理幂等投影

对奇多项式 $P(X)$，定义
\[
\mathcal D(P)=XP-(4-X^2)P'.
\tag{4.1}
\]
若 $X=2\cos\theta$，则
\[
\mathcal D(P)(2\cos\theta)
=2\frac d{d\theta}\bigl(\sin\theta\,P(2\cos\theta)\bigr).
\tag{4.2}
\]
所以其 Fourier 常数项为零，而 log 系数多项式恰为 $P$。

对给定 $F$，令 $P=\mathcal L_F\bmod f_M$ 为 Euclidean 余式。因 $f_M(-X)=\pm f_M(X)$，$P$ 仍为奇多项式。把 $\mathcal D(P)(2x)$ 齐次化到 $d$ 次，记为 $G_P(x,y)$；次数不会超过原 $d$，奇偶性保证可以乘 $r^2$ 的整数次幂完成齐次化。则
\[
\Pi_M(F):=F-G_P
\]
满足
\[
b_{\Pi_MF}=b_F,\quad
\mathcal L_{\Pi_MF}=\mathcal L_F-P\equiv0\pmod{f_M},\quad
\Pi_M^2=\Pi_M.
\tag{4.3}
\]
这给出一个真正的有理、所有 $M$ 有效的共同 period 系数投影。$f_M$ 首一，所以求余不引入新的代数数分母；但 $\mathcal L_F$ 本来的有理分母必须保留。

**限制：该投影不必保持顶点消失阶或非负性。** 因而不能直接用它改一个高极点小积分，然后假称原收敛性和非零性仍成立。

## 5. 本原边界的高阶 Hermite 权重

可以同时要求去 log 和正确端点消失，而不要求全 $M$ 旋转。

### 定理 4：全 $M,n$ 的有理权重存在与唯一插值构造

固定 $n\ge1$，$R=\deg f_M$，设
\[
N=R(2n+1)+2n.
\]
存在唯一次数 $<N$ 的奇多项式 $P_{M,n}\in\mathbb Q[X]$，使
\[
P_{M,n}\equiv0\pmod{f_M},\qquad
Q_{M,n}:=1+\mathcal D(P_{M,n})
\]
满足
\[
f_M^{2n}(X)(X^2-4)^n\mid Q_{M,n}(X).
\tag{5.1}
\]
$Q_{M,n}$ 是非零偶多项式，次数 $d_{M,n}\le N$。将 $Q_{M,n}(2x)$ 齐次化为次数 $d_{M,n}$ 的多项式 $F_{M,n}^{\rm prim}(x,y)\in\mathbb Q[x,y]$，则：

- period 系数恰为 $b=1$
- 显式 log 系数为 $P_{M,n}$，在所有本原角消失
- 在 $(1,0)$ 及所有本原圆顶点至少消失 $2n$ 阶
- 因而对于 $0\le t\le2n$，高极点积分收敛并有共同 period 系数
  \[
  (-1)^t\binom{d_{M,n}/2}{t}\ne0.
  \tag{5.2}
  \]

**证明。** 在每个内点根 $\xi$（$f_M(\xi)=0$，$\xi\ne\pm2$）上，要求 $P(\xi)=0$ 和 $Q$ 的前 $2n$ 阶 jets 为零。由于 $4-\xi^2\ne0$，一阶方程
\[
XP-(4-X^2)P'=-1
\]
依次唯一决定 $P'(\xi),\ldots,P^{(2n)}(\xi)$。每个内点给 $2n+1$ 个 jets。

在 $X=2$，写 $u=X-2$，$\mathcal D(P)=(2+u)P+(4u+u^2)P'$。第 $j$ 阶 Taylor 系数对未知 $P_j$ 的系数为 $2+4j\ne0$，故 $Q\equiv0\bmod (X-2)^n$ 唯一决定前 $n$ 个 jets；$X=-2$ 同理。总 jets 数恰为 $N$。Hermite 插值给唯一次数 $<N$ 的 $P$。所有条件在 Galois 作用下稳定，故系数为有理数；$P\mapsto-P(-X)$ 保持全部条件，唯一性迫使 $P$ 为奇函数。

由 (4.2)，$\mathcal D(P)$ 平均值为零，故 $Q$ 的 Fourier 常数项为 1，尤其 $Q\ne0$。内点根处 $X=2\cos\theta$ 局部一阶变化，所以 (5.1) 给角方向至少 $2n$ 阶消失；在 $\theta=0,\pi$，$X\mp2$ 二阶变化，$(X^2-4)^n$ 同样给 $2n$ 阶。齐次性把这些角向因子提升为平面顶点的同阶消失。Euler–Stokes 递推只用齐次性及边界正则性，不需旋转不变，因此给 (5.2)。又 $\deg Q\ge2n(R+1)\ge4n$，保证 $d/2\ge2n$，二项式不会在允许范围内消失。

### 5.1 一个不能跳过的反例：只令本原顶点为零不够

$M=8$ 时 $\Psi_8=X^2-2$。看自然的正权重
\[
F=16y^2(x^2-y^2)^2,
\]
它在 $\theta=0,\pi/4,3\pi/4$ 等所需顶点消失。但直接按 (3.1) 得
\[
\mathcal L_F=-X^5/6+7X^3/6-3X,
\quad\mathcal L_F\bmod(X^2-2)=-4X/3\ne0.
\]
所以“homogenized cyclotomic polynomial 在顶点为零”本身不消去端点 log。还必须施加 (3.3) 或等价的 primitive 条件。

### 5.2 次数更低不等于更好的正逼近

$M=12,n=1$ 的构造给
\[
F_{12,1}^{\rm prim}=2y^2(x^2-3y^2)^2(29x^2-3y^2),
\]
次数 8，小于 $H_6^2$ 的次数 12，且 $b=1$、所有所需 log 系数为零。但该权重变号；第 2 节依赖正积分的最大率排序不能不加证明地移植。

更重要的是，Hermite 插值系数有理分母会随 $n$ 变化。令 $C_{M,n}$ 为该权重的实际系数共同分母，则一个完全合法、但未证明足够小的共同清分母因子为
\[
D_0=C_{M,n}2^{d_{M,n}}L_{d_{M,n}+2}^2,
\quad\delta_{n,t}=2L_tD_0\alpha^t\ (t\ge1).
\tag{5.3}
\]
$C_{M,n}$ 不能删去，也不能仅因 degree 更低就假称高度更低。可以把权重乘 $C_{M,n}$ 改为整数系数，但此时共同 period 系数变成 $C_{M,n}$，其余嵌入中同样必须付出这项高度。

## 6. 本轮新增与未完成的边界

已完成的无限命题：

1. 最小角频率 $L=M/\gcd(M,2)$ 的正高极点族，全部共轭共享一个原域清分母理想
2. 任意固定 $\kappa\in[0,2]$、任意固定非零整数方向 $q$，该族余项最终严格非零，且符号可确定
3. 任意偶齐次反射权重的完整 period–log 分解，实圆分商中的去 log 准则及保持 period 系数的有理投影
4. 只围绕本原边界的全参数 Hermite 权重构造，保持共同非零 period 系数及高极点可积性

没有完成：真实完整分母理想净量趋零；primitive 权重的渐近系数高度、符号和任意关系方向非零性；任何借扩模把顶点变成单位后仍能在原域赢得净量的论证。

[check_primitive.py](cyclotomic-geometry-qa/check_primitive.py)、[primitive_checks.txt](cyclotomic-geometry-qa/primitive_checks.txt) 是自行编写的精确归一化回归；其中一维浮点积分只是额外检查。上面的全参数结果依赖所写证明，不依赖有限输出。
