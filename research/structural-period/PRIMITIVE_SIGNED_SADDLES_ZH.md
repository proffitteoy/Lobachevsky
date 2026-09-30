# 本原 Hermite 三角形的真实 signed 指数：有限退化与全阶消失判定

相关：[signed真实率主稿](PRIMITIVE_SIGNED_SADDLES_ZH.md)、[相位审定](PRIMITIVE_SIGNED_PHASE_REVIEW_ZH.md)、[有效判零审定](PRIMITIVE_SIGNED_EFFECTIVE_REVIEW_ZH.md)、[全方向率旗标](PRIMITIVE_SIGNED_DIRECTION_FLAGS_ZH.md)、[旗标审定](PRIMITIVE_SIGNED_DIRECTION_FLAGS_REVIEW_ZH.md)。

2026-09-30。独立续稿，已通过相位与有效性独立审读，见 [PRIMITIVE_SIGNED_PHASE_REVIEW_ZH.md](PRIMITIVE_SIGNED_PHASE_REVIEW_ZH.md) 与 [PRIMITIVE_SIGNED_EFFECTIVE_REVIEW_ZH.md](PRIMITIVE_SIGNED_EFFECTIVE_REVIEW_ZH.md)。全文固定原来的简单极点族，不改其齐次化次数，不换归一化，也不改既有算术证明。这里给一个全 $M$ 的有效结构定理：每个固定代数线性组合的真实实指数，要么来自一个有限的代数候选集合并只带有限次幂损失，要么最终固定次数模型的整个序列精确为零，从而原实际次数序列最终为零。该判定不是有限 $n$ 扫描，也不等于原猜想或最小有限处范数预算已经解决。

## 0. 结果先行与依赖

沿用已审 [Angelesco 主稿](PRIMITIVE_ANGELESCO_ANALYSIS_ZH.md)。固定 $M\ge3$，令
\[
f=f_M,\quad R=\deg f,\quad d=R+1,\quad
W(X)=(4-X^2)f(X)^2.
\]
按从左到右记 $W$ 的 $R+1$ 个正 lobe 峰为 $x_i$，峰高 $M_i=W(x_i)$；记
\[
\mathcal P=\prod_{i=0}^RM_i,\qquad
\beta=\frac{R+1}{2}.
\]
原权重满足 $Q_n=W^nS_n$，$\deg S_n\le R$，且 $S_n$ 是唯一的区间 moment 插值多项式。原几何族用实际 $s_n=\deg S_n$ 齐次化。

**本稿主定理。**

1. 每个 $[X^k]S_n$ 要么对所有整数 $n\ge0$ 恒零，要么最终非零。因此 $s_n$ 最终稳定为一个可有限精确判定的偶整数 $s$。这里 $n=0$ 只是 moment 系统的自然延伸，不增加算术主张。
2. 对固定代数实权 $w_a$，在最终的同一个 $s$ 分支上，原三角形组合
   \[
   J_n(w)=\sum_aw_aJ_{n,0}(c_a)
   \]
   要么从某一项起恒零，要么存在实代数数 $\lambda>0$、$A\ne0$ 和整数 $k\ge0$，使
   \[
   \boxed{J_n(w)\sim\pi A\lambda^n n^{-1-k}.}
   \tag{0.1}
   \]
   更有全部整数次 $1/n$ 渐近展开，所有除去共同 $\pi$ 的系数均为实代数数。
3. $\lambda$ 必属于有限集合
   \[
   \boxed{\{G_{a,b}/M_i:\ 0\le i\le R,\ b\text{ 为三角形 }a\text{ 的弦 lobe}\}.}
   \tag{0.2}
   \]
   $G_{a,b}$ 是该弦 lobe 的唯一非退化峰高。相同指数必须完整合并；不能只检查单点 $S_*(X)=0$。
   固定 $s$ 延伸的全 $n$ 恒等式，不自动覆盖原 $s_n$ 不同的有限早期项。
4. 每个相同指数群的全阶消失可由一个**可计算的非零多项式系数微分算子**与有限多个**精确代数 Taylor 系数**判定。若全阶消失，该组不是仅“超代数小”，而是其完整 signed density 和所有 $n$ 的 Mellin moments 精确为零。

第4点使用 holonomic integration 的有效闭包。直接的一手依据为 Oaku, [arXiv:1108.4853v2](https://arxiv.org/abs/1108.4853v2)，PDF第15页 Theorem1、第18页 Algorithm4；同时读了作者[勘误](https://www.lab.twcu.ac.jp/oaku/JSC2013errata.pdf)：必须有对积分变量的 proper support，涉及 Algorithm8 时还必须作相应 localization/saturation。本稿在 §6.1 进一步用平方代换消去半整数边界权，直接使用光滑振幅版本的 Algorithm4；支撑紧，因此满足 proper support，也不需要依赖 Algorithm8 的特殊化步骤。辅助阅读：Chyzak 的 [2011 讲义](https://www.numdam.org/item/10.5802/ccirm.14.pdf) 第23—24页的纯微分 holonomic 终止性；Lairez [1404.5069v3](https://arxiv.org/abs/1404.5069v3) 第1—2页的代数 period/Picard–Fuchs 接口。后两篇不代替本稿对 signed density 解析性和首阶判据的证明。一般 holonomic 闭包不是这里的新定理；本稿是把这些有效工具连同精确相位与归一化应用于当前同一原始族。

## 1. 所有 n 依赖必须先吸入相位

令
\[
-2=a_0<a_1<\cdots<a_R<a_{R+1}=2,\qquad I_i=(a_i,a_{i+1}),
\]
\[
d\mu(X)=\frac{dX}{\sqrt{4-X^2}},\quad
\ell_i=\int_{I_i}d\mu=\pi e_i,\quad e_i\in\mathbb Q_{>0}.
\]
定义固定大小矩阵
\[
\mathcal M_n(i,j)=\int_{I_i}X^jW(X)^n d\mu(X),\qquad0\le i,j\le R.
\]
其 determinant $D_n>0$；$S_n$ 的系数向量为 $\mathcal M_n^{-1}\ell$。

暂固定一个偶整数 $s\in[0,R]$。这一步只定义一个固定分支的实泛函，稍后证明原来的 $s_n$ 最终正好是其中一个分支。写
\[
\theta_a=2\pi a/M,\quad c_a=\cos\theta_a,\quad s_a=\sin\theta_a>0,
\]
\[
z_a(v)=(1-v+c_av,s_av),\quad
r_a(v)=|z_a(v)|>0,\quad X_a(v)=2(1-v+c_av)/r_a(v).
\]
三角形参数为 $(x,y)=\rho z_a(v)$，$0\le\rho,v\le1$；Jacobian 是 $s_a\rho$，恰消去 $J_{n,0}$ 定义中的 $1/s_a$。

置
\[
h(x,y)=2y\,r^Rf(2x/r),\qquad H_a(v)=h(z_a(v))^2.
\]
$f$ 的根集关于0对称，所以 $h$ 确实是 degree $d=R+1$ 的实齐次多项式，不是含 $r$ 的非代数函数。于是
\[
\mathcal T_{a,n}^{(s)}[B]
=\int_0^1\!\int_0^1
\bigl(\rho^{2d}H_a(v)\bigr)^n
\frac{\rho^{s+1}r_a(v)^s B(X_a(v))}{1-\rho^2r_a(v)^2}\,d\rho\,dv.
\tag{1.1}
\]
剩余振幅完全独立于 $n$。原积分在 $s=s_n$ 时恰为 $\mathcal T_{a,n}^{(s)}[S_n]$，没有径向补齐或重新齐次化。

## 2. Cramer 的精确 signed 多积分

令 $\Delta(y_0,\ldots,y_R)=\prod_{j<k}(y_k-y_j)$。对缺省指标 $i$，将第 $i$ 行的坐标换成 $X_a(v)$，记
\[
\Delta_i(X;\mathbf x)=\Delta(x_0,\ldots,x_{i-1},X,x_{i+1},\ldots,x_R),
\]
其中 $x_j\in I_j$，$j\ne i$。Cramer 与逐行积分严格给出
\[
D_n\mathcal T_{a,n}^{(s)}[S_n]
=\sum_{i=0}^R\ell_i\int
\Phi_{a,i}^{n}\,\Omega_{a,i}^{(s)},
\tag{2.1}
\]
\[
\Phi_{a,i}=\rho^{2d}H_a(v)\prod_{j\ne i}W(x_j),
\tag{2.2}
\]
\[
\Omega_{a,i}^{(s)}=
\frac{\rho^{s+1}r_a(v)^s\Delta_i(X_a(v);\mathbf x)}{1-\rho^2r_a(v)^2}
\,d\rho\,dv\prod_{j\ne i}\frac{dx_j}{\sqrt{4-x_j^2}}.
\tag{2.3}
\]
积分域是 $[0,1]^2\times\prod_{j\ne i}\overline I_j$。振幅可以变号；其全变差有限，因为 Vandermonde 和其它有界因子可被固定常数控制，而 $\int_T(1-r^2)^{-1}dxdy<\infty$。

每条弦在 $h(z_a(v))$ 的连续零点之间分成有限个开 lobe $B_{a,b}$。把 (2.1) 按这些 lobe 分开。以下每个基本块的域为
\[
\mathcal D_{a,i,b}=[0,1]\times\overline B_{a,b}\times\prod_{j\ne i}\overline I_j.
\]
这是真实原域分割；不引入依赖 $n$ 的 cutoff。

## 3. 每块仅一个非零临界值

### 3.1 圆周区间

已审严格凹性
\[
(\log W)''=-\frac1{(2-X)^2}-\frac1{(2+X)^2}
-2\sum_{j=1}^R\frac1{(X-a_j)^2}<0
\]
给每个 $I_j$ 内唯一非退化峰 $x_j$，峰高 $M_j$。它们是
\[
g(X)=Xf(X)-(4-X^2)f'(X)=0
\tag{3.1}
\]
的实根，按区间选择；$W'=-2fg$。

### 3.2 弦 lobe

$h$ 是互异实线性因子的乘积。事实上，成对根 $\pm\alpha$ 给
\[
4x^2-\alpha^2(x^2+y^2)
=\bigl(\sqrt{4-\alpha^2}x-\alpha y\bigr)
 \bigl(\sqrt{4-\alpha^2}x+\alpha y\bigr);
\]
若有根0则另外给 $x$，再加定义中的 $y$。这些根线不同，弦不经过原点，因此弦多项式的有限根互异且全部实；平行于弦的因子只给非零常数。$v=0,1$ 均为根，所以每个 lobe 的两端确实为零。

若弦多项式的全部有限实根为 $b_j$，则
\[
(\log H_a)''(v)=-2\sum_j(v-b_j)^{-2}<0.
\]
故每个 $B_{a,b}$ 内有唯一非退化峰 $v_{a,b}$，由 $h(z_a(v))'=0$ 定义。置
\[
G_{a,b}=H_a(v_{a,b})>0,\quad
\kappa_{a,b}=-(\log H_a)''(v_{a,b})>0.
\]

### 3.3 全块相位及边界

在 $\rho>0$ 且相位非零处
\[
\partial_\rho\Phi_{a,i}=2d\Phi_{a,i}/\rho>0.
\]
所以内部没有非零临界点，正最大值必在 $\rho=1$。该边界上，临界方程逐变量分离，唯一解是所有 $x_j$ 与 $v$ 各在自己的峰。因此唯一正临界值是
\[
\boxed{E_{a,i,b}=G_{a,b}\prod_{j\ne i}M_j
=\mathcal P\,G_{a,b}/M_i.}
\tag{3.2}
\]
其它边界均有一个相位因子为零，故只贡献临界值0。最大点有一个正常数阶端点方向 $\rho$，以及 $R+1$ 个非退化二次方向。

## 4. signed pushforward 在整个 (0,E) 解析

将有限 signed measure $\Omega_{a,i}^{(s)}$ 由 $\Phi$ 推到 $[0,E]$，记为 $d\nu(t)$。它无原子：$\Phi=0$ 或 $\Phi=E$ 的原像均为零测集，其余 level 也是光滑余维1集。

固定任意紧子区间 $[t_0,t_1]\subset(0,E)$。相应相位 slab 与全部 $\Phi=0$ 边界分离，因此其中的平方根和 $1-\rho^2r_a(v)^2$ 均无奇性。它仅可能接触 $\rho=1$ 这个平滑边界；其边界相位的梯度在 slab 上非零。

这里可直接构造解析的沿相位向量场。令 $\mathbf z=(v,(x_j)_{j\ne i})$，取
\[
Y=\frac{(1-\rho)^2\Phi_\rho\,\partial_\rho+
\sum_l\Phi_{z_l}\,\partial_{z_l}}
{(1-\rho)^2\Phi_\rho^2+\sum_l\Phi_{z_l}^2}.
\tag{4.1}
\]
分母在 slab 上严格正，$Y\Phi=1$，且 $Y$ 在 $\rho=1$ 相切。其局部解析 flow 保持边界并把纤维解析平移。把 $\iota_Y\Omega$ 拉到一个固定紧纤维上，积分给 $d\nu/dt$；被积函数在参数的某个共同复邻域解析，由紧性可逐项积分。

因此
\[
\boxed{d\nu(t)=p(t)dt,\qquad p\text{ 在 }(0,E)\text{ 实解析}.}
\tag{4.2}
\]
这一步不依赖振幅的符号。

**关键结论。** 对相同 $E$ 的有限多块，连同 $\ell_i$、$w_a$ 完整加权后，若其靠近 $E$ 的 density germ 为零，则解析恒等定理使它在整个 $(0,E)$ 恒零。又端点无原子，故这整个指数群的所有 Mellin moments
\[
\sum_{E_{a,i,b}=E}w_a\ell_i\int\Phi_{a,i}^n\Omega_{a,i}^{(s)}
\]
对每个整数 $n\ge0$ 精确为零。这里没有留下一个未知的“比任何 $n^{-N}$ 都小”的尾巴。

## 5. 局部代数正则形与准确的共同 π 因子

固定一个块的最大点，采用有指定正导数的代数 Morse 坐标
\[
W(x_j)/M_j=1-u_j^2,\quad x_j(0)=x_j,\quad x_j'(0)>0,
\]
\[
H_a(v)/G_{a,b}=1-u_0^2,\quad v(0)=v_{a,b},\quad v'(0)>0.
\tag{5.1}
\]
反函数由一个多项式方程及所选分支确定，其 Taylor 系数可逐项用实代数运算求出。正导数分别为
\[
x_j'(0)=\sqrt{2/\kappa_j},\quad
\kappa_j=-(\log W)''(x_j)>0,
\qquad v'(0)=\sqrt{2/\kappa_{a,b}}.
\]

令 $w=1-\Phi/E$。消去径向变量：
\[
\rho=\left(\frac{1-w}{\prod_{l=0}^{R}(1-u_l^2)}\right)^{1/(2d)},
\qquad
\left|\frac{\partial\rho}{\partial w}\right|
=\frac{\rho}{2d(1-w)}.
\tag{5.2}
\]
径向条件 $\rho\le1$ 等价于 $\prod_l(1-u_l^2)\ge1-w$。在小正 $w$ 时，整个 level 都在最大点邻域。

令 $y_l=u_l^2$，把 $2^{R+1}$ 个符号分支完整相加。每个平方根的两个 Jacobian 给 $y_l^{-1/2}$ 乘一个解析代数偶部；故振幅是
\[
\prod_l y_l^{-1/2}\times\text{解析代数函数 }B(\mathbf y,w).
\]
再用有理三角变换
\[
t_0=y_0,\quad t_1=(1-y_0)y_1,\quad\ldots,\quad
 t_l=\prod_{h<l}(1-y_h)y_l
\tag{5.3}
\]
把 $1-\prod_l(1-y_l)$ 变成 $\sum_lt_l$。变换 Jacobian 与所有剩余因子仍解析代数，且在原点等于相应原因子。

最后令 $t_l=wz_l$，得到 normalized deficit density
\[
\boxed{d\nu(E(1-w))\text{ 的正向推前密度}
=C_\beta w^\beta B_{a,i,b}^{(s)}(w)\,dw,}
\tag{5.4}
\]
这里“正向”意为对 deficit $w$ 推前，不是说 signed density 为正；并且
\[
C_\beta=\frac{\Gamma(1/2)^{R+1}}{\Gamma(\beta+1)}
=\frac{\pi^\beta}{\Gamma(\beta+1)},
\tag{5.5}
\]
\[
B_{a,i,b}^{(s)}(w)
=C_\beta^{-1}\int_{\substack{z_l\ge0\\\sum z_l\le1}}
\prod_lz_l^{-1/2}\,\widetilde B(w\mathbf z,w)\,d\mathbf z
\in\overline{\mathbb Q}\{w\}.
\tag{5.6}
\]
式 (5.6) 的代数系数性不是猜测：对单项式 $\mathbf z^{\alpha}$，归一化积分恰为
\[
\frac{\prod_l(1/2)_{\alpha_l}}{(\beta+1)_{|\alpha|}}\in\mathbb Q.
\tag{5.7}
\]
因此任一有限 Taylor jet 可在一个明确的实代数数域里精确求出。

令 $e_i=\ell_i/\pi$。相同 $E$ 群的完整 normalized germ 定义为
\[
\boxed{U_{E,s,w}(w)=\sum_{E_{a,i,b}=E}w_a e_i B_{a,i,b}^{(s)}(w).}
\tag{5.8}
\]
为了避免变量同名，下文把固定权向量写作 $\mathbf w$，把 germ 写作 $U_{E,s,\mathbf w}(w)$。群 density 的共同因子准确是
\[
\boxed{\pi C_\beta w^\beta U_{E,s,\mathbf w}(w).}
\tag{5.9}
\]
其中 $\pi C_\beta$ 是一个正有理数乘 $\pi^{\lfloor(R+1)/2\rfloor+1}$。因此判别全部 Taylor 系数为零只涉及代数数判零，不涉及未知 period 常数。

## 6. 可计算 annihilator 与有限首阶阈值

### 6.1 D-finite 的有效性

(5.6) 的被积函数代数，积分域为固定有理标准单纯形，参数 $w$ 在0的邻域。可以在代数扩张上构造 integrand 的 holonomic annihilating ideal，再按 polynomial inequalities 做积分消去，得到某个非零
\[
L=\sum_{j=0}^r p_j(w)\partial_w^j,\qquad p_j\in F[w],
\tag{6.1}
\]
使 $LB_{a,i,b}^{(s)}=0$；$F$ 是包含所有选定根和平方根的有效实代数数域。对有限个块取算子的公共左倍数即可消去完整群 $U$。

这里不必用边界半幂的特殊化算法。设 $k=R+1$，在 (5.6) 直接令 $z_l=t_l^2$，则
\[
\prod_lz_l^{-1/2}\,d\mathbf z=2^k\,d\mathbf t,
\qquad t_l\ge0,\quad\sum_lt_l^2\le1.
\tag{6.1a}
\]
被积函数变成 $\widetilde B(w\mathbf t^2,w)$，在 $w=0$ 的一个共同邻域和整个闭正象限球上是光滑解析代数函数。其定义方程与选定 Taylor 分支给出有效 holonomic 输入；支撑固定且紧，满足作者勘误中的 proper support。现在直接使用 Oaku Theorem1/Algorithm4 的终止算法，不需要 Algorithm8 或其 saturation 假设，也不是无限猜测 ODE。前述归一化常数 $2^k/C_\beta$ 与参数无关，不影响 annihilator。等价的逐变量 Mellin convolution/holonomic 消去也给同一结论。

### 6.2 不需假设 regular singular 的有限判零

给任何非零 $L$，去掉零项并置
\[
\delta=\min_j(\operatorname{ord}_0p_j-j),\qquad
I_L(z)=\sum_{\operatorname{ord}_0p_j-j=\delta}
\operatorname{lc}_0(p_j)(z)_j,
\tag{6.2}
\]
其中 $(z)_j=z(z-1)\cdots(z-j+1)$。$I_L$ 是非零多项式：参与的最高 $j$ 给唯一最高次数项。

若一个非零解析解 $U(w)=u_Kw^K+\cdots$ 满足 $LU=0$，最低可能次项必给
\[
I_L(K)=0.
\tag{6.3}
\]
这一论证也覆盖 $K<j$，因为下降阶乘此时为0。于是令
\[
B_L=\max\{k\in\mathbb Z_{\ge0}:I_L(k)=0\},
\]
若集合为空则记 $B_L=-1$。实代数系数多项式的所有非负整数根可通过精确根隔离及有限整数检验求出。

得到完全有限的判据：
\[
\boxed{U\equiv0\ \Longleftrightarrow\
[w^j]U=0\quad(0\le j\le B_L).}
\tag{6.4}
\]
若不全为零，第一个非零系数的次数就是 $K\le B_L$。算子不必最小，也不必0为常点；非最小算子只会使阈值较大。这里没有用“非零多项式必不抵消积分”的错误推断。

## 7. 所有 Laplace 阶与真实指数

对一个非零群，令 $K=\operatorname{ord}_0U$，$u_K\ne0$。由 (5.9)、局部收敛级数和有限全变差，逐项 Watson 展开给
\[
\sum_{E_{a,i,b}=E}w_a\ell_i\int\Phi^n\Omega
\sim E^n\pi C_\beta
\sum_{k\ge K}u_k\frac{\Gamma(\beta+k+1)\Gamma(n+1)}
{\Gamma(n+\beta+k+2)}.
\tag{7.1}
\]
右侧是全渐近展开的记号；每截断到有限阶都有相应余项，不能把整个通常发散的 $1/n$ 展开当作收敛级数。

首项准确为
\[
\pi^{\beta+1}(\beta+1)_K u_K
E^n n^{-\beta-K-1}.
\tag{7.2}
\]
对所有不同 $E$ 从大到小排序，丢掉 (6.4) 判定为全零的群。若全部为零，则固定 $s$ 下组合序列对全部 $n\ge0$ 精确为零。否则最大的剩余 $E_*$ 严格支配其余指数；不存在 $(-1)^n$ 振荡，因为全部相位非负。

分母的唯一最大点是 $(x_0,\ldots,x_R)$，其 Vandermonde 正。记
\[
a_i=\frac{\sqrt{2/\kappa_i}}{\sqrt{4-x_i^2}}>0,\qquad
A_D=\Delta(x_0,\ldots,x_R)\prod_i a_i>0.
\]
则
\[
D_n\sim\pi^\beta A_D\mathcal P^n n^{-\beta},
\tag{7.3}
\]
而且有全部整数次 $1/n$ 展开，除去共同 $\pi^\beta$ 后系数全代数。

除以 (7.3)，得
\[
\boxed{J_n^{(s)}(\mathbf w)
\sim \pi\frac{(\beta+1)_Ku_K}{A_D}
\left(\frac{E_*}{\mathcal P}\right)^n n^{-1-K}.}
\tag{7.4}
\]
这证明 (0.1)，并给真正指数
\[
\lambda=E_*/\mathcal P\in\{G_{a,b}/M_i\}.
\]
全部后续系数由 (7.1) 的 Gamma 商展开与 (7.3) 的形式级数除法有效生成，均为 $\pi$ 乘实代数数。

### 第一阶与原 $S_*$ 的精确连接

对最外层候选 $\lambda_0=\max_{a:w_a\ne0,b}G_{a,b}/\mu_*$，令 $G_*$ 为其中的最大弦峰，$\mu_*=\min_iM_i$，并记最外候选临界值 $E_0=\mathcal P\lambda_0$。这里尚不假设它等于真正最大非零群的 $E_*$。只有 $G_{a,b}=G_*$ 与 $M_i=\mu_*$ 的配对参与。置
\[
a_{a,b}^{(s)}=\frac{r_a(v_{a,b})^s}{2d(1-r_a(v_{a,b})^2)}
\sqrt{2/\kappa_{a,b}},
\]
并令 $L_i$ 为峰点的 Lagrange 基。则
\[
\frac{U_{E_0,s,\mathbf w}(0)}{A_D}
=\sum_{a,b:G_{a,b}=G_*}w_a a_{a,b}^{(s)}
\sum_{i:M_i=\mu_*}\frac{e_i}{a_i}L_i(X_a(v_{a,b})).
\tag{7.5}
\]
内层是 $S_*/\sqrt\pi$。若 (7.5) 非零，则 $E_*=E_0$、$K=0$，真实率就是旧上界 $G_*/\mu_*$；若为零，必须继续到有限阈值 $B_L$。单点零只说明首阶可能消失，不能推出指数下降；只有整个群 germ 恒零才允许删去这个指数。

## 8. 实际齐次化次数最终稳定

对 $S_n$ 的第 $k$ 个系数用 Cramer：
\[
[X^k]S_n=\frac1{D_n}\sum_i\ell_i(-1)^{i+k}
\det\mathcal M_n[\widehat i,\widehat k].
\tag{8.1}
\]
每个 minor 是 $R$ 个区间上的积分，振幅为一个固定 alternant 多项式，全部 $n$ 依赖为
\[
\Psi_i=\prod_{j\ne i}W(x_j).
\]
其域内部只有唯一非退化最大点，正临界值仅为
\[
E_i=\mathcal P/M_i;
\]
所有边界相位为0。和 §4 相同的论证给 pushforward density 在 $(0,E_i)$ 解析。

令 $\gamma=R/2$。平方 Morse 坐标加单纯形截面给各相同 $E_i$ 群的 deficit density
\[
\pi\frac{\pi^\gamma}{\Gamma(\gamma)}
 w^{\gamma-1}U_{E,k}(w)\,dw,
\qquad U_{E,k}\in\overline{\mathbb Q}\{w\}.
\tag{8.2}
\]
这里的基本 Dirichlet moments 是 $\prod(1/2)_{\alpha_j}/(\gamma)_{|\alpha|}$，故归一化后的 jets 仍全代数。对 $R=1$，这是直接的 $w^{-1/2}$ 乘代数解析 germ，不需要0维积分的形式误用。

有效消去也可完全归到 §6.1 的光滑闭球情形。归一化单纯形截面矩与闭单纯形矩分别以 $(\gamma)_{|\alpha|}$ 和 $(\gamma+1)_{|\alpha|}$ 为分母，二者比为 $(\gamma+|\alpha|)/\gamma$。故对截面中的解析代数振幅 $C(w\mathbf z,w)$ 先作用
\[
1+\gamma^{-1}\sum_jz_j\partial_{z_j},
\tag{8.2a}
\]
再以闭单纯形 Dirichlet 概率测度积分，逐单项式即等于原截面积分。导数仍代数；再令 $z_j=t_j^2$ 即得到光滑代数的固定正象限闭球积分。这样 §8 同样只需要 Oaku Algorithm4 与紧支撑，不靠未说明的奇性特殊化。

同一个 holonomic/indicial 判据给：每个系数 numerator 要么所有指数群精确恒零，要么有最大非零群与有限首阶 $K$。后一情形
\[
[X^k]S_n\sim\sqrt\pi\,A_k M_{i_*}^{-n}n^{1/2-K},
\qquad A_k\in\overline{\mathbb Q}\setminus\{0\}.
\tag{8.3}
\]
因此它最终非零。取所有非恒零系数中最大的 $k$，就得到最终稳定的 $s$。$S_n$ 不可能全部系数恒零，因为 moment 右端 $\ell$ 非零；反射对称保证 $s$ 偶数。

这同时给 $s$ 的终止算法：对有限个 $k=0,\ldots,R$，完成 (8.2) 的有限零判据，然后取最大非恒零者。该算法不替换原先的“按实际次数齐次化”的对象；它证明那个次数最终固定。

## 9. 可判定结构与对称性

输入为 $M$ 和有限个指定实代数数 $w_a$。一个完整证书包含：

1. $f_M$、临界多项式 $g$、各弦多项式 $h(z_a(v))$ 及其导数
2. 所有相关实根的隔离区间、指定正平方根、lobe 归属
3. 各 $M_i,G_{a,b},E_{a,i,b}$ 的精确代数表示及等值分组
4. 每个群的归一化 density germ 定义、一个经有效消去得到的非零算子 $L$
5. $I_L$ 的非负整数根与有限阈值 $B_L$，以及0到 $B_L$ 的精确代数 Taylor 系数
6. 每个系数的恒零/最终非零结论、稳定 $s$，以及最终的 $E_*,K,u_K$

实代数根隔离、排序和判零均是有限算法。ODE 消去可能很大，不宣称多项式复杂度，也未用有限样本拟合一个未经证明的 recurrence。

若有保持相位与域的代数反射，把完整 signed 振幅变成其负值，它会使对应 density 精确为零，故会被以上有限判据识别。反过来，全阶消失未必必须来自一个可见反射，也可能来自 fiber 上的 exact-form 抵消；本稿将它归类为“完整 density 恒零”，而不伪称已枚举所有几何对称群。

作为一般警示，$\int_{-1}^1x(1-x^2)^n dx=0$ 虽振幅非零；而 $\int_{-1}^1x^2(1-x^2)^n dx\asymp n^{-3/2}$ 虽振幅在鞍点为零，指数仍为1。这两种现象在本稿中分别对应 germ 恒零和有限 $K>0$。例子仅解释判据，主定理已经对完整原始 Cramer 组合成立。

## 10. 与原猜想及有限处账目的边界

对原有理关系方向，取已定的代数系数 $w_a=q_a\nu_a$。在指定实嵌入假设 $\xi_q=0$ 时，代数辅助数为 $a_n(q)=-J_n(q)$。已审 [NONVANISHING_FROM_TOP](PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md) 给它最终非零，所以在这种假设下，本稿的全部群恒零分支不可能发生；其真实实指数与首阶由 (7.4) 给出。

其它嵌入仍须保留未消的原 period 主项，不能共轭未知的关系假设。各嵌入的相应 signed 几何组合可按本稿单独分析，但本稿不把它们当作原圆分域中互相共轭的“峰点”。

本稿没有改变已审的 $2T L_{2m}^2$ 清分母格、外侧大素数单层 profile 或 $3(R+1)[K:\mathbb Q]$ 有限预算。**真实实指数可有限精确判定，不意味着最小完整分母理想、所有局部 gcd 或最小范数指数也已经可由本稿判定。** 需要把新得到的实际 $\lambda$ 与同一标量的所有有限处及全部嵌入重新合账，才可能获得原猜想所需的严格负净指数。

本稿提供的进展是：对这一固定原始族，signed 抵消不再是无限阶未知项；它有一个有限、可核验、全参数的精确分流结构。
