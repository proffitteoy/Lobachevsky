# 固定域 Sobolev 辅助数：终点闭式与两类加性端点校正

日期：2026-10-18。承接 `notes-arithmetic.md` 的同一个辅助数、同一个有理投影和同一个固定域。本文给出终点常数的闭式，以及允许消去半整数端点项的新增加性身份。本文没有证明指数误差率。

## 1. 终点常数的精确闭式

沿用

$$
\phi_a=2\pi a/N\in(0,\pi),\quad s=\sin(2\pi/N),\quad
R_q(x)=\frac1{2s}\sum_a\frac{q_a\sin\phi_a}{1-\cos\phi_a x},
\qquad
h_q(x)=\int_0^x\frac{R_q(t)}{\sqrt{1-t^2}}\,dt.
$$

则

$$
\boxed{
J_q:=h_q(1)=\frac{\pi}{2Ns}\sum_aq_a(N-2a).
}
\tag{1}
$$

**证明。** 对任意 $0<\phi<\pi$，先令 $t=\sin u$，再令 $z=\tan(u/2)$，得到

$$
\int_0^{\pi/2}\frac{du}{1-\cos\phi\sin u}
=2\int_0^1\frac{dz}{(z-\cos\phi)^2+\sin^2\phi}
=\frac{\pi-\phi}{\sin\phi}.
$$

最后一步中，$\arctan((1-\cos\phi)/\sin\phi)=\phi/2$，而
$\arctan(-\cot\phi)=\phi-\pi/2\in(-\pi/2,\pi/2)$，分支完全确定。代入 $R_q$ 即得 (1)。

记 $L_q=\sum_aq_a(N-2a)$。$J_q=0$ 与显式有理条件 $L_q=0$ 等价。**原周期关系 $\xi_q=0$ 尚未被证明能推出 $L_q=0$；闭式 (1) 本身只给新的可计算边界数据。**

## 2. 终点平方根项与其全部代数系数

沿用 $\omega=(1-x)^{-1/2}$、$P_q=h_q/[x\sqrt{1-x^2}]$，写

$$
f_q=P_q/\omega=\frac{h_q(x)}{x\sqrt{1+x}}.
$$

取 $y=\sqrt{1-x}$。在 $y=0$ 的一个邻域，

$$
h_q(1-y^2)
=J_q-2\int_0^y\frac{R_q(1-v^2)}{\sqrt{2-v^2}}\,dv.
$$

因此有收敛局部展开

$$
\boxed{
f_q(1-y^2)
=\frac{J_q}{(1-y^2)\sqrt{2-y^2}}
+\sum_{j\ge0}b_j(q)y^{2j+1},\qquad b_j(q)\in K.
}
\tag{2}
$$

每个 $b_j(q)$ 对 $q$ 为线性函数。它们由下列生成式直接给出：

$$
\sum_{j\ge0}b_j(q)y^{2j+1}
=-\frac1{(1-y^2)\sqrt{1-y^2/2}}
\int_0^y\frac{R_q(1-v^2)}{\sqrt{1-v^2/2}}\,dv.
\tag{3}
$$

公式 (3) 中所有非 $R_q$ 的 Taylor 系数都为有理数。这证明 $b_j(q)\in K$，无需扩张到 $K(\sqrt2)$。前两项为

$$
b_0(q)=-R_q(1),\qquad
b_1(q)=\frac{R_q'(1)-4R_q(1)}3.
\tag{4}
$$

特别地，

$$
f_q(x)=\frac{J_q}{x\sqrt{1+x}}
-R_q(1)\sqrt{1-x}
+\frac{R_q'(1)-4R_q(1)}3(1-x)^{3/2}
+O((1-x)^{5/2}).
$$

### 2.1 即使 $J_q=0$，平方根项仍非零

直接化简得

$$
R_q(1)=\frac1{2s}\sum_aq_a\cot(\pi a/N)\ne0
\qquad(q\in\mathbb Q^{I_N}\setminus\{0\}).
\tag{5}
$$

非零性使用已在项目中核验的余切有理无关性。故 $J_q=0$ 只消去 (2) 的偶解析部分，仍然保留非零平方根项；它不使原 $f_q$ 在 $x=1$ 解析。

若 $L_q\ne0$，则 $f_q(1)=J_q/\sqrt2$ 为非零代数倍的 $\pi$，由 $\pi$ 的超越性不属于 $K$。这时 $K$ 系数普通多项式甚至不能精确匹配这个终点常数。下节的半整数校正则对全部 $q$ 都合法，因为其系数完全属于 $K$。

## 3. 一般固定阶加性校正定理

设 $T_q,V_q\in K[x]$ 为任意固定次数的多项式，系数对 $q$ 线性，次数不随投影阶数 $n$ 改变。令原投影残差为 $r_n=1-\Pi_n1$，定义

$$
\boxed{
\widetilde\beta_{n;T,V}(q)
=\beta_n(q)+\int_0^1T_qr_n\omega\,dx
+\int_0^1V_qr_n\,dx\in K.
}
\tag{6}
$$

则保持同一个原周期的精确误差身份：

$$
\boxed{
\xi_q-\widetilde\beta_{n;T,V}(q)
=\int_0^1
\bigl(f_q-T_q-\sqrt{1-x}\,V_q\bigr)r_n\omega\,dx.
}
\tag{7}
$$

**代数实现。** 沿用 `notes-arithmetic.md` 的 $C_d,J_d,B_d,e$，令
$m_d(V)_j=\int_0^1V_q(x)x^jdx$（$0\le j\le d$）。由残差向量公式，

$$
\widetilde\beta_{n;T,V}
=\beta_n+
\left((C_dT_q)^T+
m_d(V)^TJ_d^{-1}C_d^T\right)B_d^{-1}e.
\tag{8}
$$

这仍只求逆原固定阶矩阵 $B_d$。新矩为普通多项式矩，除固定系数分母外只加入
$\operatorname{lcm}(1,\ldots,d+\deg V_q+1)$，故全部新素数依然包括在原 $B_d$ 的整数化行列式及显示的矩分母中。对固定 $T,V$，原完整清分母结论保留为 $\log a_{N,T,V,n}=O_{N,T,V}(n)$；没有声称原先未优化的显式常数逐字不变。

**极限和最终非零。** $\|r_n\|_\omega\to0$。$T_q\in L^2(\omega dx)$，且 $V_q/\omega\in L^2(\omega dx)$，所以两个修正都趋零。对所有实嵌入同样成立。因此全嵌入极限仍是原完整 regulator 矩阵；修正对 $q$ 的线性保证充分大 $n$ 的 $q\mapsto\widetilde\beta_{n;T,V}(q)$ 仍是有理线性同构。完整固定域、全嵌入有界性、最终非零性、线性指数清分母四项均保持。

## 4. 同时消去两个端点的有限阶项

固定 $M\ge0$，取

$$
V_{M,q}(x)=\sum_{j=0}^{M}b_j(q)(1-x)^j.
\tag{9}
$$

式 (7) 的新源因子在 $x=1$ 变为

$$
f_q-\sqrt{1-x}V_{M,q}
=\frac{J_q}{x\sqrt{1+x}}+O((1-x)^{M+3/2}).
\tag{10}
$$

这精确消掉前 $M+1$ 个半整数端点项。最简单的实际新辅助数为

$$
\widetilde\beta_{n;0,V_0}
=\beta_n-R_q(1)\int_0^1r_n(x)\,dx.
\tag{11}
$$

其符号由 $b_0=-R_q(1)$ 确定。它与原稿的零端点校正 $+R_q(0)\int r_n\omega$ 不同，二者可以在同一辅助数内相加。

固定 $L\ge1$。取 $T_{L,M,q}$ 为
$f_q-\sqrt{1-x}V_{M,q}$ 在 $x=0$ 的前 $L$ 项 Taylor 多项式。原稿已证明 $f_q$ 的零点 Taylor 系数属于 $K$，而 $\sqrt{1-x}V_{M,q}$ 也有 $K$ 系数 Taylor 展开，所以这个 $T$ 合法。于是式 (7) 的源因子在零端点为 $O(x^L)$，并在另一端只剩 (10) 的解析部分与高阶半整数尾。

### 4.1 终点剩余解析部分可在误差配对中免费减去有限阶多项式

这里的“免费”仅指它属于投影空间，误差配对严格为零，不涉及任何算术预算抵扣。固定 $K_0\ge0$，令
$F_q=f_q-T_{L,M,q}-\sqrt{1-x}V_{M,q}$。
当 $n\ge L+K_0+1$ 时，可以取 $g_q\in G_n$，使 $g_q=O(x^L)$，且其在 $x=1$ 的前 $K_0+1$ 项 Taylor 数据与
$J_q/[x\sqrt{1+x}]-T_{L,M,q}$ 相同。

证明：取 $g_q=\mathcal A[D x^L H_q]$，$\deg H_q\le K_0$。从 $H_q$ 的第 $j$ 个终点导数到 $g_q$ 的同阶导数，其三角系统的对角系数是 $(1+2j)D(1)\ne0$，因此可以逐阶求解。$H_q$ 允许有实系数，包括已知的 $J_q$；这不会进入代数辅助数，因为 $\int g_qr_n\omega=0$。

故同一个实际误差还可以写成 $\int(F_q-g_q)r_n\omega$，其两个端点满足

$$
F_q-g_q=O(x^L)\quad(x\to0),
$$

$$
F_q-g_q=O((1-x)^{K_0+1})+O((1-x)^{M+3/2})\quad(x\to1).
\tag{12}
$$

取 $K_0\ge M+1$，便可消掉比半整数尾更低的剩余解析项。这是固定次数、两端有限数据的精确消项事实。

## 5. 对第八线的实际意义与严格限制

1. (1) 把终点常数化为一个已知 $\pi$ 通道及有理方向 $L_q$。它没有给原关系额外零值，也没有将周期变成代数数。
2. (6)—(11) 提供了新的合法加性校正：普通多项式项作用于 $\omega dx$，半整数项在乘 $\omega$ 后成为普通多项式矩，因此仍位于原 $K$，并使用同一固定维逆矩阵。
3. (12) 允许在同一个真实误差内消去任意固定阶的两端数据，适合进一步研究有符号积分和正交展开系数。
4. 这些恒等式尚未给出实际误差的全阶渐近或指数上界。让 $L,M,K_0$ 随 $n$ 增长时，必须重新控制新多项式系数、整个区间上的误差、修正项极限以及完整分母常数，不能直接把固定阶定理外推。

本文使用原稿的 Sobolev 投影、完整 scalar 分母和全 regulator 非退化输入；新增部分是终点闭式的独立核验、代数半整数系数生成式、双类型加性校正以及保持投影误差的两端有限阶消项。一般 Milnor 猜想仍未证明。
