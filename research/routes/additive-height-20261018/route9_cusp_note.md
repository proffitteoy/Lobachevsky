# 线路 9 附录：Eisenstein 边界定标、整周期与尖点特殊化

## 0. 范围与结论

本文固定一个整数 $N\geq3$，研究一般分母 $N$ 的 Lobachevsky 值。记

$$
I_N=\{1\leq a<N/2:(a,N)=1\},\qquad
\Lambda(\theta)=\frac12\sum_{n\geq1}\frac{\sin(2n\theta)}{n^2}.
$$

对整数向量 $q=(q_a)_{a\in I_N}$，定义 $L_b(q)=\sum_{a\in I_N}q_a\Lambda(\pi ba/N)$。由于有理关系可以统一清分母，原猜想等价于 $L_1(q)=0\Rightarrow q=0$。

本附录证明以下结果。

1. 原关系可以精确写成权三 Eisenstein cochain 的一个边界定标常数为零。
2. cochain 的有理部分具有统一分母 $24N^3$；这个分母与群元素的字长无关。
3. 无需假设原关系，就能构造一族具有整周期的全纯椭圆截面。原关系仅使其中一个指定尖点的特殊化等于单位元。
4. 每个非零方向都在某个尖点产生非零二次对数项。这是一个不可由有限覆盖、线性定标或代数截面修正消除的局部障碍，阻止该截面代数化。

因此，本附录建立一个明确的特殊化问题，并严格排除对这组辅助对象使用“整周期、尖点延拓、GAGA”完成证明的方案。**本文未证明 Milnor 猜想 B。**

## 1. 唯一归一化与群作用约定

### 1.1 Eisenstein 源

采用 Heumann–Vatsal [HV14] 第 3.1 节的归一化。令 $u,v\in\mathbb Q/\mathbb Z$，并记 $Q_\tau=e^{2\pi i\tau}$。定义

$$
\begin{aligned}
J(3,u,v;\tau)
&=\sum_{\substack{\kappa>0\\\kappa\equiv u\pmod1}}
\kappa^2\sum_{m\geq1}e^{2\pi i m\kappa\tau}e^{2\pi i mv},\\
\phi_{3,u,v}(\tau)
&=\frac{B_3(u)}3-J(3,u,v;\tau)+J(3,-u,-v;\tau).
\end{aligned}
$$

这里 $B_j$ 是周期化 Bernoulli 多项式，特别是

$$
B_2(t)=\{t\}^2-\{t\}+\frac16,\qquad
B_3(t)=\{t\}^3-\frac32\{t\}^2+\frac12\{t\}.
$$

**常数项固定为 $a_0(\phi_{3,u,v})=+B_3(u)/3$。** 本文不更换这一符号。

令 $f_x=\phi_{3,0,x}$。因为 $B_3(0)=0$，

$$
f_x(\tau)
=-\sum_{d,m\geq1}d^2
\bigl(e^{2\pi i mx}-e^{-2\pi i mx}\bigr)Q_\tau^{dm}.
$$

对 $q\in\mathbb Z^{I_N}$，设 $E_q=\sum_{a\in I_N}q_a f_{a/N}$。它是 $\Gamma_1(N)$ 上的权三 Eisenstein 级数，且 $a_0(E_q)=0$。

### 1.2 右作用、左作用与 twisted cocycle

对 $\gamma=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z)$，模形式采用右作用

$$
(E|\gamma)(\tau)=(c\tau+d)^{-3}E(\gamma\tau),\qquad
\phi_{3,u,v}|\gamma=\phi_{3,au+cv,bu+dv}.
$$

特别地，$(E|\alpha)|\beta=E|(\alpha\beta)$，源指标按行向量 $(u,v)\mapsto(u,v)\gamma$ 更新。

令 $V=\mathbb C X\oplus\mathbb C Y$。多项式采用左作用

$$
\gamma\cdot P(X,Y)=P(aX+cY,bX+dY).
$$

所以 $s_X X+s_Y Y$ 的系数列按通常的矩阵 $\gamma$ 左乘。对这种约定，[HV14] Proposition 3.11 的恒等式为

$$
S_E(\alpha\beta)
=S_E(\alpha)+\alpha\cdot S_{E|\alpha}(\beta).
\tag{1}
$$

在 $E$ 的模群上，$E|\alpha=E$，式 (1) 退化为通常的左系数 1-cocycle 恒等式。

对群字 $w=g_1\cdots g_r$，其实际计算式为

$$
\xi_E(w)
=\sum_{j=1}^r
(g_1\cdots g_{j-1})\cdot
\xi_{E|g_1\cdots g_{j-1}}(g_j).
\tag{2}
$$

式 (2) 中左侧累计矩阵和右侧源指标都必须更新，不能把 twisted cocycle 当成固定源上的普通加法。

### 1.3 非零源引理

**引理 1。** 若 $q\ne0$，则 $E_q\ne0$。

**证明。** 写

$$
H_q(m)=\sum_{a\in I_N}q_a(\zeta_N^{am}-\zeta_N^{-am}),\qquad
E_q=\sum_{n\geq1}b_nQ_\tau^n.
$$

由定义，$b_n=-\sum_{d\mid n}d^2H_q(n/d)$。若全部 $b_n$ 为零，则由除子递推或 Dirichlet 卷积反演，全部 $H_q(m)$ 为零。因此，多项式 $P_q(Z)=\sum_{a\in I_N}q_a(Z^a-Z^{N-a})$ 在全部 $N$ 次单位根上为零。它的次数小于 $N$，故 $P_q=0$。其列出的幂次两两不同，因此 $q_a=0$ 对全部 $a$ 成立。$\square$

## 2. 原始边界定标及其精确异常

### 2.1 Heumann–Vatsal 的分解

令 $\iota=\operatorname{diag}(1,-1)$。按 [HV14] 第 3.2.2–3.2.4 节，

$$
\begin{aligned}
S_E^\iota(\gamma)
&=\iota\cdot S_{E|\iota}(\iota^{-1}\gamma\iota),\\
\xi_E&=\frac{S_E+S_E^\iota}{2},\qquad
\xi'_E=\frac{S_E-S_E^\iota}{2i},\qquad
S_E=\xi_E+i\xi'_E.
\end{aligned}
$$

这里权三使一般公式中的 $(-1)^{k-1}$ 等于 $1$。同时 $\phi_{3,u,v}|\iota=-\phi_{3,u,-v}$。对有理源线性组合，$\xi_E$ 取值于 $\mathbb Q X\oplus\mathbb Q Y$。

[HV14] 第 3.2.4 节定义的原始边界定标为

$$
C(\phi_{3,u,v})
=-\frac{X\,\mathbf1_{u=0}}{4\pi^2}
\sum_{n\geq1}\frac{\sin(2\pi nv)}{n^2}
=-\frac{X\,\mathbf1_{u=0}}{2\pi^2}\Lambda(\pi v).
\tag{3}
$$

其中 $u=0$ 指 $u=0$ 在 $\mathbb Q/\mathbb Z$ 中成立。Corollary 3.18 给出

$$
\xi'_E(\gamma)=\gamma\cdot C(E|\gamma)-C(E),
\qquad\gamma\in\mathrm{SL}_2(\mathbb Z).
\tag{4}
$$

对本附录的源，$C(E_q)=-X L_1(q)/(2\pi^2)$。

### 2.2 一般群元素的公式

**定理 2。** 对 $\gamma=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z)$，

$$
\boxed{
\xi'_{E_q}(\gamma)
=\frac{X L_1(q)-\mathbf1_{N\mid c}(aX+cY)L_d(q)}{2\pi^2}.
}
\tag{5}
$$

**证明。** 对每个 $r\in I_N$，源指标经 $\gamma$ 变为 $(cr/N,dr/N)$。由于 $(r,N)=1$，第一个指标为零恰好等价于 $N\mid c$。故

$$
C(E_q|\gamma)
=-\mathbf1_{N\mid c}\frac{X L_d(q)}{2\pi^2}.
$$

代入式 (4)，并使用 $\gamma\cdot X=aX+cY$，即得式 (5)。$\square$

在 $\Gamma(N)$ 上，$d\equiv1\pmod N$，于是

$$
\xi'_{E_q}(\gamma)
=\frac{((1-a)X-cY)L_1(q)}{2\pi^2}.
\tag{6}
$$

因此 $L_1(q)=0$ 使 $\Gamma(N)$ 上的 canonical cochain $S_{E_q}$ 等于 $\xi_{E_q}$。反过来，取 $U_N=\begin{pmatrix}1&0\\N&1\end{pmatrix}$，则 $\xi'_{E_q}(U_N)=-NYL_1(q)/(2\pi^2)$，所以这一 canonical cochain 在 $\Gamma(N)$ 上取有理实值也强迫 $L_1(q)=0$。

在 $\Gamma_0(N)$ 上，式 (5) 保留 $L_d(q)$。假设 $L_1(q)=0$，只能得到

$$
\xi'_{E_q}(\gamma)
=-\frac{(aX+cY)L_d(q)}{2\pi^2}.
$$

因此 diamond 方向的消失等价于相应的旋转关系；它不由 $\Gamma(N)$ 上的消失自动推出。

## 3. 固定分母 $24N^3$ 的生成元证明

定义

$$
B_1^\circ(t)=
\begin{cases}
\{t\}-\frac12,&t\notin\mathbb Z,\\
0,&t\in\mathbb Z.
\end{cases}
$$

记 $S=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$、$T=\begin{pmatrix}1&1\\0&1\end{pmatrix}$。由 [HV14] Theorem 3.12、Proposition 3.7 的有理部分及第 3.2.3 节，得到

$$
\begin{aligned}
\xi_{\phi_{3,u,v}}(S)
&=\frac12B_1^\circ(u)B_2(v)X
-\frac12B_2(u)B_1^\circ(v)Y,\\
\xi_{\phi_{3,u,v}}(T)
&=\frac{B_3(u)}3\left(\frac X2+Y\right).
\end{aligned}
\tag{7}
$$

整数点采用 $B_1^\circ=0$ 是必要的：这些点的相应特殊周期属于式 (3) 的非有理边界项，不应再把通常 $B_1(0)=-1/2$ 代入有理部分。

**定理 3。** 令 $D_N=24N^3$。对全部 $q\in\mathbb Z^{I_N}$ 和全部 $\gamma\in\mathrm{SL}_2(\mathbb Z)$，

$$
D_N\xi_{E_q}(\gamma)\in\mathbb Z X\oplus\mathbb Z Y.
\tag{8}
$$

**证明。** 对 $u,v\in N^{-1}\mathbb Z/\mathbb Z$，有

$$
2N B_1^\circ(u)\in\mathbb Z,\qquad
6N^2 B_2(u)\in\mathbb Z,\qquad
2N^3 B_3(u)\in\mathbb Z.
$$

因此式 (7) 的两个生成元均被 $24N^3$ 清整。群作用保持源指标的分母 $N$，且在 $\mathbb Z X\oplus\mathbb Z Y$ 上为整矩阵。将任意群字代入式 (2)，每一项都被同一个 $D_N$ 清整。

逆元同样成立，因为 cocycle 恒等式给出 $\xi_E(g^{-1})=-g^{-1}\cdot\xi_{E|g^{-1}}(g)$。所以该结论覆盖全部群元素。$\square$

这个证明给出统一分母，而非仅给出可能分母素数的集合。群字变长只增加整向量之和；分母不增长。

### 3.1 可独立复核的群关系约定

在式 (7) 下，源更新分别为 $(u,v)|S=(v,-u)$ 和 $(u,v)|T=(u,u+v)$。验证群关系时，应检验

$$
\xi_E(S^2)=0,\qquad \xi_E((ST)^3)=0,
\tag{9}
$$

因为 $S^2=(ST)^3=-I$ 且 $\xi_E(-I)=0$；这里不能把右源作用的 $-I$ 忽略，它把权三源送到其相反数，而左系数作用也为 $-I$。

随附的 verify_route9.py 使用整数和有理数精确运算，对 $N=3,5,8,12,15$ 的全部源指标对核验式 (9)、$S^4=I$ 及式 (8) 的生成元分母。结果见 verification.json。此计算只用于排查归一化和作用方向错误；定理 3 的证明本身不依赖有限核验。

### 3.2 所有尖点的 Fourier 整性

对任意 $\gamma\in\mathrm{SL}_2(\mathbb Z)$，$E_q|\gamma$ 仍是分母为 $N$ 的源的整数线性组合。其非常数 Fourier 系数由 $\kappa^2$ 和 $N$ 次单位根构成，属于 $N^{-2}\mathbb Z[\zeta_N]$；常数项为 $B_3(u)/3$。所以

$$
6N^3(E_q|\gamma)\in\mathbb Z[\zeta_N][[Q_\tau^{1/N}]].
\tag{10}
$$

这里的固定整性没有将式 (3) 中的 Lobachevsky 周期变成代数数。

## 4. Scalar primitive、常数修正和实际特殊化

### 4.1 原函数及两种一致的 vector 记号

写 $E_q=\sum_{n\geq1}b_nQ_\tau^n$，定义

$$
F_q(\tau)=\sum_{n\geq1}\frac{b_n}{(2\pi i n)^2}Q_\tau^n.
\tag{11}
$$

则 $F_q''=E_q$，且 $F_q(i\infty)=0$。在原始 HV 系数约定下，向量原函数为

$$
H_q(\tau)=(\tau F_q'(\tau)-F_q(\tau))X+F_q'(\tau)Y.
\tag{12}
$$

直接求导得 $H_q'=E_q(\tau)(\tau X+Y)$。由于 $a_0(E_q)=0$，这是从 $i\infty$ 积分得到的原函数；在 $\Gamma(N)$ 上满足

$$
H_q(\gamma\tau)=\gamma\cdot H_q(\tau)+S_{E_q}(\gamma).
\tag{13}
$$

为了直接核对 scalar 常数的符号，也可取 $R=\operatorname{diag}(-1,1)$ 并写

$$
h_q=RH_q=X F_q+(Y-\tau X)F_q'.
\tag{14}
$$

这时 $h_q'=E_q(Y-\tau X)$，群作用必须同时换成 $R\gamma R$，而边界定标变为

$$
C_h(E_q)=RC(E_q)=+\frac{X L_1(q)}{2\pi^2}.
\tag{15}
$$

式 (14) 与原始 HV 约定完全等价；不能把式 (14) 的 vector primitive 与式 (3) 未换基的负号混用。

### 4.2 无条件消去非有理 cocycle 的常数项

令 $C_q=C(E_q)$。由式 (4)，在 $\Gamma(N)$ 上

$$
S_{E_q}(\gamma)
=\xi_{E_q}(\gamma)+i(\gamma\cdot C_q-C_q).
$$

所以 $\widehat H_q=H_q+iC_q$ 满足

$$
\widehat H_q(\gamma\tau)
=\gamma\cdot\widehat H_q(\tau)+\xi_{E_q}(\gamma).
\tag{16}
$$

在式 (14) 的约定中，这是 $\widehat h_q=h_q+iC_h(E_q)$。直接代入得

$$
\widehat h_q
=X\left(F_q+\frac{iL_1(q)}{2\pi^2}\right)
+(Y-\tau X)F_q'.
$$

因此 scalar primitive 的准确修正是

$$
\boxed{\widehat F_q=F_q+\frac{iL_1(q)}{2\pi^2}.}
\tag{17}
$$

正号和 $2\pi^2$ 均由式 (12)–(16) 的直接计算确定。

### 4.3 全纯椭圆截面

若 $\xi_{E_q}(\gamma)=r_X X+r_Y Y$，将式 (16) 的系数代入 $\widehat F_q=\tau\widehat H_{q,Y}-\widehat H_{q,X}$，得到

$$
(c\tau+d)\widehat F_q(\gamma\tau)-\widehat F_q(\tau)
=(a r_Y-c r_X)\tau+(b r_Y-d r_X).
\tag{18}
$$

定理 3 保证式 (18) 乘以 $D_N$ 后属于 $\mathbb Z\tau+\mathbb Z$。故

$$
s_q(\tau)=D_N\widehat F_q(\tau)\pmod{\mathbb Z\tau+\mathbb Z}
\tag{19}
$$

定义 $Y(N)=\Gamma(N)\backslash\mathbb H$ 上通用椭圆曲线的全纯截面。

**式 (19) 的存在性是无条件的。** 它对全部整数向量 $q$ 成立，无需假设 $L_1(q)=0$。原关系只使式 (17) 的常数修正为零。

此外，$q\mapsto s_q$ 是单射。若 $s_q$ 是零截面，则其椭圆对数在连通的 $\mathbb H$ 上等于某个固定整线性函数 $m\tau+n$。两次求导得到 $D_NE_q=0$，由引理 1 得 $q=0$。同样，每个 $q\ne0$ 对应的 $s_q$ 作为全纯截面都不是挠截面。

### 4.4 指定尖点的实际特殊化

在尖点 $\infty$ 取局部参数 $t=e^{2\pi i\tau/N}$；其 Tate 曲线参数为 $Q_\tau=t^N$。由于 $F_q(i\infty)=0$，截面的乘法坐标

$$
u_q(\tau)=\exp(2\pi iD_N\widehat F_q(\tau))
$$

在此尖点延拓为非零单位，且

$$
\boxed{
u_\infty(q)=\exp\left(-\frac{D_N}{\pi}L_1(q)\right)\in\mathbb R_{>0}.
}
\tag{20}
$$

因为指数为实数，$u_\infty(q)=1$ 当且仅当 $L_1(q)=0$。因此原猜想精确等价于：式 (19) 定义的自由阿贝尔截面群，在指定尖点上的特殊化 $q\mapsto u_\infty(q)$ 是单射。

## 5. 非零 Bernoulli 尖点矩阵

### 5.1 尖点常数

对模 $N$ 单位 $c$，取 $\gamma_c=\begin{pmatrix}1&0\\c&1\end{pmatrix}$。由源作用和已固定的正号归一化，

$$
A_c(q):=a_0(E_q|\gamma_c)
=\frac13\sum_{a\in I_N}q_a B_3(ca/N).
\tag{21}
$$

**定理 4。** 有理矩阵 $(B_3(ca/N))_{c,a\in I_N}$ 可逆。因此，$q\ne0$ 必存在模 $N$ 单位 $c$，使 $A_c(q)\ne0$。

### 5.2 全部奇特征的明确计算

记 $G_N=(\mathbb Z/N\mathbb Z)^\times$。令 $\chi$ 为模 $N$ 奇特征，$\chi^*$ 为其原始特征，导子为 $f$。定义

$$
\widehat B_N(\chi)=\sum_{a\in G_N}\overline{\chi(a)}B_3(a/N).
$$

下面证明准确公式

$$
\boxed{
\widehat B_N(\chi)
=\frac{3}{2\pi^3 i}
\left(\frac fN\right)^2
\tau(\overline{\chi^*})L(3,\chi^*)
\prod_{\substack{p\mid N\\p\nmid f}}
\bigl(1-p^2\overline{\chi^*}(p)\bigr).
}
\tag{22}
$$

**证明。** 使用绝对收敛的展开

$$
B_3(x)=\frac{3}{2\pi^3}\sum_{n\geq1}\frac{\sin(2\pi nx)}{n^3}.
$$

由于 $\chi$ 为奇特征，若记
$T_N(\chi)=\sum_{a\in G_N}\overline{\chi(a)}\operatorname{Li}_3(e^{2\pi ia/N})$，则 $\widehat B_N(\chi)=3T_N(\chi)/(2\pi^3i)$。

令 $P$ 为所有满足 $p\mid N$、$p\nmid f$ 的素数之积。Möbius 反演给出

$$
T_N(\chi)
=\sum_{d\mid P}\mu(d)\overline{\chi^*}(d)
\sum_{b=1}^{N/d}\overline{\chi^*}(b)
\operatorname{Li}_3(e^{2\pi ib/(N/d)}).
$$

若 $M=fm$，polylogarithm 的分布公式和原始 Gauss 和恒等式给出

$$
\begin{aligned}
\sum_{b=1}^{M}\overline{\chi^*}(b)
\operatorname{Li}_3(e^{2\pi ib/M})
&=m^{-2}\sum_{r=1}^{f}\overline{\chi^*}(r)
\operatorname{Li}_3(e^{2\pi ir/f})\\
&=m^{-2}\tau(\overline{\chi^*})L(3,\chi^*).
\end{aligned}
$$

代入 $M=N/d$，除子和成为 $\prod_{p\mid P}(1-p^2\overline{\chi^*}(p))$，从而得到式 (22)。$\square$

式 (22) 的所有因子均非零：原始 Gauss 和非零；$L(3,\chi^*)$ 的绝对收敛 Euler 乘积非零；而 $|p^2\overline{\chi^*}(p)|=p^2>1$。

### 5.3 矩阵可逆性

将 $q$ 延拓为 $G_N$ 上的奇函数。矩阵作用为与奇函数 $a\mapsto B_3(a/N)$ 的群卷积，至多再复合一个可逆的指标反演。若全部 $A_c(q)$ 为零，则 Fourier 变换后，每一个奇特征模式都是 $\widehat B_N(\chi)$ 乘以 $q$ 的相应 Fourier 系数。由式 (22) 全部模式非零，得到 $q$ 的全部 Fourier 系数为零，故 $q=0$。这证明定理 4。

这里出现的是 $L(3)$ 与代数 Bernoulli 数据；其非零性不需要关于 Lobachevsky 的 $L(2)$ 型猜想。

## 6. 局部 Tate 二次项障碍

### 6.1 尖点附近的原函数

固定 $q\ne0$，由定理 4 选取 $A_c(q)\ne0$ 的尖点。令 $\gamma=\gamma_c$，并把截面的局部椭圆对数写成

$$
G(\tau)=(c\tau+d)D_N\widehat F_q(\gamma\tau).
$$

对任意全纯 $F$，直接两次求导得到 Bol 恒等式

$$
\frac{d^2}{d\tau^2}\bigl((c\tau+d)F(\gamma\tau)\bigr)
=(c\tau+d)^{-3}F''(\gamma\tau).
$$

故 $G''=D_N(E_q|\gamma)$。尖点宽度为 $w=N$，于是

$$
G(\tau)=\frac{D_N A_c(q)}2\tau^2+\beta\tau+\eta
+O(e^{2\pi i\tau/w}).
\tag{23}
$$

由于这是全纯截面的椭圆对数，环绕一次尖点必须满足

$$
G(\tau+w)-G(\tau)=m\tau+n,
\qquad m,n\in\mathbb Z.
$$

与式 (23) 比较得

$$
\boxed{m=D_NwA_c(q)\ne0.}
\tag{24}
$$

格元素的系数为整数且随 $\tau$ 连续，因此在连通的尖点覆盖上为常数。式 (24) 是局部单值性的自由部分障碍；线性项的具体常数不影响它。

### 6.2 代数或亚纯延拓要求 $m=0$

**定理 5。** 若式 (23) 的截面在尖点可以代数或亚纯延拓，则 $m=0$。因此当前 $s_q$ 在所选尖点不可如此延拓。

**证明。** 取 $t=e^{2\pi i\tau/w}$，Tate 参数为 $Q_\tau=t^w$。若截面可以代数或亚纯延拓，局部 Tate 统一化给出一个非零亚纯代表

$$
u(t)=t^k v(t),\qquad k\in\mathbb Z,
$$

其中 $v$ 为尖点邻域的全纯单位。它的椭圆对数可以取为

$$
G_0(\tau)=\frac{k}{w}\tau+\frac1{2\pi i}\log v(t).
$$

因为 $v$ 是单位，可在整个小圆盘上选择全纯对数。因此 $G_0(\tau+w)-G_0(\tau)=k$，没有 $\tau$ 项。

任意其他椭圆对数与 $G_0$ 相差一个固定格元素 $r\tau+s$，其中 $r,s\in\mathbb Z$；该修正只使环路增量增加常数 $rw$，仍不会出现非零的 $\tau$ 项。所以延拓必要求 $m=0$。这与式 (24) 矛盾。$\square$

局部 Tate 统一化也可在完备域 $\mathbb C((t))$ 上表述为 $E_{t^w}(\mathbb C((t)))\simeq\mathbb C((t))^\times/(t^w)^{\mathbb Z}$；上面的亚纯代表正是其解析形式。它只用于已经具有亚纯或代数延拓的截面，不对任意全纯截面断言存在单值亚纯代表。

### 6.3 常见修正不能消去该障碍

有限覆盖使尖点宽度变为正整数倍，式 (24) 的自由部分也变为相应正整数倍，仍非零。线性定标 $G\mapsto G+r\tau+s$ 只改变环路增量的常数项。加减一个代数截面也不能改变自由部分，因为定理 5 证明每个这样的修正都具有 $m=0$。

若试图通过变换原 Eisenstein 源同时消去全部尖点常数，则定理 4 表明：在本族中这直接要求 $q=0$。因此，消除这些局部二次项并不是原关系假设已经带来的额外结论。

## 7. 已证结果与仍未证明的命题

全纯截面 $s_q$、它的固定整周期、指定尖点的特殊化公式 (20)，以及所有非零方向的不可延拓定理，均已无条件建立。

原关系 $L_1(q)=0$ 仅说明 $u_\infty(q)=1$。尚未证明的是：这能否对本 horizontal 圆分源族强迫 $q=0$。全纯截面的存在性、整 monodromy、普通上同调的有理性，都不能替代这一特殊化单射性。局部定理进一步表明，这组截面不能通过全尖点延拓及 GAGA 来获得所需刚性。

**因此，这是一份具体构造及其严格局部障碍的附录，未完成 Milnor 猜想 B 的证明。**

## 原始来源与核对位置

1. **[HV14]** Jay Heumann and Vinayak Vatsal, *Modular symbols, Eisenstein series, and congruences*, Journal de théorie des nombres de Bordeaux 26 (2014), 709–756。原文：<https://www.numdam.org/item/JTNB_2014__26_3_709_0.pdf>。第 3.1 节、Proposition 3.1 给源及 $+B_3(u)/3$ 常数项；式 (3.1) 给分布与群作用；Proposition 3.11 给 twisted cocycle；Theorem 3.12 给正则化周期；第 3.2.3–3.2.4 节给 $S=\xi+i\xi'$；Corollary 3.18 给式 (4)。本文用生成元重新证明统一分母，并自行推导 scalar 截面、特殊化和局部障碍。
2. **Bernoulli 与原始 Dirichlet 数据。** William Stein, *Modular Forms, A Computational Approach*, “Eisenstein Series and Bernoulli Numbers”：<https://wstein.org/books/modform/modform/eisenstein.html>。本文式 (22) 的诱导特征有限因子由上文 Möbius 反演逐项推导，不把原始特征公式直接用于非原始特征。
3. **Tate 与 Néron 局部模型。** Siegfried Bosch, Werner Lütkebohmert and Michel Raynaud, *Néron Models*, Chapter 1, §1.5：<https://math.arizona.edu/~cais/scans/BLR-Neron_Models/neron1.pdf>。另见 Brian Conrad 的 *Modular Curves* 课程讲义第 19–20 节，特别是第 44 页的 Tate 统一化、第 46 页的解析乘法统一化和 Proposition 20.5：<https://virtualmath1.stanford.edu/~conrad/248BPage/handouts/modularcurves.pdf>。本文只使用 split multiplicative/Tate 情形的局部乘法坐标；不使用全局 Mordell–Weil 秩定理。
