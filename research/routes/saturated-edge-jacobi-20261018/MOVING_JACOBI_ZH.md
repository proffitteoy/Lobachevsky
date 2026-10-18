# 线路③续推：随阶单项式权与完整 Jacobi 参考

2026-10-18。本稿实际处理一族随阶变化的正则化：给出原域中的辅助数、全部有限处清整、指定嵌入的可用率，并严格判定 N12 下这一清整与解析证书的完整固定参数范围。没有证明 Milnor 猜想，也没有把证书限制写成路线不可能定理。

## 1. 合法的移动权与同一周期

固定原偶分母 $M$、原数域 $K$、非零整数方向 $q$ 和同一 Bézout 数据
$$
G_q=R/D,\qquad RS\equiv\lambda\pmod D,\qquad
W=DS,\qquad \rho=R^2S/D.
$$
$D$ 单首且整除 $t^M-1$，各实嵌入下 $D,S$ 在 $[0,1]$ 正。记 $r=[K:\mathbb Q]$、$w=\deg W$、$z_0=\deg(RS)$。只在指定实嵌入假设原周期 $\xi_q=0$。

取非负整数 $m$，置 $a=2Mm$，作真正的移动选择
$$
S_m=t^aS,\qquad W_m=t^aW,\qquad \rho_m=t^a\rho.
\tag{1.1}
$$
因 $t^a\equiv1\pmod D$，仍有 $RS_m\equiv\lambda\pmod D$，原周期系数不变。权在开方形内除有限零集外为正；端点 $t=0$ 的零不影响 Gram 正定性。

边界保持
$$
B_n=(1,x^M,\ldots,x^{Mn},y^M,\ldots,y^{Mn}),\qquad s=2n+1,
$$
内部为 $(D/R)V_d$，$V_d=K[x,y]_{\deg_x,\deg_y<d}$。从完整 Gram 矩阵移除同一个原周期项，得到 $A^0_{n,d,a}$，并定义
$$
\begin{aligned}
b_{n,d,a}&=\det A^0_{n,d,a}/\det G_{d,a}(W),\\
G_{d,a}(W)_{(i,j),(k,l)}
&=\sum_{\nu=0}^w\frac{W_\nu}
{(a+i+k+\nu+1)(a+j+l+\nu+1)}.
\end{aligned}
\tag{1.2}
$$
这些辅助数均在原 $K$ 中；已经改变辅助数，不能与原固定 $S$ 的分母互换。

指定关系成立时，完整矩阵为正权 Gram。若列函数有关系，乘 $R$ 后得 $RB+Dp=0$，故 $D\mid B$。在 $xy=\zeta$、$\zeta^M=1$ 上代入，边界成为互不相同的 Laurent 单项式，所有系数必须为零。因此 $b_{n,d,a}>0$。

其他嵌入只使用完整 Gram 的上界和原周期矩阵的统一范数界：$0\le t^a\le1$，周期系数仍为固定 $\lambda$，故同样有 $|\sigma(b_{n,d,a})|\le\exp(O_{M,q}(n))$。没有共轭化 $\xi_q=0$。

## 2. 移位 Hilbert 逆与精确高次投影

正确参考为
$$
C_{d,a}=\left(\frac1{a+i+j+1}\right)_{0\le i,j<d},
\qquad H_{d,a}=C_{d,a}\otimes C_{d,a}.
$$
移位 Jacobi 多项式
$$
Q_{j,a}(x)=\sum_{i=0}^j(-1)^{j-i}\binom ji\binom{j+a+i}{j}x^i
\tag{2.1}
$$
具有首系数 $\binom{2j+a}{j}$，且
$$
\int_0^1x^aQ_{i,a}Q_{j,a}\,dx=\delta_{ij}/(2j+a+1).
\tag{2.2}
$$
由 Rodrigues 公式分部积分即可证明。令整矩阵 $B$ 的第 $j$ 列为 $Q_{j,a}$ 的系数，则
$$
C_{d,a}^{-1}=B\operatorname{diag}(2j+a+1)B^{\mathsf T}
\in\operatorname{Mat}_d(\mathbb Z).
\tag{2.3}
$$
所以此移动参考没有因求逆引入新素数。这依赖真实的一维张量分解，不能由“积分为 beta 型”直接断言。

令 $\pi_{d,a}$ 为 $x^a dx$ 正交投影。对整数 $u\ge d$，准确有
$$
\pi_{d,a}x^u=
\frac1{\binom{u+a+d}{d}}
\sum_{i=0}^{d-1}(-1)^{d-1-i}
\binom{i+a+d}{d}\binom ui
\binom{u-i-1}{d-i-1}x^i.
\tag{2.4}
$$
证明：若 $c_i$ 为投影系数，
$1/(z+u)-\sum_{i<d}c_i/(z+i)$ 在 $z=a+1,\ldots,a+d$ 为零。其分子为这些零点因子的常数倍；由 $z=-u$ 的留数，常数为 $\binom ud/\binom{u+a+d}d$。再取 $z=-i$ 的留数，即得 (2.4)。

令 $K_{\nu,d,a}=\pi_{d,a}\mu_{x^\nu}|_{K[x]_{<d}}$。同一内部准确满足
$$
\mathscr A_{d,a}=H_{d,a}^{-1}G_{d,a}(W)
=\sum_{\nu=0}^wW_\nu K_{\nu,d,a}\otimes K_{\nu,d,a}.
\tag{2.5}
$$
这里没有将截断算子 $K_{\nu,d,a}$ 换成 $K_{1,d,a}^{\nu}$。

## 3. 全部内部列及完整标量商的有限处费用

取 $d\ge w$，置
$$
\ell_{d,a}=\binom{2d+a}{d}\prod_{j=1}^{w-1}(2d+a+j).
\tag{3.1}
$$
由
$$
\frac{\binom{2d+a+j}{d}}{\binom{2d+a}{d}}
=\prod_{h=1}^j\frac{2d+a+h}{d+a+h},
$$
它是 $\pi_{d,a}x^d,\ldots,\pi_{d,a}x^{d+w-1}$ 的共同整数分母。令 $T_1$ 对最后 $w$ 个单项式列乘 $\ell_{d,a}$，其余不变，$T=T_1\otimes T_1$。于是
$$
\mathscr A_{d,a}T\in\operatorname{Mat}_{d^2}(\mathcal O_K),
\qquad\det T=\ell_{d,a}^{2wd}.
\tag{3.2}
$$
这清整全部有限处，但没有声称它在移动 Jacobi 情形最优；原固定 Legendre 负质量渐近不能直接套用于 $a\asymp n$。

若 $d>Mn+z_0$，则 $RSB_n\in V_d$，左归一化的源就是该整多项式的系数。存在只依赖原数据的整数 $c_q\ne0$、足够大的非负整数 $c'_q$，使
$$
T_n=a+\max(2Mn,d+Mn)+c'_q,\qquad
c_n=c_q\operatorname{lcm}(1,\ldots,T_n)^2
\tag{3.3}
$$
清除全部边界有限部分与上侧交叉项。

具体地，写 $\rho=\lambda R/D+P_0$，则
$$
t^a\rho=\lambda R/D+P_a,\qquad
P_a=t^aP_0+\lambda R(t^a-1)/D.
\tag{3.4}
$$
$P_a$ 的固定系数分母已计入 $c_q$，次数为 $a+O_{M,q}(1)$。边界两指数为 $M$ 的倍数：相等时去周期后剩整数平方分母；不等时 $(t^u-t^v)/D$ 为整多项式，分母是指数差与矩分母的乘积。交叉项的两分母均不超过 $a+d+Mn+O_{M,q}(1)$，所以 (3.3) 同时付清。

在 $A^0_{n,d,a}$ 左乘 $\operatorname{diag}(c_nI_s,H_{d,a}^{-1})$、右乘 $\operatorname{diag}(I_s,T)$，得到整数矩阵，行列式记作 $V_{n,d,a}$。置
$$
U_{d,a}=\det(\mathscr A_{d,a}T)\in\mathcal O_K\setminus\{0\}.
$$
同一个标量商准确满足
$$
\boxed{
b_{n,d,a}=\frac{V_{n,d,a}}{c_n^sU_{d,a}},\qquad
\log N\mathfrak d(b_{n,d,a})
\le rs\log|c_n|+\log|N U_{d,a}|.
}
\tag{3.5}
$$
任何约消都必须在同一 $V_{n,d,a}$、$c_n^sU_{d,a}$ 上计算；改参考本身没有提供共同理想。

## 4. 随阶权的严格解析收益

置 $\delta=\min_{D(\zeta)=0}|1-\zeta|>0$。对 $R/D$ 的每个简单极点在 $t=1$ 作长度 $L$ 的有限几何展开。有限余项是精确代数恒等式，不要求整个区间落入收敛圆。因此存在 $P_L\in K[t]$、$\deg P_L<L$ 和固定常数 $C_q$，使
$$
|R(t)/D(t)-P_L(t)|
\le C_q\delta^{-L}(1-t)^L,\qquad 0\le t\le1.
\tag{4.1}
$$
这里 $P_L\in K[t]$ 也可直接从 $R/D$ 在 $1$ 处的 Taylor 系数看出，无须扩大系数域。若原分式表示含固定多项式部分，精确并入 $P_L$，只改固定阶数下界。

取 $d=Mn+L$，以 $x^{Mj}P_L(xy)$、$y^{Mj}P_L(xy)$ 分别逼近，均属于 $V_d$。Schur 残差权为 $W(xy)(xy)^a$，故 Hadamard 不等式与准确极值 $\max t^a(1-t)^{2L}$ 给
$$
0<b_{n,d,a}\le
\left[
C_q\delta^{-2L}
\frac{a^a(2L)^{2L}}{(a+2L)^{a+2L}}
\right]^{2n+1}.
\tag{4.2}
$$
$a=0$ 按连续极限解释。

令 $L/n\to\tau>0$、$a/n\to\kappa\ge0$，例如 $a=2M\lfloor\kappa n/(2M)\rfloor$，得到
$$
\log b_{n,d,a}\le-C_{\rm shift}(\kappa,\tau)n^2+o(n^2),
$$
其中
$$
\boxed{
C_{\rm shift}=2\left[
(\kappa+2\tau)\log(\kappa+2\tau)-\kappa\log\kappa
-2\tau\log(2\tau)+2\tau\log\delta\right].
}
\tag{4.3}
$$
这是可用保证率，不是实际最优衰减。增大 $\kappa$ 可以使它为正，但不能保持原清整费用不变。

## 5. N12 的完整固定参数证书判定

写 $h=M+\tau$，$F(u,v)=(u+v)\log(u+v)-u\log u-v\log v$。由 Stirling 公式，
$$
\log|N\det T|=2rwh F(h,h+\kappa)n^2+o(n^2).
\tag{5.1}
$$
每个实嵌入中，若 $W_\sigma\ge m_\sigma>0$，广义 Gram 比给
$\det\sigma(\mathscr A_{d,a})\ge m_\sigma^{d^2}$，从而同一整数内部确实有
$$
\liminf\frac{\log|N U_{d,a}|}{n^2}
\ge2rwh F(h,h+\kappa)+h^2\sum_\sigma\log m_\sigma.
\tag{5.2}
$$
不用共同理想时，(3.5) 还有边界费用。按 $\log\operatorname{lcm}(1,\ldots,T)\sim T$，其二次系数为 $4r(\kappa+2M+\tau)$。以下甚至让此项免费。

现行 $N=12$ 全方向规范中，任何仍可能是关系的方向满足 $r=2,w=8$，$W_\sigma\ge Q/4\ge3/4$；最近极点给 $\delta=\sqrt{2-\sqrt3}<1$。因此 (5.2) 至少为
$$
32h^2\log(2+\kappa/h)+2h^2\log(3/4),\qquad h=12+\tau.
\tag{5.3}
$$
这里仅用了 $F(h,h+\kappa)\ge h\log(2+\kappa/h)$。

另一方面，用 $\kappa\log(1+2\tau/\kappa)\le2\tau$、$\delta<1$，以及 $x[1-\log(2x)]\le1/2$（$0<x<1$），有
$$
C_{\rm shift}\le4\tau\log(2+\kappa/h)+2h.
\tag{5.4}
$$
所以内部费用与此解析保证率之差严格大于
$$
\begin{aligned}
&(32h^2-4\tau)\log2+2h^2\log(3/4)-2h\\
&>h^2\bigl(32\log2+2\log(3/4)\bigr)-h(4\log2+2)>0.
\end{aligned}
\tag{5.5}
$$
最后只需 $h\ge12$、$1/2<\log2<1$、$\log(3/4)>-1/3$；没有浮点判定。

**定理。** 对全部固定 $\kappa\ge0,\tau>0$，现行 N12 的单项式移动权、(3.1) 的整列清整和 (4.3) 的 Taylor 余项保证率，不能独自给出整数范数矛盾；即使边界清整免费，差仍严格为正。

没有由此得到 $b_{n,d,a}$ 的真实分母下界，也没有排除更好的实际约消、其他解析机制或不同移动权。特别没有将固定参考的清整最优性越界推广到移动 Jacobi 参考。

## 6. 精确复核与出处

程序 check_shifted_jacobi.py 用 Python 整数与 fractions.Fraction 验证 Jacobi 正交、参考整逆、高次投影全部矩条件及列清整。覆盖 $a=0,1,2,5,12,24,60,120$、$1\le d\le9$。结果为 shifted_jacobi_checks.json：360 个正交矩、2280 个逆矩条目、5040 个投影矩、43416 个列整性检查全部通过。这些有限检查没有替代上述全参数证明。

- 标准 Jacobi 恒等式：NIST DLMF [§18.5](https://dlmf.nist.gov/18.5)、[§18.9](https://dlmf.nist.gov/18.9)。本稿另外用留数和整基推导投影及清整公式。
- 最小公倍数渐近：NIST DLMF [§27.12](https://dlmf.nist.gov/27.12)。严格限制式 (5.5) 不依赖这一渐近，因为已让边界费用免费。
- 原 Bézout、周期和全方向规范：[mellin-constructions](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/mellin-constructions.md)。
- 已有任意固定矩形与费用：[ANALYTIC_RESIZING_ZH.md](https://github.com/proffitteoy/Lobachevsky/blob/9003d27e50f3a8f611720066e0a3f2f0afbcdc92/research/routes/saturated-carry-20261018/ANALYTIC_RESIZING_ZH.md)。

移动权下同一对象的整性、率及完整参数判定属于本次本地推导，没有主张文献优先权。

