# 第 8 条组合路线的偶化 Chebyshev 频带：全阶构造、双端指数消去及明确分母

> 阅读维护：2026-10-20。来源：[逐字节原件](../notes-even-band.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。沿用固定版本 `c1415b65b05e3f5e670587fd0ad5226419b377ad` 的原体积源，以及本轮 `notes-arithmetic.md` 的精确配对身份。

这是一条实际可算的新组合，不依赖原正 Gram 矩阵。它把 λ 约束自动消去，使用整系数 Chebyshev 多项式，并把逆矩阵阶数从 degD+2 降为不同 c_a² 的个数加 1。它还具有对一般固定 N 的移动双端正指数逼近。本文没有声称其完整范数预算已经为负。

## 1. 偶化后的原周期身份

沿用 c_a=cos(2πa/N)、U_a=sin(2πa/N)/sin(2π/N)、

$$
R_q(x)=\frac12\sum_a\frac{q_aU_a}{1-c_ax},
\qquad h_q(x)=\int_0^x\frac{R_q(t)}{\sqrt{1-t^2}}dt,
\qquad \xi_q=\int_0^1\frac{h_q(x)}{x\sqrt{1-x^2}}dx.
$$


令 y=x²，取

$$
\mathcal C_N=\{c_a^2:c_a\ne0\},\qquad
E(y)=\prod_{u\in\mathcal C_N}(1-uy)\in\mathbb Q[y],
\qquad h=\deg E,
\quad \tau(y)=\{y(1-y)\}^{-1/2}.
$$


集合 \mathcal C_N 自动去掉重复取值。E 的每个根都严格大于 1，且都是单根。全部 c_a² 的不同取值在 Galois 作用下封闭，故 E 确实有理。多项式

$$
U_q^{\rm ev}(x)=E(x^2)R_q(x)\in K[x]
$$


成立，因为每个分母 1−c_ax 整除 1−c_a²x²。

置

$$
f_q^{\rm ev}(y)=\frac{h_q(\sqrt y)}{2\sqrt y},\qquad
\mathcal A_{\rm ev}[Q]=yQ-2y(1-y)Q'.
$$


直接换元和原分部积分身份给

$$
\xi_q=\int_0^1f_q^{\rm ev}(y)\tau(y)dy,
$$


$$
\int_0^1f_q^{\rm ev}(y)\mathcal A_{\rm ev}[E H](y)\tau(y)dy
=\int_0^1U_q^{\rm ev}(x)H(x^2)dx\in K
\tag{1}
$$


对任意 H∈K[y] 成立。π 出现在 arcsine 正交范数中，但不出现在右侧的代数计算里。

## 2. 完全代数的有限余维约束

有

$$
\mathcal A_{\rm ev}[y^j]=(2j+1)y^{j+1}-2jy^j.
$$


所以每个多项式 g 唯一分解为

$$
g=g(0)+\mathcal A_{\rm ev}[P],\qquad P=EH+S,\quad\deg S<h.
\tag{2}
$$


没有 λ 项。记 C_ev(g)=(g(0),S 的 h 个系数)，e=(1,0,…,0)^T。

令 t_m(y)=T_m(2y−1)∈Z[y]。构造固定阶矩阵

$$
\mathcal E_m=(C_{\rm ev}(t_m),\ldots,C_{\rm ev}(t_{m+h})).
\tag{3}
$$


### 定理 1（充分大阶可逆与高频有界性）

所有充分大 m 上，\mathcal E_m 可逆。令

$$
a_m=\mathcal E_m^{-1}e,\qquad
r_m(y)=\sum_{j=0}^h a_{m,j}t_{m+j}(y).
\tag{4}
$$


则 a_{m,j}∈Q，且全部系数一致有界；C_ev(r_m)=e、r_m(0)=1，r_m 对 arcsine 权正交于全部次数小于 m 的多项式。

**证明。** 对 E 的根 s>1，定义

$$
L_s(g)=\int_1^s\frac{g(u)}{2u\sqrt{u-1}}du.
$$


由 (2) 和积分因子 √(y−1) 得

$$
L_s(g)=\sqrt{s-1}\,P(s)+g(0)\arctan\sqrt{s-1}.
\tag{5}
$$


把余式系数换为它在这些不同根上的取值，再按 (5) 加入第一行，是固定可逆的行变换。右端必须同时变为 (1,{arctan√(s−1)})。

设

$$
z_s=2s-1+2\sqrt{s(s-1)}>1.
$$


Chebyshev 的精确外点公式为 t_m(s)=(z_s^m+z_s^{-m})/2。端点 Laplace 积分，或换元 u=1+v²、v=sinh w，给

$$
L_s(t_m)=\frac{z_s^m}{4m\sqrt s}(1+O_s(m^{-1})).
\tag{6}
$$


按 (−1)^m、{z_s^m/(4m√s)} 归一化变换后的各行，(3) 收敛到节点 −1 与不同正数 z_s 的 Vandermonde 矩阵。它可逆；归一化右端除第一项外均指数趋零。因此解的各坐标有界。最后 t_k(0)=(-1)^k，且 Chebyshev 正交性直接给其余结论。h=0 时矩阵只有 ((−1)^m)，定理同样成立。

注意 ||r_m||_τ 仅为 O_N(1)，通常不趋零。这并不阻碍它对每个固定 L² 源的配对趋零，因为它位于持续向高频移动的有限频带。

## 3. 真正的代数辅助数与全部嵌入

由 C_ev(r_m)=e，存在唯一 H_m∈Q[y] 使

$$
1-r_m=\mathcal A_{\rm ev}[E H_m].
$$


定义

$$
\boxed{\beta_m^{\rm ev}(q)=\int_0^1U_q^{\rm ev}(x)H_m(x^2)dx\in K.}
\tag{7}
$$


其精确误差为

$$
\xi_q-\beta_m^{\rm ev}(q)=\langle f_q^{\rm ev},r_m\rangle_\tau.
\tag{8}
$$


f_q^{ev} 在两端有限，因此属于 L²(τdy)。取任意普通多项式序列在该 L² 空间逼近 f_q^{ev}，再用定理 1 的高频正交性与有界范数，便得 (8) 趋零。全部实嵌入作用于 R_q 时证明相同；E 和 r_m 始终是有理对象。

因此完整嵌入矩阵再次趋于原本已经证明可逆的 regulator 矩阵。存在 m_0(N)，使所有 m≥m_0 上 q↦β_m^{ev}(q) 是 Q^{I_N}→K 的同构，特别对全部非零有理方向同时非零。没有把一个实周期关系进行 Galois 共轭。

## 4. 双端的半整数系数全为代数数

在 y=0、y=1 附近分别写

$$
f_q^{\rm ev}(y)=A_{0,q}(y)+\sqrt y\sum_{j\ge0}u_j(q)y^j,
$$


$$
f_q^{\rm ev}(y)=\frac{J_q}{2\sqrt y}
 +\sqrt{1-y}\sum_{j\ge0}v_j(q)(1-y)^j,
\quad J_q=h_q(1).
\tag{9}
$$


A_{0,q} 在 0 解析。全部 u_j、v_j 属于 K 且对 q 线性；首项为

$$
u_0(q)=R_q'(0)/4,\qquad v_0(q)=-R_q(1)/2.
$$


第一个断言直接由 h_q(x)/x 的原点 Taylor 展开得到。第二个有显式生成式

$$
\sum_{j\ge0}v_j(q)t^{2j+1}
=-\frac1{2\sqrt{1-t^2}}
\int_0^t\frac{R_q(\sqrt{1-z^2})}{\sqrt{1-z^2}}dz.
\tag{10}
$$


所有平方根都在 0 取正分支，Taylor 系数为有理数，因而 (10) 的系数在 K。对每个固定 N，存在 B,ρ>0，对全部嵌入有 |σu_j|+|σv_j|≤B||q||_1ρ^{-j}。

取

$$
U_M(y)=\sum_{j=0}^M u_j(q)y^j,\qquad
V_M(y)=\sum_{j=0}^M v_j(q)(1-y)^j,
$$


$$
F_{q,M}^{\rm ev}(y)=f_q^{\rm ev}(y)-\sqrt y\,U_M(y)
-\sqrt{1-y}\,V_M(y).
\tag{11}
$$


不需要窗口：√y U_M 在 y=1 解析，√(1−y)V_M 在 y=0 解析，所以二者不会破坏对方端点的半整数 jet。两个端点的第一个可能半整数指数都提升为 M+3/2。

对应的实际代数校正为

$$
\boxed{
\widetilde\beta_{m,M}^{\rm ev}(q)=\beta_m^{\rm ev}(q)
+\int_0^1\frac{U_M(y)r_m(y)}{\sqrt{1-y}}dy
+\int_0^1\frac{V_M(y)r_m(y)}{\sqrt y}dy\in K.
}
\tag{12}
$$


两个新矩都为有理数：前者的单项式矩是 2^{2k+1}(k!)²/(2k+1)!，后者为 2/(2k+1)。精确误差为 ⟨F_{q,M}^{ev},r_m⟩_τ。

## 5. 同一新对象的移动正指数定理

置 y=cos²(θ/2)、x=cos(θ/2)，H_q(θ)=h_q(cos(θ/2))。它满足非常简单的全局方程

$$
H_q'(\theta)=-\tfrac12R_q(\cos(\theta/2)),\qquad
H_q(\pi)=0,
\quad f_q^{\rm ev}(y(\theta))=H_q(\theta)/(2\cos(\theta/2)).
\tag{13}
$$


θ=π 的可去奇点由 H_q(π)=0 消去；R 的全部极点与 [0,π] 有正距离。因此 f_q^{ev}(y(θ)) 在 [0,π] 的某个固定复邻域解析。

由 (9) 的 Cauchy 系数界，存在只依赖 N 的 δ>0、A≥1、C>0，使式 (11) 的 θ 表达在这个复 δ 邻域上满足

$$
\sup|F_{q,M}^{\rm ev}(y(\theta))|
\le C\|q\|_1 A^{M+1}.
\tag{14}
$$


它在 θ=0 和 θ=π 的奇阶导数 1,3,…,2M+1 都严格为零。令 k=2M+2；对其余弦系数作 k 次分部积分，全部边界项消失，Cauchy 估计给

$$
|\widehat F_{m+j}|\le2C\|q\|_1A^{M+1}k!\delta^{-k}(m+j)^{-k}.
$$


r_m 只含固定数量的频率 m,…,m+h，其系数由定理 1 一致有界。于是得到下述全阶定理。

### 定理 2

存在 C_N>0、B_N≥1，使所有充分大 m、全部 M≥0 和 q∈Q^{I_N} 同时满足

$$
\boxed{
|\xi_q-\widetilde\beta_{m,M}^{\rm ev}(q)|
\le C_N\|q\|_1 B_N^{M+1}
\frac{(2M+2)!}{m^{2M+2}}.
}
\tag{15}
$$


同一常数适用于全部实嵌入。因这里只配对有限频带，不付 Chebyshev 导数尾的 k² 费用，也不需要逆 A 的谱逼近。

M=floor(εm) 时，完整 Stirling 给

$$
\limsup_{m\to\infty}\frac1m
\log|\xi_q-\widetilde\beta_{m,M}^{\rm ev}(q)|
\le-2\varepsilon\{1-\log(2\varepsilon\sqrt{B_N})\}.
\tag{16}
$$


取 ε 足够小即得到严格正指数率；因此全部嵌入收敛，完整 regulator 极限再次保证移动辅助数充分大阶在每个非零有理方向非零。

## 6. N=12：外点矩阵的行列式可以精确求出

此时 E(y)=1−3y/4，h=1，外点 s=4/3。定义 P_m∈Q[y] 为

$$
T_m(2y-1)=(-1)^m+\mathcal A_{\rm ev}[P_m](y),\qquad
w_m=P_m(4/3).
$$


矩阵 (3) 的行列式为 (−1)^m(w_m+w_{m+1})，并有精确闭式

$$
\boxed{
w_m+w_{m+1}=\frac{3^{m+1}-3^{-m}}{2m+1}
=\frac{3^{2m+1}-1}{(2m+1)3^m}>0.
}
\tag{17}
$$


因此在 N=12，不只充分大 m，而是全部 m≥1 上存在该频带。

证明：由 (5)，t_m+t_{m+1} 的常数项互相抵消。令 y=1+v²、v=sinh u，则

$$
L_{4/3}(t_m+t_{m+1})
=\int_0^{\log\sqrt3}
\frac{\cosh(2mu)+\cosh((2m+2)u)}{\cosh u}\,du
$$


$$
=\frac{2\sinh((2m+1)\log\sqrt3)}{2m+1}.
$$


除以 √(4/3−1)=1/√3，即得 (17)。相应系数为

$$
a_{m,0}=(-1)^m\frac{w_{m+1}}{w_m+w_{m+1}},\qquad
a_{m,1}=(-1)^{m+1}\frac{w_m}{w_m+w_{m+1}},
$$


$$
a_{m,0}\sim(-1)^m\frac34,\qquad
a_{m,1}\sim(-1)^{m+1}\frac14,\qquad
\|r_m\|_\tau^2\longrightarrow\frac{5\pi}{16}.
\tag{18}
$$


这一闭式同时揭示有限处费用：新归一化中出现了明确的整数 3^{2m+1}−1。其未清整实大小仅为约 3^m/m，并不能把清整后的分母费用也写成 3^m；分子和 3^m 的分母都必须核算。

## 7. 完整算术费用与当前实际比较

对一般 N，(3) 的阶数固定；A_ev 逆、固定 E 的余式映射、整系数 Chebyshev 多项式均具有 exp(O_N(m)) 的共同分母和高度。Cramer 完整包含全部新素数，故 r_m 与 H_m 有 exp(O_N(m)) 的共同清分母。后续普通矩以及 (12) 的两类有理矩只增加线性指数费用；u_j、v_j 的共同清分母也为 exp(O_N(M))。因此 (12) 的完整 scalar 为 exp(O_N(m+M))。

N=12 可更精细。令 D_m=3^{2m+1}−1、O_m=lcm{1,3,…,2m−1}。算术支在 `audit_route8_even_band.py` 核验的直接证书为 D_m O_m L_{2m}，无需原 Jacobi 系数的 4^m，也无需原 Gram 行列式。除以 primitive 多项式 4−3y 的精确商由 Gauss 引理保证不会再引入一个 3^m。

有限核验得到未移动基础辅助数的实际有理坐标共同分母：m=16 的 logden/m≈5.58714，m=32≈5.72999；这明显低于先前 Jacobi 频带在同阶的约 10.49、11.29，以及原 Gram 族的约 18–20。它们都是有限诊断，不是渐近下界或上界。

不能只凭 D_m 的素因子在 Q(√3) 中分裂就主张理想约消。对 β=(a+b√3)/H 且 H 为最小坐标共同分母，精确公式为

$$
N\mathfrak d(\beta)=\frac{H^2}{\gcd(H,a^2-3b^2)}.
\tag{19}
$$


这是整数乘法矩阵 [[a,3b],[b,a]] 的 Smith 形给出的指数。已有 m=16、32 核验中，e_1 方向的真实 logNden/m 约为 11.014、11.460；没有从 D_m 得到指数规模的理想抵扣。原关系的任意 q 方向仍须独立核算，而不能沿用某一基方向的理想约消。

要完成原猜想，必须对同一个参数 ε 证明式 (16) 的解析率大于此同一辅助数的完整分母理想率。在给出这一严格不等式之前，本文提供的是更经济的全阶构造和真正的双端指数逼近，而不是已经闭合的整数范数矛盾。
