# Lobachevsky：符号正则化、Pascal–Borchardt 审计与二维 Mellin 构造

日期：2026-09-30。读取基线：`proffitteoy/Lobachevsky`，`f69af396ea53c66467f48f1902ad3dbff0cf91de`（#025）。

## 0. 结论与证据边界

本轮实际执行了上一轮提出的符号正则化、Pascal–Borchardt、二维 Mellin、最大子式/Plücker 备用线，并进一步执行了二维周期无关块的归一化实验和多项式矩表示核验。

获得的主要内容是：

- 在一般固定偶分母上给出正则化后的确定性主行列式；在 $M=8,10,12$ 上给出原数域内、次数至多二的整系数正则化，无须加入符号变化点。
- 严格核实 Pascal 变换和角元素仿射分解；指出其保持真实分母不变，且混合核不能直接套成一个 Borchardt 行列式。
- 构造真正的二维 Mellin 子族，使全部新增的 weight-one 周期严格相消。其矩阵大小是 $(n+1)^2$，唯一目标周期的系数矩阵秩为 $2n+1$。
- 给出整可逆的“边界/内部”分块、全部嵌入的同对象有理上界、三次尺度的明确算术门槛，以及包含全部新分母成本的 Schur 型归一化证书。

**没有得到主猜想的证明，也没有得到原 Rodrigues BLOCKER 的证明。** 新构造自己的无限阶算术预算仍未闭合。以下全阶命题附有推导；有限精确验证和高精度诊断分别标明。这里不主张一般矩阵恒等式、正交多项式方法或 Mellin 思想的文献首创性。没有修改远端仓库、主稿或用户笔记。

## 1. 冻结记号

固定偶数 $M\ge4$，令 $h=M/2$、$r=\varphi(M)/2$、$K=\mathbb Q(\zeta_M+\zeta_M^{-1})$，采用仓库指定的实嵌入。固定不随逼近阶数变化的 $0\ne q\in\mathbb Z^{I_M}$，并记

$$
\begin{aligned}
I_M&=\{a:0<a<h,\ (a,M)=1\},\\
u_k&=\frac{\zeta_M^k-\zeta_M^{-k}}{\zeta_M-\zeta_M^{-1}},\qquad
U_q(k)=\sum_{a\in I_M}q_a u_{ak},\\
\xi_q&=\sum_{k\ge1}\frac{U_q(k)}{k^2},\qquad Q=\sum_a|q_a|,\\
P_q(t)&=\sum_{v=1}^{h-1}U_q(v)t^{v-1},\qquad
G_q(t)=\frac{P_q(t)}{1+t^h}=\sum_{k\ge1}U_q(k)t^{k-1}.
\end{aligned}
$$

有 $U_q(k+h)=-U_q(k)$，且 $U_q(k)$ 为圆分整数。对每个 $K$ 的实嵌入，$|\sigma U_q(k)|\le hQ$。下文使用统一质量上界 $C=MQ$。

仓库的有限代数序列及递推为

$$
\begin{aligned}
v_0^0&=0, &v_{n+1}^0+v_n^0&=R_q(n), &
R_q(n)&=\sum_{v=1}^{h-1}\frac{U_q(v)}{(v+hn)^2},\\
v_n^0&=(-1)^{n+1}\sum_{k=1}^{hn}\frac{U_q(k)}{k^2}.
\end{aligned}
$$

对应真尾项 $V_n$ 的矩密度是

$$
w_q(x)=\frac{-\log x}{h^2(1+x)}\sum_{v=1}^{h-1}U_q(v)x^{v/h-1},\qquad
V_n=\int_0^1x^n w_q(x)\,dx.
$$

每个嵌入都应重新定义 $\xi_\sigma=\sum_k\sigma U_q(k)/k^2$；不能把它写成对未知超越数施加域自同构。始终有

$$
\sigma v_n^0=\int_0^1x^n w_q^\sigma(x)\,dx-(-1)^n\xi_\sigma.
$$

仅在假设 $\xi_q=0$ 的指定嵌入中，最后一项消失。[R1–R3]

## 2. 符号正则化：全阶主行列式，以及避免扩域的二次域版本

### 2.1 一般有限扩域版本

仓库将 $P_q$ 写成 $X=t+t^{-1}>2$ 上的部分分式，得到次数至多 $r-1$ 的非零分子。因此 $w_q$ 至多有 $r-1$ 次符号变化。[R2]

设这些变化点为 $\alpha_1,\ldots,\alpha_s\in(0,1)$。它们是代数数：相应 $t=x^{1/h}$ 是 $P_q$ 的根。取固定数域 $L=K(\alpha_1,\ldots,\alpha_s)$，并取

$$
Z_q(x)=\varepsilon\prod_{j=1}^s(x-\alpha_j)
$$

使 $Z_qw_q\ge0$。乘以一个固定正整数后，可要求 $Z_q\in\mathcal O_L[x]$。取

$$
p_0(x)=x^2(1-x)^2(1-2x)^2,\qquad F_m(x)=Z_q(x)p_0(x)^m.
$$

**命题 2.1。** 在 $\xi_q=0$ 的假设下，对每个 $B\ge1$、$m,n_0\ge0$，

$$
\det\left[(F_m(E)v^0)_{n_0+i+j}\right]_{0\le i,j<B}>0.
$$

**证明。** 该矩阵是非负测度 $x^{n_0}F_m(x)w_q(x)dx$ 对单项式的 Gram 矩阵。密度在某个开区间严格为正。非零多项式不可能在该开区间恒为零，所以每个非零向量对应的二次型严格为正。证毕。

这给出固定主行列式，无须逐阶挑选非零子式。有限域 $L$ 与 $Z_q$ 都在固定 $M,q$ 后确定；其系数清分母成本相对于矩阵维数是线性的。不过范数的嵌入总数变为 $d=[L:\mathbb Q]$，而且换核后的真实分母约消可能改变。不能由“$Z_q$ 次数固定”推断真实分母的主项自动不变。

### 2.2 $r=2$ 时，不需要扩域

这涵盖偶分母 $M=8,10,12$。令 $c_a=2\cos(2\pi a/M)$，写

$$
\frac{tP_q(t)}{1+t^h}=\frac{A X-B}{(X-c_{a_1})(X-c_{a_2})},\qquad X=t+t^{-1}>2,
$$

其中 $A,B\in\mathcal O_K$。具体地，若 $b_j=q_{a_j}u_{a_j}$，则 $A=b_1+b_2$、$B=b_1c_{a_2}+b_2c_{a_1}$。

若 $A=0$，取常数 $Z_q=\operatorname{sgn}(-B)$。若 $A\ne0$ 且 $B/A\le2$，取 $Z_q=\operatorname{sgn}(A)$。这些情况的密度不变号。

现在设 $c=B/A>2$。定义

$$
S_0=2,\qquad S_1=B,\qquad S_j=BS_{j-1}-A^2S_{j-2}.
$$

若 $D_j(X)$ 满足 $D_0=2,D_1=X,D_j=XD_{j-1}-D_{j-2}$，则 $S_h=A^hD_h(B/A)$。取

$$
Z_q(x)=\epsilon\left[A^h(x^2+1)-S_hx\right],\qquad
\epsilon=\begin{cases}\operatorname{sgn}(A),&h\in2\mathbb Z,\\1,&h\in2\mathbb Z+1.\end{cases}
$$

这里的分情况说明也可直接读作：偶数 $h$ 时乘以 $A$ 在指定嵌入中的符号，奇数 $h$ 时不额外乘符号。所有系数都在 $\mathcal O_K$，次数为二；可再除去系数坐标的正整数公共因子。

**证明符号匹配。** 对 $x=t^h$，有 $D_h(t+t^{-1})=x+x^{-1}$。而 $D_h$ 在 $(2,\infty)$ 严格递增，因为 $D_h(2\cosh u)=2\cosh(hu)$。因此

$$
\operatorname{sgn}\left[x^2-D_h(c)x+1\right]
=\operatorname{sgn}(X-c).
$$

所选 $\epsilon A^h$ 的符号等于 $A$ 的符号，所以 $Z_q(t^h)$ 与 $AX-B$ 同号，也与 $G_q(t)$ 同号。这证明正则化有效。

例如对 $q=(1,-2)$，有

$$
\begin{aligned}
M=8:&\quad Z_q(x)=-x^2+254x-1,\\
M=12:&\quad Z_q(x)=-x^2+15550x-1.
\end{aligned}
$$

在 $M=10$、$\phi=(1+\sqrt5)/2$ 时，代码约去整数公共因子后得到

$$
Z_q(x)=(1-2\phi)(1+x^2)+(26+48\phi)x.
$$

这三个例子的原密度均发生一次符号变化。程序还对三个模数、$-5\le q_1,q_2\le5$ 的 360 个非零方向执行了 6,840 项精确符号检查；其中 74 个方向进入变号分支。有限检查不替代上述单调性证明。

## 3. Pascal–Borchardt：哪些成立，哪些不能直接推出

### 3.1 整可逆变换与角元素仿射分解

令 $a_n=(F(E)v^0)_n$，$H_{ij}=a_{n_0+i+j}$，并令 $C_B=(\binom ij)$ 为下三角 Pascal 矩阵。由 Vandermonde 卷积，

$$
(C_BH C_B^{\mathsf T})_{ij}=(1+E)^{i+j}F(E)v^0_{n_0}.
$$

若 $i+j\ge1$，递推给出

$$
(C_BH C_B^{\mathsf T})_{ij}=F(E)(1+E)^{i+j-1}R_q(n_0).
$$

所以只有左上角仍显式保留 $F(E)v^0_{n_0}$。写变换后的矩阵为

$$
\begin{pmatrix}a_*&b^{\mathsf T}\\b&K_B\end{pmatrix},
$$

则无需假设 $K_B$ 可逆便有

$$
\Gamma_B=a_*\det K_B-b^{\mathsf T}\operatorname{adj}(K_B)b.
$$

另一方面，$\det C_B=1$，因此

$$
\Gamma_B=\det H=\det(C_BHC_B^{\mathsf T}),\qquad
\mathfrak d(\det H)=\mathfrak d(\det(C_BHC_B^{\mathsf T})).
$$

最后一句意为：相等的代数数当然有相等的真实分母理想。换基可能改善逐行清分母的上界，但不能把同一代数数的真实分母变小。Brown 的 §8.1 脚注也提到了 Hankel 行列式的二项式变换不变性。[B]

### 3.2 Borchardt 必须逐展开项使用

对一个真正的 Cauchy 矩阵 $C_{ij}=1/(X_i+Y_j)$，Borchardt 恒等式是

$$
\det(C_{ij}^2)=\det(C_{ij})\operatorname{per}(C_{ij}).
$$

其中 Cauchy 行列式含 Vandermonde 因子，permanent 仍有自身的分母。核验来源为 Krattenthaler 第 29 页式 (3.9)。[K]

但当前 $R_q$-块的元素是多个平方倒数的和，滤波后还有移位和。必须对每一列选择余类与移位，先用行列式多线性展开，再对各个 Cauchy 项使用恒等式。行侧可以保留部分共同结构；列侧 Vandermonde 与 permanent 都随所选移位变化。尚不能把它们直接替换成整个滤波行列式的一个统一分子公式。

一个明确的错误接法反例是

$$
D_{ij}=\sum_{v=1}^2\frac1{4(i+j)+v},\qquad
S_{ij}=\sum_{v=1}^2\frac1{(4(i+j)+v)^2},\quad i,j=0,1.
$$

精确计算给出 $\det S=2363/101250$，而 $\det D\operatorname{per}D=8323/101250$，两者不同。

本轮对实际圆分系数的 $R_q$-块执行了 266 个 primitive Cauchy 项的精确核验，合并后也逐项恢复原混合行列式。这确认合法展开成立，没有建立完整分母的无限阶低增长结论。

### 3.3 不应把所有原子直接杀掉

若将整个辅助序列乘以 $1+E$，它就变为 $R_q$。此时各嵌入的周期项全部消失，而且这一步不需要 $\xi_q=0$。如果一个随后构造的非零代数数及其全部小量估计也都不再使用关系假设，则整数范数不等式会无条件阻止净证书小于一。需要保留能区分“关系成立/不成立”的结构。

## 4. 二维 Mellin：严格消去新增的对数周期

Brown 的多参数 Mellin 框架建议从一族积分构造 Gram 矩阵，再联合研究行列式的解析大小与分母。其现成有理无理性判据不能直接充当本问题的数域下降定理；下面从周期恒等式和数域范数重新建立接法。[B]

### 4.1 Mellin 矩与相位匹配

定义 $a,b\ge0$ 的二维矩

$$
I_{a,b}(q)=\int_{[0,1]^2}x^ay^bG_q(xy)\,dxdy
=\sum_{k\ge1}\frac{U_q(k)}{(k+a)(k+b)}.
$$

绝对收敛保证逐项积分。特别 $I_{0,0}=\xi_q$。记 $S_j(N)=\sum_{k=1}^N U_q(k)/k^j$，并令 $\eta_q=\sum_{k\ge1}U_q(k)/k$。后一个级数由反周期性和 Dirichlet 判别法收敛。

**命题 4.1（相位匹配）。** 若 $a=hA,b=hB$ 且 $A\equiv B\pmod2$，令 $\varepsilon=(-1)^A$，则

$$
\begin{aligned}
I_{a,a}&=\varepsilon(\xi_q-S_2(a)),\\
I_{a,b}&=\varepsilon\frac{S_1(b)-S_1(a)}{b-a},\qquad a\ne b.
\end{aligned}
$$

**证明。** 换指标给出 $\sum_k U_q(k)/(k+a)=\varepsilon(\eta_q-S_1(a))$。对不同 $a,b$ 使用部分分式；因为两个相位相同，$\eta_q$ 的系数严格抵消。平方分母的情形直接换指标得到第一式。证毕。

因此无需调用 weight-one 周期的任何线性无关性，也无需把新的对数常数加入目标周期空间。选择 $M$ 的整数倍移位即可留下二维自由度。

### 4.2 加入正则化与滤波

固定 $F_m(z)=Z_q(z)p_0(z)^m=\sum_\ell f_\ell z^\ell$，令

$$
\mathcal I_{A,B}^{(m)}=
\int_{[0,1]^2}x^{MA}y^{MB}F_m((xy)^h)G_q(xy)\,dxdy.
$$

展开 $F_m$ 后，每项是 $I_{MA+h\ell,MB+h\ell}$，满足命题 4.1。于是

$$
\mathcal I_{A,B}^{(m)}=F_m(-1)\xi_q\,\delta_{A,B}+c_{A,B}^{(m)},\qquad c_{A,B}^{(m)}\in L.
$$

所有 $c_{A,B}^{(m)}$ 都通过有限和精确计算。这里 $\delta_{A,B}$ 表示两下标相等时为一，否则为零。若 $M=8,10,12$ 使用 §2.2 的正则化，则 $L=K$。

## 5. 二维 Gram 矩阵的低秩周期块

令 $\mathcal J_n=\{(i,j):0\le i,j\le n\}$、$N_n=(n+1)^2$。定义常数项矩阵

$$
A^0_{n,m}=\left[c_{i+k,j+l}^{(m)}\right]_{(i,j),(k,l)\in\mathcal J_n},\qquad
\Gamma_{n,m}=\det A^0_{n,m}.
$$

### 5.1 在关系假设下非零

在 $\xi_q=0$ 的指定嵌入中，$A^0_{n,m}$ 是单项式 $x^{Mi}y^{Mj}$ 关于测度

$$
F_m((xy)^h)G_q(xy)\,dxdy
$$

的 Gram 矩阵。按正则化的选择，该密度非负，且在二维开集上严格为正。非零二元多项式不可能在开集上恒为零，故该矩阵正定，$\Gamma_{n,m}>0$。

这使用指定关系，但不将该关系传播到其他嵌入。

### 5.2 周期系数矩阵的秩恰为 $2n+1$

定义

$$
\mathcal R_{(i,j),(k,l)}=\delta_{i+k,j+l}.
$$

按差值 $d=i-j\in\{-n,\ldots,n\}$ 分类，令 $E_{(i,j),d}=\delta_{i-j,d}$，令 $J_{d,e}=\delta_{d,-e}$。则 $\mathcal R=EJE^{\mathsf T}$。矩阵 $E$ 列满秩，$E^{\mathsf T}E$ 为对角矩阵，其对角元是 $n+1-|d|>0$；$J$ 可逆。因此

$$
\operatorname{rank}\mathcal R=2n+1.
$$

每个嵌入 $\tau:L\hookrightarrow\mathbb C$ 中，都有同一个有限代数矩阵的表示

$$
\tau A^0_{n,m}=A^{\mathrm{cont}}_{\tau,n,m}
-\tau F_m(-1)\xi_{\tau|K}\mathcal R.
$$

周期误差只占 $O(n)$ 的秩，而矩阵维数为 $O(n^2)$。

### 5.3 整可逆的边界/内部基

置 $X=x^M,Y=y^M$。在 $\operatorname{span}\{X^iY^j:0\le i,j\le n\}$ 中取基

$$
1,X,\ldots,X^n,Y,\ldots,Y^n;
\qquad (XY-1)X^iY^j\ (0\le i,j<n).
$$

它与单项式基整可逆等价。证明可用递推 $X^iY^j=X^{i-1}Y^{j-1}+(XY-1)X^{i-1}Y^{j-1}$，逐条对角线下降，所有系数均为整数。

周期双线性型等于将 $Y$ 替换为 $X^{-1}$ 后取常数项。因此任何含因子 $XY-1$ 的基向量与全部向量的周期配对都是零。变换后只有左上角 $2n+1$ 阶块含目标周期，其他块均为有限代数和。

记右下角 $n^2$ 阶周期无关块的行列式为 $\Delta_{n,m}$。它等于独立多项式 $(XY-1)X^iY^j$ 关于上述非负测度的 Gram 行列式，**不需要 $\xi_q=0$ 就有 $\Delta_{n,m}>0$**。因此可以定义 $\Gamma_{n,m}/\Delta_{n,m}$，但必须计算归一化带来的全部新素因子，不能只删除一个分母项。

将完整矩阵视为形式变量 $z$ 的矩阵 $A^0+zF_m(-1)\mathcal R$，其行列式关于 $z$ 的次数至多 $2n+1$。六组精确插值检查在 $n=1,2$ 分别得到次数 3、5，与该上界一致；一般次数上界来自秩论证。

### 5.4 周期无关块可以先消去积分核的分母

这个分块还给出比“有限部分和”更直接的表达式。令 $t=xy$，则 $XY-1=t^M-1=t^{2h}-1$。有精确多项式恒等式

$$
\frac{t^{2h}-1}{1+t^h}=t^h-1,\qquad
\frac{(t^{2h}-1)^2}{1+t^h}=(t^h-1)^2(t^h+1).
$$

所以边界/内部交叉块的权重为 $F_m(t^h)P_q(t)(t^h-1)$；内部块的权重为

$$
W_{q,m}(t)=F_m(t^h)P_q(t)(t^h-1)^2(t^h+1)\in\mathcal O_L[t].
$$

这些块可以在积分之前就消掉原来的 $1+t^h$。若 $W_{q,m}(t)=\sum_s g_s t^s$，内部矩阵的元素成为

$$
(D_{n,m})_{(i,j),(k,l)}
=\sum_s\frac{g_s}{[M(i+k)+s+1][M(j+l)+s+1]},\qquad 0\le i,j,k,l<n.
$$

等价地，$D_{n,m}=\sum_s g_s C_s\otimes C_s$，其中 $(C_s)_{ik}=1/[M(i+k)+s+1]$ 是真正的 Cauchy 矩阵。这是有限个 Cauchy 张量块的精确表示，不再需要长尾项或对数周期。

本轮新增验证器对 15 组配置核对了交叉块和内部块的 672 个元素，全部与原有限和经过整换基得到的矩阵相同。混合张量块行列式的分母仍然不能直接等于逐个 Cauchy 行列式分母的乘积；其多线性展开及各项间约消有待进一步控制。

## 6. 同一代数数的全部嵌入上界

本节给出可直接以有理数实现的证书，而非仅给渐近口号。设 $Z_*>0$ 同时满足 $\sup_{[0,1]}|\tau Z_q|\le Z_*$、$|\tau Z_q(-1)|\le Z_*$，对所有 $\tau$ 成立。固定 $M,q$ 后，$Z_*$ 是常数。

对测试的二次域，程序使用幂基系数绝对值和以及 $|\tau(\zeta+\zeta^{-1})|\le2$ 给出一个有理 $Z_*$。有 $\sup p_0=1/108$、$p_0(-1)=36$，故总变差不超过 $CZ_*108^{-m}$。

令 $T_i$ 为 Chebyshev 多项式。使用首一基 $c_0(z)=1$、$c_i(z)=2^{1-2i}T_i(2z-1)$，将二维单项式基变成 $c_i(X)c_j(Y)$，再除以上确界因子。行列式产生的精确公共因子是

$$
2^{-4n^2(n+1)}.
$$

归一化后的函数为 $T_i(2X-1)T_j(2Y-1)$，在正方形上的模不超过一。令 $a_0=1,a_1=3,a_{k+1}=6a_k-a_{k-1}$；其系数绝对值和至多 $a_n^2$，相应周期双线性型的矩阵元素模至多 $a_n^4$。

写

$$
\begin{aligned}
N&=(n+1)^2,\quad k_n=2n+1,\quad H_n=\lceil\sqrt{N^N}\rceil,\\
c&=CZ_*108^{-m},\qquad e=CZ_*36^m a_n^4,\\
B_{n,m}&=2^{-4n^2(n+1)}H_n c^N,\\
C_{n,m}&=2^{-4n^2(n+1)}H_n
\sum_{j=0}^{k_n}\binom Nj c^{N-j}e^j.
\end{aligned}
$$

在指定关系嵌入中，$|\Gamma_{n,m}|\le B_{n,m}$。其他嵌入中，$|\tau\Gamma_{n,m}|\le C_{n,m}$。

**证明。** 归一化连续矩阵每个元素的模不超过 $c$，周期残差矩阵每个元素模不超过 $e$，且残差秩至多 $k_n$。按列展开行列式，选取多于 $k_n$ 个残差列的项为零。选取 $j$ 个残差列的每一项由 Hadamard 不等式界为 $N^{N/2}c^{N-j}e^j$，共有 $\binom Nj$ 种选择。乘回公共因子即可。所有比较都可使用有理数完成。

取固定 $\kappa\ge0$、$m_n=\lfloor\kappa n\rfloor$，得到

$$
\begin{aligned}
\log B_{n,m_n}&=-(\log16+\kappa\log108)n^3+O_{M,q,L,\kappa}(n^2\log n),\\
\log C_{n,m_n}&=-(\log16+\kappa\log108)n^3+O_{M,q,L,\kappa}(n^2\log n).
\end{aligned}
$$

第二式中，最多 $2n+1$ 次的残差代价只贡献低阶项；没有把其他嵌入的周期设为零。这里的等式描述显式上界本身的对数渐近，不宣称真实行列式具有该渐近。

## 7. 完整算术门槛与 Schur 型归一化

### 7.1 未归一化行列式

记 $d=[L:\mathbb Q]$，$\mathfrak d_L$ 为真实分母理想。在关系假设下，$\Gamma\ne0$，故

$$
1\le N\mathfrak d_L(\Gamma)\,|N_{L/\mathbb Q}\Gamma|
\le N\mathfrak d_L(\Gamma)B_{n,m}C_{n,m}^{d-1}.
$$

一个明确的、仍待证明的充分条件是：对每个固定可能关系方向，在同一无限子列上

$$
\limsup_j\frac{\log N\mathfrak d_L(\Gamma_{n_j,m_{n_j}})}{n_j^3}
<d(\log16+\kappa\log108).
$$

这是新二维族的门槛，不能替换原 Rodrigues BLOCKER 的分母或误差。

### 7.2 归一化必须包括所有逆矩阵成本

设 $\Delta=\Delta_{n,m}\ne0$ 为 §5.3 的周期无关块行列式，令 $\beta=\Gamma/\Delta$。则

$$
1\le N\mathfrak d_L(\beta)|N\beta|
\le \frac{N\mathfrak d_L(\beta)}{|N\Delta|}B_{n,m}C_{n,m}^{d-1}.
$$

这里精确使用完整 $N\Delta$，且重新计算 $\beta$ 的真实分母理想。$\Delta$ 的分子可能引入原积分分母范围之外的新素数；程序没有漏掉这些成本。

因此，可以进一步把算术目标写为

$$
\boxed{
\limsup_j\frac1{n_j^3}\log\left(
\frac{N\mathfrak d_L(\Gamma_{n_j,m_{n_j}}/\Delta_{n_j,m_{n_j}})}{|N\Delta_{n_j,m_{n_j}}|}
\right)
<d(\log16+\kappa\log108).
}
$$

更精确的目标是对应有理净证书沿同一子列趋零。上述不等式是充分条件。归一化的证书也没有得到无限阶证明。

### 7.3 归一化的有限收益究竟来自哪里

在某个素理想处令 $g=v_{\mathfrak p}(\Gamma)$、$a=v_{\mathfrak p}(\Delta)$。相对于未归一化证书，局部比值的指数是

$$
\max(-a,-g)-\max(0,-g).
$$

当 $g<0$ 时该数非负：归一化不会在原来确有极点的那个素理想处免费制造收益。收益可能来自 $\Gamma,\Delta$ 共同的正赋值，也就是识别并提取已知的整数因子。这与“把所有分母自然约掉”是不同的机制。

例如，固定 $q=(1,-2),n=4,m=0$，程序得到精确证书比值：$M=8$ 时为 $2^{-644}$，$M=10$ 时为 $5^{-290}$，$M=12$ 时为一。这些是有限阶的精确因子，不是一般 $n$ 的赋值公式。

### 7.4 常规 LCM 上界仍不够

将固定 $Z_q$ 清成整系数后，令 $s=\deg Z_q$。当前有限和只出现不超过

$$
T=2Mn+h(s+6m)
$$

的分母指标。平方分母与不同移位之差都包含在 $\operatorname{lcm}(1,\ldots,T)^2$ 中。因此

$$
\log N\mathfrak d_L(\Gamma_{n,m})
\le2d(n+1)^2\log\operatorname{lcm}(1,\ldots,T).
$$

由素数定理和 $\log\operatorname{lcm}(1,\ldots,T)=\sum_{p^a\le T}\log p$，后者是 $T+o(T)$。[P] 当 $m=\lfloor\kappa n\rfloor$ 时，这个粗预算的三次系数为 $d(4M+6M\kappa)$，高于解析收益 $d(\log16+\kappa\log108)$。

所以这一常规上界不能完成证明。正的上界系数不证明真实净量必定增长，也不否定其他更精细的无限子列估计；它明确显示还需要超越逐项 LCM 的矩阵级算术信息。

## 8. 实验设计、结果与限制

### 8.1 精确算术实现

环境：Python 3.13.5、SymPy 1.14.0、mpmath 1.3.0。对 $M=8,10,12$，分别使用整基 $1,\sqrt2$、$1,(1+\sqrt5)/2$、$1,\sqrt3$。

对非零代数数 $b=\gamma/D$，使用整基上乘以 $\gamma$ 的整数矩阵 $A_\gamma$ 及 Smith 不变量 $s_i$，计算

$$
N\mathfrak d(b)=\frac{D^r}{\prod_i\gcd(D,s_i)},\qquad
Nb=\frac{\det A_\gamma}{D^r}.
$$

每个被测对象都核验 $N\mathfrak d(b)|Nb|$ 是正整数。所有过阈值判断均使用有理数，浮点对数只用于显示。归一化族的分母包含全部新素因子；没有把标量公分母直接冒充真实分母理想。

### 8.2 主要范围

| 项目 | 精确范围或数量 | 结果 |
|---|---:|---|
| 原子/Hankel/Pascal 三种模式 | 108 组；三个模数、三个方向、$2\le B\le5$ | 净证书小于一：0 |
| Pascal 元素恒等式 | 1,458 项 | 全部相等 |
| 最大子式备用线 | 18 组矩形矩阵、72 个非零最大子式 | 含行集解析成本的最佳子式未优于主子式 |
| 最大子式平方和 | 18 组 | 净证书小于一：0 |
| primitive Borchardt 展开项 | 266 项 | 全部精确匹配，且合并恢复混合核 |
| 二维 Mellin 基础测试 | 36 组；$n=1,2$、$m=0,n$ | 净证书小于一：0 |
| 二维较大矩阵 | 9 组；$n=3,4$，最大 $25\times25$ | 净证书小于一：0 |
| 周期无关块归一化 | 上述 45 组 | 32 组证书改善；小于一：0 |
| 多项式化的交叉/内部块 | 15 组、672 个矩阵元素 | 全部与整换基后的原矩阵相等 |
| 符号正则化 | 360 个方向、6,840 个精确有理点符号检查 | 全部通过 |
| 二维周期多项式次数 | 六组 $4\times4$ 或 $9\times9$ 矩阵 | 次数恰为 3 或 5 |

这给出 216 个按构造配置计数的主要净证书：108 个 Hankel、18 个平方和、45 个 Mellin、45 个归一化。配置不代表互不相同的代数数，也不代表彼此独立的统计样本。均未通过小于一的阈值。

测试方向 $q=(1,0),(1,-1),(1,-2)$ 都是实验输入，不能当作已知真实关系。较大二维矩阵仅测试 $q=(1,-2)$。一般高次实圆分域的 Mellin/低秩论证见正文，但本轮未实现一般扩域 $L$ 的整环数值计算。

### 8.3 换基与真实分母必须分开

108 组 Pascal 测试中，逐行 LCM/逐列坐标 GCD 的整化缩放成本有 65 组改善、5 组变差、38 组相同；行列式及其真实分母始终相同。

36 组二维基础测试中，边界/内部整基给 28 组较好的该类缩放成本，1 组较差，7 组相同。这同样是证书的变化，不是相同代数数本身的分母变化。该项实现与 Brown §7.4 的行列清分母思想对应；这里没有假设这种缩放已达到最优。[B]

### 8.4 代表性净量

固定 $q=(1,-2)$、二维 $n=4,m=0$：

| $M$ | $\log N\mathfrak d(\Gamma)$ | 未归一化净证书的对数 | 归一化后的对数 |
|---:|---:|---:|---:|
| 8 | 5001.596542 | 5318.028045 | 4871.641261 |
| 10 | 6455.811983 | 6750.281888 | 6283.544893 |
| 12 | 8106.846192 | 8648.889304 | 8648.889304 |

成功需净量本身小于一，即表中对数为负。当前差距仍很大。改善因子不应被表述成已经接近证明。

### 8.5 独立解析诊断

使用 130 位精度执行 72 次一维积分交叉检查。二维矩在 $t=xy$ 下化为

$$
\int_0^1G_q(t)F_m(t^h)\frac{t^a-t^b}{b-a}\,dt\quad(a\ne b),
$$

对角情形使用 $-t^a\log t$。积分与有限代数公式加目标周期项相符；目标周期另以周期系数的 trigamma 展开计算。

另做了 24 组行列式诊断，区分真实连续矩阵与假设零周期时使用的常数项矩阵。检查了指定嵌入中真实正 Gram 行列式的正性，以及纯连续/带低秩残差的两个解析上界。高精度结果只作诊断，严格上界与非零性来自正文证明。

## 9. 现在更值得继续的对象

下一步可以固定二维边界分块族，而不继续混用不同族的误差与分母。最直接的任务是证明 §7.2 中

$$
\log\left(N\mathfrak d_L(\Gamma/\Delta)/|N\Delta|\right)
$$

的无限阶上界，或对失败的一类参数给出足够强的下界。需要同时追踪：周期无关块分子的可识别整因子、归一化新引入的素数、所有移动素数区间及其幂次，以及对应的同一无限子列。

二次域有限结果中的 $2$、$5$ 处整因子提供了一个具体算术入口，但还没有一般赋值公式。§5.4 的多项式权重和 Cauchy 张量和给出了周期无关块的显式对象，可用于独立追踪这些整因子。Pascal 与 Borchardt 可继续用于拆解局部矩阵；它们目前承担分析工具的角色，不能被当成已经找到全局分母公式。最大子式路线在本轮含全部解析行集成本的比较中没有优势，保留为备用。

主猜想、原 Rodrigues 构造及本轮二维替代族的证明状态应分别维护。新增的全阶结构引理，不等于已经跨过任何一个族的无限阶算术门槛。

## 10. 来源、阅读范围与复算入口

[R1] 仓库 `proof/BLOCKER.md`，固定版本 #025。核验原命题的量词、固定方向、完整分母与同子列要求：
https://github.com/proffitteoy/Lobachevsky/blob/f69af396ea53c66467f48f1902ad3dbff0cf91de/proof/BLOCKER.md

[R2] 仓库 `experiments/results/2026-09-28-all-routes/REPORT_ZH.md`，尤其 §§3–7。核验组合尾项、符号变化、秩一原子与整数核定义。没有将复算视为对历史论文全部推导的独立审定：
https://github.com/proffitteoy/Lobachevsky/blob/f69af396ea53c66467f48f1902ad3dbff0cf91de/experiments/results/2026-09-28-all-routes/REPORT_ZH.md

[R3] 仓库 `research/status.md`，当前读取仍以 #025 为基线，原 BLOCKER 保留未证状态：
https://github.com/proffitteoy/Lobachevsky/blob/f69af396ea53c66467f48f1902ad3dbff0cf91de/research/status.md

[B] Francis Brown, *Mellin transforms, transfinite diameter and rational approximations of integrals*, arXiv:2604.20741v1。核验 §§1、7.3–7.5、8.1；PDF 第 22、23 页亦作图像核对。使用其矩阵/Mellin与分母组织思想，未把其有理无理性结论直接用于指定实周期的数域下降：
https://arxiv.org/html/2604.20741v1

[K] Christian Krattenthaler, *Advanced Determinant Calculus*, arXiv:math/9902004v3，第 29 页式 (3.9)。已查看公式所在 PDF 页图，核实 permanent 因子和适用的 Cauchy 结构：
https://arxiv.org/pdf/math/9902004

[P] NIST DLMF §27.12，素数定理。本报告仅用其标准素数渐近，结合明确的素数幂和得到 LCM 渐近，不使用页面的其他当前记录：
https://dlmf.nist.gov/27.12

复算命令与文件说明见 `README.md`。本包不含外部论文 PDF，不需要访问私有仓库即可运行验证器。
