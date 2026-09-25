# 一般分母的 Lobachevsky 算术攻坚：Legendre 替换、显式 holonomy 预算与全处分母计算

日期：2026-09-25。输入仓库：`proffitteoy/Lobachevsky`，固定提交 `57a56067316ded020aadd0248b66e4bd3bc8c0ca`。

**结论状态：一般分母的 Milnor 猜想 B 及最后的整数最小值逃逸定理仍未证明。本报告没有把充分高度条件改称等价命题。** 本轮直接处理任意固定分母，构造、证明和算术程序均以一般 $N$ 为对象。下面各项自足推导未主张文献优先权，也未经独立同行审稿。程序核验与无限阶证明分开记录。没有修改远程仓库。

本轮实际取得的结果是：识别旧 Chebyshev 构造对直接 holonomy 接法的亚纯极点障碍；给出全分母的正 Legendre 替换，保留每阶正规性、同一指数率和素数阶 Frobenius 同余；写出至多 $2h$ 维的有理微分系统；构造各嵌入上的显式亚纯延拓映射并核算完整的标准分母预算；给出任意次数数域的分母理想范数 Smith 公式。另一方面，Habiro 与 Iwasawa 文献核对排除了两种不能成立的直接下降解释。

## 1. 目标、输入和量词

原目标为：对每个 $N\ge3$，$I_N=\{a:0<a<N/2,(a,N)=1\}$ 上的 $\Lambda(\pi a/N)$ 在 $\mathbb Q$ 上线性无关，其中 $\Lambda(t)=-\int_0^t\log|2\sin u|\,du$。不加入常数 $1$。原命题 A 是全部有理关系由奇性、周期性、Kubert 分布关系生成；原命题 B 是固定分母的本原值满维。仓库把 A/B 记作原猜想的等价表述。[R1]

奇分母先用仓库的 $T_N\in GL_r(\mathbb Q)$ 转到 $M=2N$；偶分母取 $M=N,T_N=I$。证明所有偶数 $M$ 即覆盖所有 $N$。整个变换使用有理系数，后文没有对真实周期关系任意施加 Galois 自同构。[R2]

固定偶数 $M\ge4$，定义

$$
h=M/2,\quad r=\varphi(M)/2,\quad \zeta=e^{2\pi i/M},\quad
K=\mathbb Q(\zeta+\zeta^{-1}),\quad
u_k=\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}}.
\tag{1.1}
$$

它满足 $u_0=0,u_1=1,u_{k+1}=(\zeta+\zeta^{-1})u_k-u_{k-1}$，从而 $u_k\in\mathcal O_K$。对每个 $a\in I_M$，$a$ 为奇数，故 $u_{a(hj+k)}=(-1)^ju_{ak}$。

设

$$
\xi_a=\sum_{k\ge1}\frac{u_{ak}}{k^2}
=\frac{2\Lambda(\pi a/M)}{\sin(2\pi/M)},\qquad
s_{a,j}=\sum_{k=1}^{hj+r}\frac{u_{ak}}{k^2},\qquad
\rho=3+2\sqrt2,\quad \alpha=\rho^{-1}.
\tag{1.2}
$$

所有目标同乘一个非零因子，故保留原有有理关系。以下 $q=(q_a)\in\mathbb Z^r$ 固定，$\xi_q=\sum_aq_a\xi_a$。只有进入反证步骤时才假设 $\xi_q=0$。

仓库已给出的等价接口是指定 Gram 序列 $m_d\to\infty\Longleftrightarrow$ 目标无非零整数关系；这个等价性本身没有证明任何一个方向成立。相对地，指定近似族的 $d\log\rho-H_{\rm fin}(q\cdot b_d)\to+\infty$ 只是范数法的充分条件，并非已经证实的必要条件。[R2]

## 2. 旧 Chebyshev 族：消去的只是亚纯极点

先给出直接 holonomy 接法需要面对的一项全阶事实。

对旧核 $R^C_d(u)=(1+T_d(1-2u))/2$，写成 $\sum_j(-1)^jw^C_{j,d}u^j$，定义 $A^C_d=\sum_jw^C_{j,d}$、$B^C_{a,d}=\sum_jw^C_{j,d}s_{a,j}$。这与仓库有限和是同一个对象，只重新编号求和。

对 $j\ge1$，Chebyshev 母函数给出

$$
\sum_{d\ge j}w^C_{j,d}z^d
=\frac{1+z}{4(1-z)}\left(\frac{4z}{(1-z)^2}\right)^j,
\qquad
\sum_{d\ge0}w^C_{0,d}z^d=\frac1{1-z}.
\tag{2.1}
$$

归一化序列的母函数为有理函数

$$
\mathcal A_C(z)=\sum_{d\ge0}A^C_dz^d
=\frac1{2(1-z)}+\frac{1-3z}{2(1-6z+z^2)}.
\tag{2.2}
$$

令 $e^C_{a,d}=A^C_d\xi_a-B^C_{a,d}$。仓库正核尾积分且 $0\le R^C_d\le1$ 给出 $e^C_{a,d}=O_M(1)$，因此 $\mathcal E^C_q(z)=\sum_d\sum_aq_ae^C_{a,d}z^d$ 在单位圆盘全纯。由定义直接得到

$$
\mathcal B^C_q(z)=\xi_q\mathcal A_C(z)-\mathcal E^C_q(z).
\tag{2.3}
$$

**命题 2.1。** 无论 $\xi_q$ 是否为零，$\mathcal B^C_q$ 在单位圆盘内都亚纯；$z=\alpha$ 处至多有一个简单极点。反设 $\xi_q=0$ 只消去这个极点。

证明由 (2.2)–(2.3) 立即得到。CDT 的主要 holonomy 判据允许拉回后的函数亚纯，而非要求它处处全纯。[S1, Theorem 2.5.1；S2, Theorem 2.1] 因此，单独使用这个极点消失，不能把一个原本不允许的函数加入所需的亚纯延拓空间。减去某个有理函数的常数倍也不会凭空增加包含 $1$ 的微分空间维数。

该命题只否定“原样构造、仅凭消去该极点”的接法。它不排除非有理 Hadamard 变换、别的解析覆盖、改进分母或其他 holonomy 应用。

## 3. 正 Legendre 替换：任意分母、每一阶

### 3.1 构造与整数系数

令 $P_d$ 为标准 Legendre 多项式，改取

$$
R^L_d(u)=\frac{1+P_d(1-2u)}2,
\qquad A^L_d=R^L_d(-1)=\frac{1+P_d(3)}2.
\tag{3.1}
$$

其有限展开为

$$
P_d(1-2u)=\sum_{j=0}^d(-1)^j\binom dj\binom{d+j}j u^j,
\quad w^L_{0,d}=1,
\quad w^L_{j,d}=\frac12\binom dj\binom{d+j}j\quad(j\ge1).
\tag{3.2}
$$

有限展开和母函数可由 Jacobi 的 $\alpha=\beta=0$ 特例核对。[S3] 因为 $\binom dj\binom{d+j}j=\binom{d+j}{2j}\binom{2j}j$，且 $\binom{2j}j=2\binom{2j-1}{j-1}$，全部 $w^L_{j,d}$ 都是非负整数。

**定理 3.1。** 定义

$$
B^L_{a,d}=\sum_{j=0}^dw^L_{j,d}s_{a,j},\qquad
b^L_{a,d}=B^L_{a,d}/A^L_d.
\tag{3.3}
$$

这个构造对所有偶数 $M\ge4$、所有 $d\ge0$ 合法；相应 Type-I 辅助系统每阶正规，且有完全有理的误差证书

$$
|\xi_a-b^L_{a,d}|\le\delta^L_{M,d}:=
\frac{M^2}{16A^L_d}J^L_d(r+1),
\qquad J^L_d(v)=\sum_{j=0}^d\frac{(-1)^jw^L_{j,d}}{(hj+v)^2}>0.
\tag{3.4}
$$

同时 $\delta^L_{M,d}\asymp_M\sqrt d\,\rho^{-d}$，其中渐近断言针对证书大小，不声称每个坐标实际误差都达到这个量级。

**证明。** Legendre 的积分表示可由其母函数逐项积分得到：对 $x\in[-1,1]$，$P_d(x)$ 为 $(x+i\sqrt{1-x^2}\cos t)^d$ 在 $[0,\pi]$ 上的平均值。被积数模长至多 $1$，所以 $|P_d(x)|\le1$，从而 $0\le R^L_d\le1$。

仓库任意非负核的消元公式直接适用：$\mathcal A_{R^L_d}=\operatorname{diag}(J^L_d(1),\ldots,J^L_d(r))S_M$，其中 $S_M=(u_{av})$ 非奇异且各矩为正。这里使用的是已有每阶正规性定理，没有声称重新证明了它的文献来源。[R3]

把有限部分和补成全和，再交换有限和与绝对收敛尾级数，得到

$$
A^L_d(\xi_a-b^L_{a,d})=
\frac1{\sin(2\pi/M)}\operatorname{Im}\left[
\zeta^{a(r+1)}\int_0^1
\frac{t^r(-\log t)R^L_d(t^h)}{1-\zeta^at}\,dt\right].
\tag{3.5}
$$

用 $|1-\zeta^at|\ge\sin(2\pi/M)$ 和 $\sin(2\pi/M)\ge4/M$，即得 (3.4)。所有量都是有限有理运算，故不需要浮点正弦或数值积分作证书。

对区间内部的 $x$，上述积分表示的被积数模长几乎处处严格小于 $1$，支配收敛给出 $P_d(x)\to0$。再次支配收敛得到 $J^L_d(v)\to1/(2v^2)$。

另一方面，$P_d(3)=\pi^{-1}\int_0^\pi(3+\sqrt8\cos t)^d\,dt$。最大点 $t=0$ 附近有非退化二次下降，Laplace 法给出

$$
P_d(3)\sim\frac{\rho^{d+1/2}}{\sqrt{2\pi d\sqrt8}},
\qquad A^L_d\asymp\rho^d/\sqrt d.
\tag{3.6}
$$

合并即得所述渐近。证毕。

这项替换保留的是指数 $\log\rho$；相对旧核多出 $\sqrt d$ 的误差因子，不能在最终预算中隐去。辅助多项式次数仍约为 $hd$，没有消除导子成本。

### 3.2 精确矩公式

有一个更紧凑的有理计算方法。设

$$
V_d(s)=\int_0^1u^{s-1}P_d(1-2u)\,du
=\frac{\prod_{j=1}^d(j-s)}{s\prod_{j=1}^d(j+s)}.
\tag{3.7}
$$

可先在 $\Re s>d$ 用 Rodrigues 公式分部积分，再用有理恒等式延拓验证。于是

$$
J^L_d(v)=\frac1{2v^2}-\frac1{2h^2}V_d'(v/h).
\tag{3.8}
$$

程序采用有理函数的双数乘法计算导数，遇到 $s$ 为整数、分子有零时仍可直接使用。它没有对含零因子的表达式取对数导数。

### 3.3 整性与素数阶同余

记 $\ell_n=\operatorname{lcm}(1,\ldots,n)$。从 (3.3) 和 $u_k\in\mathcal O_K$ 得到

$$
\ell_{hd+r}^2B^L_{a,d}\in\mathcal O_K,
\qquad A^L_d\ell_{hd+r}^2b^L_{a,d}\in\mathcal O_K.
\tag{3.9}
$$

这是可证明的共同分母上界，并非实际分母的等式。

**定理 3.2。** 对所有充分大的好素数 $p$，新族满足与旧族相同的 Frobenius 同余

$$
2p^2b^L_{a,p}\equiv
u_p\sigma_p(S_{M,a})\pmod{p\mathcal O_{K,(p)}},
\qquad S_{M,a}=\sum_{k=1}^{h}\frac{u_{ak}}{k^2},
\tag{3.10}
$$

其中 $\sigma_p(\zeta)=\zeta^p$。

**证明。** 对 $1\le j<p$，$w^L_{j,p}\equiv0\pmod p$；对 $j=p$，$w^L_{p,p}=\frac12\binom{2p}p\equiv1\pmod p$。所以 $R^L_p(u)\equiv1-u^p$ 且 $A^L_p\equiv2$。取 $p>\max(h,r)$ 且 $p\nmid M$，所有分母平方的 $p$ 阶至多为 $2$。乘 $p^2$ 后，模 $p$ 只剩最外层 $j=p$ 中 $k=p,2p,\ldots,hp$ 的项，故左端同余于 $\sum_{k=1}^hu_{akp}/k^2$。由 $u_{akp}=u_p\sigma_p(u_{ak})$ 得 (3.10)。上述条件同时保证 $hp+r<p^2$，且不出现 $(h+1)p$ 这一截断外的倍数。证毕。

仓库已证明 $S_{M,a}$ 是 $K$ 的有理基。[R4] 对固定非零 $q$，$S_q=\sum_aq_aS_{M,a}\ne0$。排除固定分母及 $N_{K/\mathbb Q}(S_q)$ 的素因子，另排除有限坏素数后，右端在每个 $p$ 上方素理想处均为单位；$u_p$ 是圆分单位。于是 $v_{\mathfrak p}(q\cdot b^L_{M,p})=-2$。同样，通过有限代数坐标矩阵可知充分大好素数阶的 $b^L_{a,p}$ 构成有理基。

这里没有用局部非零性去证明实周期无关。它保证新族在算术端没有丢掉旧族的关键输入。

## 4. 全分母的 holonomic 系统与真正的分支消失

### 4.1 母函数

由二项式恒等式，对 $j\ge1$，

$$
\sum_{d\ge j}w^L_{j,d}z^d
=\frac{\binom{2j}j}{2(1-z)}
\left(\frac{z}{(1-z)^2}\right)^j.
\tag{4.1}
$$

令 $x=z/(1-z)^2$，并定义

$$
H_a(x)=\sum_{j\ge0}\binom{2j}j s_{a,j}x^j.
\qquad
\mathcal B^L_a(z)=\sum_d B^L_{a,d}z^d
=\frac{s_{a,0}+H_a(x)}{2(1-z)}.
\tag{4.2}
$$

标准 Legendre 母函数 [S3, 18.12.11] 给出

$$
\mathcal A_L(z)=\sum_dA^L_dz^d
=\frac1{2(1-z)}+\frac1{2\sqrt{1-6z+z^2}}.
\tag{4.3}
$$

设 $e^L_{a,d}=A^L_d\xi_a-B^L_{a,d}$、$\mathcal E^L_q=\sum_d(\sum_aq_ae^L_{a,d})z^d$。由 (3.5)，$e^L_{a,d}=O_M(1)$，所以 $\mathcal E^L_q$ 在单位圆盘全纯，而且

$$
\mathcal B^L_q=\xi_q\mathcal A_L-\mathcal E^L_q.
\tag{4.4}
$$

**定理 4.1。** 在从 $z=0$ 延拓的指定分支上，$\xi_q=0$ 当且仅当 $\mathcal B^L_q$ 在 $z=\alpha$ 处全纯。若 $\xi_q\ne0$，该点为真正的平方根分支点，局部绕行一次的差值为

$$
(\mathcal B^L_q)^\gamma-\mathcal B^L_q
=-\frac{\xi_q}{\sqrt{1-6z+z^2}}.
\tag{4.5}
$$

证明只需注意 $\mathcal E^L_q$ 在该点全纯，$\mathcal A_L$ 的平方根项改变符号。它改变了旧构造的解析输入：现在消失的是非亚纯分支。这不是对 $\xi_q=0$ 不可能成立的证明，也不把该等价式本身计作最后定理的突破。

### 4.2 显式微分系统

设 $\vartheta=x\,d/dx$，$s=r+v$、$1\le v\le h$，定义

$$
F_s(x)=\sum_{n\ge0}\frac{(-1)^n\binom{2n}n}{(hn+s)^2}x^n,
\quad G_s=(h\vartheta+s)F_s,
\quad Y=(1+4x)^{-1/2}.
\tag{4.6}
$$

逐项求导即得

$$
\vartheta F_s=(G_s-sF_s)/h,\qquad
\vartheta G_s=(Y-sG_s)/h,
\qquad \vartheta Y=-\frac{2x}{1+4x}Y.
\tag{4.7}
$$

写 $c_s(q)=\sum_aq_au_{as}$、$H_q=\sum_aq_aH_a$。中心二项式递推 $n\binom{2n}n=2(2n-1)\binom{2n-2}{n-1}$ 与相邻部分和之差给出

$$
((1-4x)\vartheta-2x)H_q
=2x\sum_{s=r+1}^{r+h}c_s(q)
\left(\frac2hG_s+\left(1-\frac{2s}h\right)F_s\right).
\tag{4.8}
$$

这是一条精确微分恒等式，不是由有限系数猜出的递推。

在 $z$ 变量中，$Y=(1-z)/(1+z)$ 可消去。以 $\widehat F_s(z)=F_s(x(z))$、$\widehat G_s(z)=G_s(x(z))$、$\widehat H_q(z)=H_q(x(z))$ 记拉回，得到

$$
\begin{aligned}
\widehat G_s'&=\frac1{hz}-\frac{s(1+z)}{hz(1-z)}\widehat G_s,\\
\widehat F_s'&=\frac{1+z}{hz(1-z)}(\widehat G_s-s\widehat F_s),\\
\widehat H_q'&=\frac{2(1+z)}{(1-z)(1-6z+z^2)}
\left[\widehat H_q+\sum_s c_s(q)\left(\frac2h\widehat G_s+
\left(1-\frac{2s}h\right)\widehat F_s\right)\right].
\end{aligned}
\tag{4.9}
$$

初值为 $\widehat F_s(0)=1/s^2$、$\widehat G_s(0)=1/s$、$\widehat H_q(0)=\sum_aq_as_{a,0}$。连续 $h$ 个 $s$ 中恰有一个为 $h$ 的倍数，其 $c_s(q)=0$，可以删去对应的两个辅助函数。因此包含常数 $1$ 的微分闭包由至多 $2(h-1)+1+1=2h$ 个函数生成。

这个数是**维数上界**，没有当作线性无关性证明。不同 $q$ 还可能使更多 $c_s(q)$ 为零。

### 4.3 周期积分解释

式 (4.6) 也可写成

$$
F_s(x)=\int_0^1\frac{t^{s-1}(-\log t)}{\sqrt{1+4xt^h}}\,dt.
\tag{4.10}
$$

故一般分母的新输入是一族代数曲线 $y^2=1+4xt^h$ 上带对数的积分，$h$ 随分母变化。这提供了普遍的代数周期积分表达，不依赖某个特殊常数的二维模型。本文未构造或计算其完整 mixed motive，也没有把曲线表示本身当成周期单射性定理。

把 (4.8) 改写为 $d(\sqrt{1-4x}H_q)/dx=2R_q(x)/\sqrt{1-4x}$，其中 $R_q$ 为右端方括号里的辅助函数组合，得到

$$
\xi_q=s_{q,0}+2\int_0^{1/4}\frac{R_q(t)}{\sqrt{1-4t}}\,dt.
\tag{4.11}
$$

这里端点系数等于 $\xi_q$，可从 $s_{q,j}\to\xi_q$ 及中心二项式 Abel 极限直接证明。它把目标放进一个显式连接常数，便于后续重数估计；并未证明这个常数非零。

## 5. 不止比较收敛半径：显式覆盖和 holonomy 预算

### 5.1 全部嵌入的可用延拓

令 $\Omega=\mathbb C\setminus[1,+\infty)$。式 (4.9) 的辅助方程只有 $0,1$ 两个有限候选奇点，初始解在 $0$ 全纯，故 $\widehat F_s,\widehat G_s$ 在 $\Omega$ 上有单值全纯延拓。$z=-1$ 在 (4.9) 中无奇点。

$\mathcal B^L_q$ 的其余候选奇点只有 $\alpha,\rho$。$\rho$ 不属于 $\Omega$。由 (4.4)，$\mathcal E^L_q$ 在 $\alpha$ 全纯。因此 $\mathcal E^L_q$ 在 $\Omega$ 上单值全纯。这里用到单值性：删去 $0,\alpha$ 后的闭路由两点的小回路生成，二者在初始分支上都平凡，故不会凭空产生另一分支。

在关系成立的指定嵌入，$\mathcal B^L_q=-\mathcal E^L_q$ 本身全纯于 $\Omega$。其他嵌入的相应周期由 $\sum_k\sigma(u_{ak})/k^2$ 定义；没有对实超越数 $\xi_a$ 直接施加 $\sigma$。这些周期不假定为零；它们保留 $\alpha$ 的平方根分支，必须显式处理。

### 5.2 解析映射

取 $k(w)=4w/(1+w)^2$，其将单位圆盘双全纯映到 $\Omega$，且 $k'(0)=4$。令 $a\in(0,1)$ 为 $k(a)=\alpha$ 的唯一实根。对 $a<t<1$，置 $b=a/t$，

$$
T_c(w)=\frac{w-c}{1-\bar c w},\qquad
f_b(w)=T_b^{-1}\bigl(T_{i\sqrt b}(w)^2\bigr).
\tag{5.1}
$$

这是满足 $f_b(0)=0$ 的二次有限 Blaschke 乘积，临界值为 $b$，且 $|f_b'(0)|=2\sqrt b/(1+b)$。

关系嵌入取 $\phi_{0,t}(w)=k(tw)$；其余实嵌入取 $\phi_{1,t}(w)=k(tf_b(w))$。后者在 $\alpha=k(tb)$ 上有二重分歧，所以拉回的平方根成为亚纯函数。由于 $t<1$，这些映射都在闭圆盘的某个邻域全纯，满足判据的实际定义域要求，不能只把边界有极点的极限 Koebe 映射直接代入。

它们的导数满足

$$
|\phi_{0,t}'(0)|=4t,\qquad
|\phi_{1,t}'(0)|=4t\frac{2\sqrt{a/t}}{1+a/t}
\longrightarrow4\sqrt\alpha.
\tag{5.2}
$$

因此所有 $r$ 个实嵌入按数域归一化平均后的极限解析预算为

$$
C_r=\log4-\frac{r-1}{2r}\log\rho.
\tag{5.3}
$$

该数对所有 $r\ge1$ 为正，其极限为 $\log4-\frac12\log\rho=0.5049207741\ldots$。这比只用半径 $1$ 与 $\alpha$ 的圆盘缩放严格更强。

### 5.3 双圆周积分也可精确计算

有限 Blaschke 乘积 $f_b(0)=0$，故把圆周 Haar 测度推前仍是 Haar 测度。又有

$$
k(tz)-k(tw)=\frac{4t(z-w)(1-t^2zw)}{(1+tz)^2(1+tw)^2}.
\tag{5.4}
$$

Jensen 公式给出两个映射共同的双圆周对数积分 $I_t=\log(4t)$。因此这里不只是给出了抽象延拓，而是把 CDT 商式的解析分子和解析分母都算到了显式数值。数域平均与分母类型的用法见 [S1, Remark 8.2.42；S2, Theorem 2.6]。

### 5.4 标准分母证书下，CDT 判据确实没有闭合

**定理 5.1（限定证书的全分母失败）。** 只使用 (4.9) 的当前微分闭包、(5.1)–(5.2) 的覆盖，并且仍以 $(h,h)$ 的最小公倍数类型给包含目标函数的一行计费时，CDT 的正分母条件不能成立。该结论即使把其余辅助函数的分母成本乐观地全部置为零，仍然成立。

**证明。** 设选出的独立函数数为 $m\le2h$。对列呈阶梯形式的分母矩阵，CDT 使用 $\tau=m^{-2}\sum_{i=1}^m(2i-1)\sigma_i$，其中 $\sigma_i$ 是行成本。最乐观的当前证书只有最后一行成本 $2h$，故

$$
\tau_{\rm std}\ge\frac{2h(2m-1)}{m^2}
\ge2-\frac1{2h}\ge\frac74>\log4\ge C_r.
\tag{5.5}
$$

固定加数 $r$ 在 $\ell_{hd+r}$ 中的出现按 CDT 的固定偏移规则处理，不改变渐近斜率。其他辅助函数若有实际分母成本，只会使当前证书更差。于是 $C_r-\tau_{\rm std}<0$，连 holonomy 上界适用所需的正分母都没有，不能声称已经推出维数矛盾。证毕。

**范围。** (5.5) 是对明确证书的下界，绝非真实最优分母成本的下界。它没有否定尚未证明的公共因子约消、另一组含目标函数的算术基、微分闭包以外的新增函数、更好的复或非阿基米德映射、矩阵核或其他 Hermite–Padé 构造。本文没有完成这些改进。

这给出了明确的工作分界：单换 Legendre 核已经修复直接解析障碍，但在当前体系内，仅继续提高相同类型的解析正核逼近，不能绕过 (5.5) 的分母成本。

## 6. 任意次数数域的全处分母理想：精确 Smith 公式

旧报告的二次公式不能未经证明移到所有圆分实域。本节直接在任意数域证明一个可以执行的版本。

**定理 6.1。** 设 $K$ 为次数 $r$ 的数域，选定整基，$0\ne\beta=v/D$，其中 $D\in\mathbb Z_{>0},v\in\mathcal O_K$。令 $T_v\in M_r(\mathbb Z)$ 为乘以 $v$ 的整基矩阵，其 Smith 不变量为 $s_1,\ldots,s_r>0$。则

$$
N\mathfrak d(\beta)=\prod_{i=1}^r\frac D{\gcd(D,s_i)},
\qquad
H_{\rm fin}(\beta)=\sum_{i=1}^r\log\frac D{\gcd(D,s_i)}.
\tag{6.1}
$$

不要求 $D$ 是最小分母，也不要求分解 $D$ 或理想。

**证明。** 分母理想为 $\mathfrak d(\beta)=\{x\in\mathcal O_K:vx\in D\mathcal O_K\}$。映射 $x\mapsto vx\bmod D\mathcal O_K$ 的核正是此理想，故其像的阶为 $N\mathfrak d(\beta)$。Smith 幺模变换在模 $D$ 后仍可逆，逐坐标乘以 $s_i$ 的像有 $D/\gcd(D,s_i)$ 个元素，乘起来即得结论。证毕。

实圆分域可用 $t=\zeta+\zeta^{-1}$ 的幂基。说明其整性：由圆分整数定理 $\mathcal O_{\mathbb Q(\zeta)}=\mathbb Z[\zeta]$，利用 $\zeta^2-t\zeta+1=0$ 可把任一元素写成 $A(t)+\zeta B(t)$；实不变性迫使 $B(t)=0$，因此 $\mathcal O_K=\mathbb Z[t]$。程序从 $\Phi_M(Z)=Z^r\Psi_M(Z+Z^{-1})$ 精确构造 $\Psi_M$，再构造乘法矩阵。

该定理控制全部有限处的实际约消；它本身没有给出随 $d$ 增长的斜率上界。

### 6.2 有限高度诊断

本轮对偶分母 $M\in\{6,8,10,14,16,18,20,22,24,26,28,30,32\}$ 运行相同程序。非一维情形取 $d=5,11,23,47$ 和三个固定整数方向。共得到 288 条实际分母理想记录。

例如 $q=(1,0,\ldots,0),d=47$ 时的 $H_{\rm fin}/d$：

| $M$ | $r$ | Chebyshev | Legendre |
|---:|---:|---:|---:|
| 8 | 2 | 18.768105 | 17.834145 |
| 10 | 2 | 22.546030 | 22.187953 |
| 14 | 3 | 45.969904 | 45.842927 |
| 16 | 4 | 70.747637 | 69.208631 |
| 20 | 4 | 87.334253 | 87.535900 |
| 32 | 8 | 270.609190 | 268.897096 |

整数、Smith 因子与理想范数均精确；仅最后取对数和表格显示使用浮点。Legendre 并不在每个模型上减少实际高度，不能称为已证的全处分母优化。上述方向也没有被假定为真实周期关系，所以这些数值不能反证某个未知关系方向会出现特殊约消。

### 6.3 新族的范数收尾需要保留多项式因子

在反设 $\xi_q=0$ 下，新族给出 $|\sigma_0\beta_p|\ll_{M,q}\sqrt p\,\rho^{-p}$，其他嵌入有界，充分大好素数阶有 $\beta_p\ne0$。因此

$$
1\le N\mathfrak d(\beta_p)|N_{K/\mathbb Q}\beta_p|
\ll_{M,q}\sqrt p\exp(H_{\rm fin}(\beta_p)-p\log\rho).
\tag{6.2}
$$

新族的一条足够收尾条件必须是

$$
p\log\rho-H_{\rm fin}(\beta_p)-\frac12\log p\longrightarrow+\infty
\tag{6.3}
$$

沿同一无限好素数子列成立。本文没有证明 (6.3)，也没有把它写成主猜想的必要条件。

## 7. Habiro、Chern class 和 Iwasawa：不能省略的结构

### 7.1 自由 Habiro 模块不检测圆分 Bloch 类是否为零

实际核对 [S4] Theorem 2、其后的阿贝尔域根单位段落、Proposition 1.5 和 Theorem 10 的相关说明。该文指出：在其系数环与根单位表示假设下，若类有 $\xi=\sum_jn_j[\zeta^j]$ 的所需不变表示，则相应 Habiro 模块由指定 Pochhammer 元生成，因而是全局自由的秩一模块。

当前全圆分域中的整倍数根单位 Bloch 类正落在这种表示范围；自由性并不要求其指定复 regulator 为零，甚至不要求 Bloch 类为零。因此不能把

> 指定复周期消失 $\Rightarrow$ Habiro 模块抽象平凡 $\Rightarrow$ Bloch 类消失

当作闭合方法。最后一个箭头不成立。模群到 Picard 群的映射丢掉了生成元的 Kummer 与 Frobenius 标记，只有保留这些标记的更强下降条件才可能接回仓库的模幂检测。

同一文献 Proposition 1.5(e) 的传播条件是整个形式 germ $f_m(x)=0$，并非只要求极项系数为零。仓库已证明一般非零方向的高阶余切系数不会全部消失；本文没有把已有的全阶展开结果再算作本轮新结果。[R5]

### 7.2 复 Mellin 端的精确专门化

对任意 $N$ 与整数 $q$，设

$$
f_q(t)=\sum_{a\in I_N}q_a\log
\frac{(\zeta_N^ae^{-t};e^{-2t})_\infty}
{(\zeta_N^{-a}e^{-t};e^{-2t})_\infty}.
\tag{7.1}
$$

对 $\Re s>1$ 逐项展开并作 Mellin 积分，绝对收敛允许交换求和，得到

$$
\frac1{\Gamma(s)}\int_0^\infty f_q(t)t^{s-1}\,dt
=-(1-2^{-s})\zeta(s)
\sum_aq_a\left(\operatorname{Li}_{s+1}(\zeta_N^a)
-\operatorname{Li}_{s+1}(\zeta_N^{-a})\right).
\tag{7.2}
$$

在 $s=1$ 的留数为 $-2i\sum_aq_a\Lambda(\pi a/N)$。这与 [S5] 的角色版本相容，但 (7.2) 直接保留了原来的有理 $q$，没有用代数 Fourier 变换偷换系数域。

### 7.3 Iwasawa 端确实得到什么

[S5] Theorem 1.1 识别局部伪测度的完整主部：其系数是 Frobenius-depleted Coleman regulator $D_{p,K}^{[p]}(\eta)=D_{p,K}(\eta)-p^{-2}D_{p,K}(\Phi_{\rm cyc}\eta)$；有界性与这个**局部**量为零等价。Corollary 1.2 在 $p>3$、$\mathbb Z_p$ 系数以及规定的局部比较映射下，进一步等价于局部 $K_3$ 类为零。

(7.2) 的复留数为零，不是上述局部量为零的已证前提。两者共享表示和分配公式，也没有一条已核对的比较定理将单个实 regulator 的核送进全部局部 regulator 的核。

这意味着 Iwasawa 主部定理已经完成了桥梁的局部一端；跨越不同实现仍是当前未证部分。本文没有把局部 $K_3$ 消失反推成全局有理 Bloch 类消失，也没有把模 $p$ Kummer 单射误写成这种反推。

### 7.4 Chern class 的作用边界

[S4] 关于 K-theory 单位与 étale Chern class 的部分说明，相关兼容性确属算术结构，并非偶然的有限域构造。但识别局部实现并不使单个复评价自动单射。本文没有宣称重证 Hutchinson 的一般比较定理；使用的是 [S4] 记录的比较结论和 [S5] 明示的局部主部条件。

## 8. 各技术线在本轮实际做到的位置

Arithmetic holonomy 已从文献口号推进到具体函数、微分闭包、分支、全部嵌入的映射和可计算预算；标准证书在 (5.5) 处失败。Hermite–Padé 一端保留了每阶正规性和整数端点，并得到新的超几何系数系统；没有另外构造出满足满维净误差条件的无限整数矩阵族。

周期积分一端取得 (4.10) 的全分母代数曲线积分表达；未声称已经构造一般 mixed motive 或证明其周期独立。Habiro/Iwasawa 一端完成了现有定理与当前类的条件匹配，并排除了抽象模块自由性与单个留数消失这两种错误捷径；没有得到固定幂下降。

因此，原始六条线中的若干工具在此被组合使用，但本轮没有逐条完成六个独立证明，也没有把未使用的特殊常数文献列为一般分母的结论。

## 9. 复核、文件与证据范围

环境：Python 3.13.5，SymPy 1.14.0。核心数据采用 Python `Fraction`、整系数圆分多项式、精确矩阵与 Smith 标准形。无 PSLQ，无浮点判零。

`verify_general.py` 复核 22 项普适母函数系数恒等式、26 组“分母 × 核”的 Frobenius 与有限代数基检查，以及 288 条全处分母记录。所用偶分母为 $6,8,10,14,16,18,20,22,24,26,28,30,32$。

`verify_system_and_bounds.py` 复核 13 个分母上至次数 12 的全部辅助和目标微分方程，并检查普适有理拉回恒等式；24 次枚举模 $D$ 乘法像与 Smith 公式的独立对照；65 份 Legendre 矩与完全有理误差证书；Blaschke 覆盖、Koebe 差值和标准 holonomy 预算的精确恒等式。程序的次数选择服务于错误检测，不替代本报告的全阶证明。

所有结果 JSON、两次成功运行日志和脚本均在包内。`H_fin_over_d` 及解析预算的小数仅是显示值；精确大整数和有理数保留在对应字段。记录没有把没有发现关系等同于不存在关系。

## 10. 最后结论

本轮没有完成一般 $N$ 的最后定理。它完成的是一个可直接接到现有框架上的全分母替换，并实际证明了该替换保留的解析、算术和微分性质；随后计算发现，当前标准分母证书仍被一条明确的不等式挡住。

原主线的 $m_d\to\infty$ 没有得到独立证明；旧 Chebyshev 族的全处净高度上界也没有得到证明。新 Legendre 族的相应高度条件 (6.3) 同样未证。Habiro/Iwasawa 也没有给出从指定复周期消失到固定幂下降的新增定理。

可以保留为确定成果的是第 2–6 节的构造、恒等式、覆盖和限定成本结论。不能把它们称作主猜想已经解决，或者据此估计只剩一个机械步骤。

## 来源及本轮实际阅读范围

[R1] 仓库 `docs/problem.md`，定义、归一化和 A/B。
https://github.com/proffitteoy/Lobachevsky/blob/57a56067316ded020aadd0248b66e4bd3bc8c0ca/docs/problem.md

[R2] 仓库 `docs/MAIN_CONJECTURE_PROOF_WITH_GAP.md`，特别是 §§2–6 的有理约化、Gram 等价和充分范数接口。
https://github.com/proffitteoy/Lobachevsky/blob/57a56067316ded020aadd0248b66e4bd3bc8c0ca/docs/MAIN_CONJECTURE_PROOF_WITH_GAP.md

[R3] 仓库 `history/submissions/2026-09-24/GLOBAL_FILTER_RESULTS_ZH.md`，§§1–4；任意正核正规性和尾积分作为已有输入。
https://github.com/proffitteoy/Lobachevsky/blob/57a56067316ded020aadd0248b66e4bd3bc8c0ca/history/submissions/2026-09-24/GLOBAL_FILTER_RESULTS_ZH.md

[R4] 仓库 `history/submissions/2026-09-25/RESULTS_ZH.md` 与 `docs/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md`；采用已有半周期代数基结果，不把本地有限验证视为独立重证。
https://github.com/proffitteoy/Lobachevsky/blob/57a56067316ded020aadd0248b66e4bd3bc8c0ca/docs/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md

[R5] 仓库 `history/submissions/2026-09-25/REPORT_ZH.md`，既有一般分母的有限修正、模素数共振与发散结果。
https://github.com/proffitteoy/Lobachevsky/blob/57a56067316ded020aadd0248b66e4bd3bc8c0ca/history/submissions/2026-09-25/REPORT_ZH.md

[S1] Frank Calegari, Vesselin Dimitrov, Yunqing Tang, *The linear independence of 1, ζ(2), and L(2,χ−3)*, arXiv:2408.15403。核对 Theorem 2.5.1；Definition 6.0.1、Theorem 6.0.2 和固定偏移 Remark 6.0.12；数域版本 Remark 8.2.42（印刷页143）。相应 PDF 页已渲染核对公式。并未宣称逐式审读全部218页。
https://arxiv.org/pdf/2408.15403

[S2] 同作者，*Arithmetic holonomy bounds and effective Diophantine approximation*, arXiv:2510.04156v1。核对 §2，特别是 Theorems 2.1、2.6 和其独立性、分母类型、各处映射条件。
https://arxiv.org/html/2510.04156v1

[S3] NIST DLMF，§18.5.7 的 Jacobi 有限展开，§18.12.11 的 Legendre 母函数，§18.15(iii) 的内部渐近。本文的正性、矩极限及外部指数也给出了自己的积分证明。
https://dlmf.nist.gov/18.5
https://dlmf.nist.gov/18.12
https://dlmf.nist.gov/18.15

[S4] Stavros Garoufalidis, Peter Scholze, Campbell Wheeler, Don Zagier, *The Habiro ring of a number field*, arXiv:2412.04241v2。核对 Theorem 2、其后根单位表示的自由生成段落、Proposition 1.5、相关局部模块与 Chern class 说明。模块自由性结论使用其规定的系数环、坏素数和表示假设。
https://arxiv.org/html/2412.04241v2

[S5] Fang–Chen, *Bloch-regulator Principal Parts of Cyclotomic Iwasawa Pseudomeasures*, arXiv:2608.29587v1。核对 Theorem 1.1、Corollary 1.2、§5.3 与 Appendix A 的 Mellin 公式及相关假设。预印本结论按作者陈述引用，未独立审稿全文。
https://arxiv.org/html/2608.29587v1
