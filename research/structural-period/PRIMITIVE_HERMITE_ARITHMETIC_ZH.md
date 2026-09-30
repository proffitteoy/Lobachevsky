# 本原 Hermite 权重的全参数分母、共轭高度与正化成本

相关：[安全系数格与高度](PRIMITIVE_HERMITE_ARITHMETIC_ZH.md)、[审定](PRIMITIVE_HERMITE_ARITHMETIC_REVIEW_ZH.md)、[全网格改良](PRIMITIVE_GRID_DENOMINATOR_ZH.md)、[网格审定](PRIMITIVE_GRID_DENOMINATOR_REVIEW_ZH.md)。

2026-09-30。独立续稿；不修改已审几何报告。§§1–7 已通过独立全参数审读，见 [PRIMITIVE_HERMITE_ARITHMETIC_REVIEW_ZH.md](PRIMITIVE_HERMITE_ARITHMETIC_REVIEW_ZH.md)。目标仍是原一般 Milnor/Lobachevsky 有理线性无关性，不含常数 1。以下给出真实的无限参数算术结构，但**没有证明完整整数范数净量趋零**。

## 0. 结果摘要

固定 $M\ge3$、$n\ge1$，令 $f=f_M$ 为已审补充稿定义的首一本原对称实圆分边界多项式，$R=\deg f$，
\[
\Delta=|\operatorname{disc}f|\ge1,\qquad V=|f(2)f(-2)|\ge1.
\]
对本原 Hermite 权重的系数，可以使用
\[
\boxed{D_n=2\,4^{2n-1}L_{2n}\,V^{3n}\Delta^{4n}}
\tag{0.1}
\]
统一清分母。这里 $L_j=\operatorname{lcm}(1,\ldots,j)$。

- 除固定坏素数 $p\mid2V\Delta$ 外，系数分母指数至多 $\lfloor\log_p(2n)\rfloor$；额外固定坏素数成本严格线性于 $n$，没有 $n^2$ 或 $n\log n$ 阶乘损失
- 全部系数的通常绝对高度、全部共轭 period 代数项以及一个明确可选的正化常数，均有 $\exp(O_M(n))$ 的全参数上界
- 因权重由 $Q(2x)$ 齐次化，转入 $z,w$ 时没有一般权重中的额外 $2^{-d}$；这是实际改善
- 但随后积分的 $L_{d+2}^2$ 成本仍存在。不能把“权重系数的新素数只到 $2n$”说成“完整 period 代数系数的新素数只到 $2n$”
- 本稿给的是明确可证明的清分母理想与高度上界，未将其冒称最小分母理想，也未宣称净量已经胜出

## 1. 固定构造与一处符号修正

取
\[
f_M(X)=\operatorname{lcm}\bigl(\Psi_M(X),(-1)^{\deg\Psi_M}\Psi_M(-X)\bigr),
\]
其中 $\Psi_M$ 是 $2\cos(2\pi/M)$ 的最小多项式。$f$ 首一、平方自由、整系数，所有根在 $(-2,2)$，且 $f(-X)=(-1)^Rf(X)$。

置
\[
m=2n+1,\quad N=Rm+2n.
\]
已审 Hermite 构造给唯一 $\deg P_n<N$ 的奇多项式，使
\[
P_n\equiv0\pmod f,\quad
Q_n=1+\mathcal D(P_n),\quad
\mathcal D(P)=XP-(4-X^2)P',
\]
\[
f^{2n}(X)(X^2-4)^n\mid Q_n(X).
\tag{1.1}
\]
$Q_n$ 为偶多项式，$d=\deg Q_n\le N$。将 $Q_n(2x)$ 齐次化到 $d$ 次得到 $F_n\in\mathbb Q[x,y]$。其共同 period 系数为 1，并在相关圆顶点消失至少 $2n$ 阶。

在内点 $\alpha$（$f(\alpha)=0$）的局部 jets 中，要求
\[
\mathcal D(P)=-1,\quad P(\alpha)=0.
\]
正确局部解析解是
\[
\boxed{P_\alpha(s)=\frac1{\sqrt{4-s^2}}
\int_\alpha^s\frac{du}{\sqrt{4-u^2}}.}
\tag{1.2}
\]
符号为**正号**：直接微分给 $(4-s^2)P'-sP=1$，所以 $P'(\alpha)=1/(4-\alpha^2)>0$。本稿只使用其有限 Taylor jets，不需要统一选择跨越所有根的解析支。

## 2. 内点与端点 jets 的精确分母

### 2.1 内点 jets：只付 $L_{2n}$ 和固定代数分母的线性幂

令 $A=4-\alpha^2$、$u=s-\alpha$，
\[
B_\alpha(u)=\left(1-\frac{2\alpha u+u^2}{A}\right)^{-1/2}
=\sum_{j\ge0}b_ju^j.
\]
由二项式展开 $\binom{2k}{k}/4^k$，
\[
4^jA^j b_j\in\mathbb Z[\alpha].
\]
而 (1.2) 等价于
\[
P_\alpha(\alpha+u)=A^{-1}B_\alpha(u)\int_0^uB_\alpha(v)dv.
\]
设 $p_j=[u^j]P_\alpha(\alpha+u)$，$j\ge1$。则
\[
p_j=A^{-1}\sum_{a+b=j-1}\frac{b_ab_b}{b+1},\qquad
\boxed{L_j4^{j-1}A^jp_j\in\mathbb Z[\alpha].}
\tag{2.1}
\]
没有阶乘分母。要匹配 multiplicity $m=2n+1$ 的局部条件，只需 $0\le j\le2n$。

### 2.2 在 $+2$ 的正规解

写 $s=2+u$。局部方程给
\[
p_0=-\frac12,\qquad
p_j=-\frac{j}{2(2j+1)}p_{j-1},
\]
因此
\[
\boxed{p_j=\frac{(-1)^{j+1}(j!)^2}{2(2j+1)!}
=\frac{(-1)^{j+1}}{2(2j+1)\binom{2j}{j}}.}
\tag{2.2}
\]
整行二项式 lcm 恒等式
\[
\operatorname{lcm}_{k}\binom{2j}{k}=L_{2j+1}/(2j+1)
\]
说明每个 (2.2) 的分母整除 $2L_{2j+1}$。全部 $j<n$ 因此由 $2L_{2n-1}$ 同时清分母。$-2$ 的 jets 由奇性得到，分母相同。

公式 (2.1)、(2.2) 均是无限参数推导，不是有限输出猜测。

## 3. 全局 Hermite 拼接：为什么没有 $n^2$ 成本

定义总插值多项式
\[
T(X)=f(X)^m(X-2)^n(X+2)^n,
\quad\deg T=N.
\]
对每个节点 $\beta$，令 multiplicity $m_\beta=m$（内点）或 $n$（端点），并置
\[
U_\beta(X)=T(X)/(X-\beta)^{m_\beta}.
\]
设 $p_\beta(u)$ 为规定的局部解析解。Hermite cardinal 公式为
\[
\boxed{P_n(X)=\sum_\beta U_\beta(X)
\operatorname{Taylor}_{<m_\beta}
\left[\frac{p_\beta(u)}{U_\beta(\beta+u)}\right]_{u=X-\beta}.}
\tag{3.1}
\]
每个 summand 次数 $<N$；在对应节点给规定 jets，在其它节点被相应高幂整除，故由唯一性得到 (3.1)。

危险的粗估计是把 $U_\beta(\beta)^{-1}$ 的指数规模成本再提升到 $m_\beta$ 次方。应当逐固定因子展开。

### 3.1 内点的合成赋值

令 $\beta=\alpha$，$a=f'(\alpha)$、$A=4-\alpha^2$。有
\[
U_\alpha(\alpha+u)
=(a+uG(u))^m\bigl(-A+2\alpha u+u^2\bigr)^n,
\quad G\in\mathbb Z[\alpha][u].
\]
展开逆幂时，其 $u^h$ 系数是整二项式组合，形如
\[
a^{-m-r}A^{-n-s}\times\mathbb Z[\alpha],\quad r+s\le h.
\]
再乘 $p_j$，其中 $j\ge1$ 且 $j+h\le2n$。由 (2.1)，合成系数的最坏指数满足
\[
\text{$a$ 分母指数}\le m+h\le4n,
\quad\text{$A$ 分母指数}\le n+s+j\le3n.
\tag{3.2}
\]
有理分母统一由 $L_{2n}4^{2n-1}$ 控制。

Bezout/resultant 恒等式给
\[
\Delta/f'(\alpha)\in\mathbb Z[\alpha],\qquad
V/(4-\alpha^2)\in\mathbb Z[\alpha].
\tag{3.3}
\]
因此 $L_{2n}4^{2n-1}\Delta^{4n}V^{3n}$ 清掉每个内点 summand 的全部系数。$U_\alpha(X)$ 和 $(X-\alpha)^j$ 本身只有代数整数系数，不增加分母。

### 3.2 端点的合成赋值

在 $+2$，
\[
U_2(2+u)=f(2+u)^m(4+u)^n.
\]
Taylor 阶 $h\le n-1$ 的逆幂系数中，$f(2)$ 的指数至多 $m+h\le3n$，4 的指数至多 $n+h\le2n-1$。结合端点 jets 的 $2L_{2n-1}$，由
\[
2L_{2n}4^{2n-1}V^{3n}
\]
同时清掉两个端点 summands。

### 定理 1：全局系数理想

合并以上结论并使用 (3.1) 的 Galois 不变性：清分母后各系数既为有理数又为代数整数，故为整数。因此
\[
\boxed{D_nP_n,D_nQ_n\in\mathbb Z[X],\qquad D_nF_n\in\mathbb Z[x,y],}
\]
其中 $D_n$ 如 (0.1)。逐有理素数的明确保证为
\[
v_p(\operatorname{den}P_n)\le
(4n-1)\mathbf1_{p=2}+\lfloor\log_p(2n)\rfloor
+3n v_p(V)+4n v_p(\Delta).
\tag{3.4}
\]
同一界适用于 $Q_n,F_n$ 的全部系数共同分母。特别地 $p\nmid2V\Delta$ 且 $p>2n$ 时，所有系数均 $p$-整。

用 $\log L_k=\psi(k)=k+o(k)$，得到
\[
\log D_n\le n\bigl(4\log2+2+3\log V+4\log\Delta\bigr)+o_M(n).
\tag{3.5}
\]
这里只为显示首阶常数使用素数定理；证明 $\log D_n=O_M(n)$ 只需初等 Chebyshev 上界。素数定理的标准权威入口为 [NIST DLMF §27.12](https://dlmf.nist.gov/27.12)，二项式展开入口为 [DLMF §4.6](https://dlmf.nist.gov/4.6)。本报告的 Hermite 合成赋值是上述独立推导，并未调用某个未核验的插值整性结论。

## 4. 明确的全共轭系数高度

令 $\mathcal B$ 为 $f$ 的全部根与 $\pm2$，并取固定正数
\[
\varepsilon=\min\left(1,\min_{\beta\ne\gamma\in\mathcal B}|\beta-\gamma|\right),
\quad\rho=\varepsilon/4,\quad H=12/\varepsilon.
\]
这是固定 $M$ 的可计算代数数据，不随 $n$ 改变。在每个节点半径 $\rho$ 的复圆盘上，局部解 $p_\beta$ 的模至多 $\varepsilon^{-1}$：内点由 (1.2) 沿线段积分及至 $\pm2$ 的距离下界得到；端点由 (2.2) 的收敛级数得到。

其余节点因子满足
\[
|U_\beta(\beta+u)^{-1}|\le(4/(3\varepsilon))^{N-m_\beta}.
\]
Cauchy 系数界、$\|U_\beta\|_1\le3^{N-m_\beta}$ 及 $\|(X-\beta)^j\|_1\le3^j$ 合并为
\[
\boxed{\|P_n\|_1\le\frac N\varepsilon H^{N-1}.}
\tag{4.1}
\]
于是
\[
\boxed{\|Q_n\|_1\le1+\frac{5N^2}{\varepsilon}H^{N-1}.}
\tag{4.2}
\]
例如通常绝对对数高度可由
\[
h(P_n)\le\log D_n+\log\max(1,\|P_n\|_1)
\]
控制，因而是 $O_M(n)$。这些界在全部根节点同时成立，不只是指定实嵌入。

## 5. 齐次化保留的额外整结构

写 $Q_n(X)=\sum_jq_jX^j$，$d=\deg Q_n$。齐次化为
\[
F_n(x,y)=\sum_jq_j(2x)^j(x^2+y^2)^{(d-j)/2}.
\]
转入 $z=x+iy,w=x-iy$ 后
\[
\boxed{F_n=\sum_jq_j(z+w)^j(zw)^{(d-j)/2}.}
\tag{5.1}
\]
没有 $2^{-d}$。所以 $D_n$ 直接清除 $z,w$ 系数；无需再乘一般任意整多项式所需的粗 $2^d$。

应用已审的 period–log 分解以及 $f\mid P_n$，简单极点代数项 $A_{n,0,a}\in K$ 满足
\[
D_nL_{d+2}^2 A_{n,0,a}\in\mathcal O_K.
\]
高极点 $0<t\le2n$ 时，齐次 Euler 递推保持共同系数
\[
b_{n,t}=(-1)^t\binom{d/2}{t},
\]
并由
\[
\boxed{\delta_{n,t}=2L_tD_nL_{d+2}^2\alpha^t,
\quad\alpha=2-\zeta_M-\zeta_M^{-1}}
\tag{5.2}
\]
同时清掉全部 $A_{n,t,a}$。原因仍是 $\alpha_a/\alpha$ 为圆分单位，而不是对每个坐标另挑分母。

对固定任意 $q\in\mathbb Z^{I_M}$，令
\[
a_{n,t}(q)=-\sum_aq_a\nu_aA_{n,t,a}\in K.
\]
则
\[
\mathfrak d(a_{n,t}(q))\supseteq\delta_{n,t}\mathcal O_K,
\]
\[
N\mathfrak d(a_{n,t}(q))\le
\left(2L_tD_nL_{d+2}^2\right)^{[K:\mathbb Q]}\Phi_M(1)^t.
\tag{5.3}
\]
这是覆盖全部有限处的有效理想上界，仍非真实最小理想等号。$L_{d+2}^2$ 在此确实还在，不能从系数的 $L_{2n}$ 擅自缩减积分的素数范围。

## 6. 固定低次数余因子与显式正化高度

置
\[
W(X)=(4-X^2)f(X)^2,
\quad Q_n(X)=W(X)^nS_n(X),\quad\deg S_n\le R.
\tag{6.1}
\]
这是 (1.1) 的直接因式分解，余因子的次数独立于 $n$。令 $U=\|W\|_1$。在无穷远展开 $W^{-n}$，只需前 $R+1$ 个系数；负二项式系数给
\[
\boxed{\|S_n\|_1\le(R+1)(n+R)^RU^R\|Q_n\|_1.}
\tag{6.2}
\]
这一步只有 $n$ 的固定次多项式损失。

由于 $f$ 与次数同奇偶，
\[
B_M(x,y)=(x^2+y^2)^{R/2}
 f\left(\frac{2x}{\sqrt{x^2+y^2}}\right)\in\mathbb Z[x,y]
\]
实际上是齐次整多项式；定义 $h_M=2yB_M$，次数 $R+1$。则
\[
\boxed{F_n=h_M^{2n}\,\widetilde S_n,\quad
\deg\widetilde S_n\le R,\quad
\|\widetilde S_n\|_1\le2^R\|S_n\|_1.}
\tag{6.3}
\]
符号完全落在一个固定次数的余因子上；这并不说明其系数大小固定。

### 6.1 三角形内的显式几何商界

令 $g=1-x^2-y^2$。在 $T_{\theta_a}$ 内有
\[
g\ge\frac{2-2\cos\theta_a}{32}
\min\{|(x,y)-(1,0)|,|(x,y)-(c_a,s_a)|\}.
\]
可直接在标准单纯形坐标证明：当某顶点重心系数至少 $1/2$ 时，用 $g=w(2-w)+(2-2c_a)uv$；其余区域按 $w\ge1/4$ 或 $u,v\ge1/4$ 分开。$h_M$ 在两顶点均为零，梯度界与 $2-2c_a\ge16/M^2$ 给
\[
\boxed{\sup_{\cup_aT_{\theta_a}}\frac{|h_M|}{g}
\le B:=4M^2(R+1)\|h_M\|_1.}
\tag{6.4}
\]
所有常数均明确且独立于 $n$。

置
\[
E_n=2^R(R+1)(n+R)^RU^R\|Q_n\|_1B^{2n},
\quad K_n=\lceil E_n\rceil+1.
\tag{6.5}
\]
则
\[
\widetilde F_n=F_n+K_ng^{2n}
\]
在每个三角形内部严格为正，并仍在相关顶点消失至少 $2n$ 阶。而
\[
\boxed{\log K_n\le2(R+1)n\log H+2n\log B+O_M(\log n)=O_M(n).}
\tag{6.6}
\]
这是显式全参数高度结论，不只是紧致性声称存在某个正化常数。

### 6.2 全部共轭代数项的实高度

由 (6.3)—(6.4)，$|F_n|\le E_ng^{2n}$。对 $t<2n$，$|J_{n,t}(c_a)|\le E_n/2$；对 $t=2n$，$|J_{n,t}(c_a)|\le E_nJ_0(c_a)$。因 $J_0(c_a)\le M$，
\[
\boxed{\max_\sigma|\sigma A_{n,t,a}|\le
M\left(E_n+2^{d/2}\right).}
\tag{6.7}
\]
又 $|\sigma\nu_a|\le M/2$，所以所有固定方向都有
\[
\boxed{\max_\sigma|\sigma a_{n,t}(q)|
\le\frac{M^2}2\|q\|_1\left(E_n+2^{d/2}\right).}
\tag{6.8}
\]
连同 (5.3)，得到完整代数辅助数的 $O_{M,q}(n)$ 对数高度上界。这是所有嵌入的真实一致估计，没有把未知 period 关系共轭到其它嵌入。

## 7. 正化不等于免费获得小线性形式

$t<2n$ 时额外项为
\[
K_n\int_{T_{\theta_a}}g^{2n-t-1}dxdy,
\]
只改变代数系数，保持 period 系数。但其大小必须计入误差。选择 (6.5) 仅证明 $K_n$ 至多指数大，并未使它指数小。

更具体地，若 $k\to\infty$，极坐标给精确式
\[
\frac1{s_a}\int_{T_{\theta_a}}g^kdxdy
=\frac{\theta_a}{2s_a(k+1)}
-\frac1{2s_a(k+1)}\int_0^{\theta_a}(1-R_{\theta_a}(\phi)^2)^{k+1}d\phi.
\tag{7.1}
\]
第二项指数小，第一项只是 $1/k$。因此在共同原归一化下，对一般方向 $q$，新增误差的首项为
\[
\frac{K_n}{2s_1(k+1)}\sum_aq_a\theta_a.
\tag{7.2}
\]
当 $\sum_a a q_a\ne0$ 时，这不会因为各项都是代数矩就消失。不能预设所有未知关系都落在 $\sum_a aq_a=0$ 中。

所以本稿证明了“系数分母与正化高度可以保持线性指数级”，但还没有证明一组足够强的实衰减率；当前安全清分母界的固定坏素数常数也可能很大。实际净量是否能胜出，需要对同一完整求和后的理想与相应方向的误差作更细分析。

## 8. 有限回归与后续精确问题

[check_coefficients.py](primitive-weight-qa/check_coefficients.py) 是自行编写的符号回归程序；[coefficient_checks.json](primitive-weight-qa/coefficient_checks.json) 验证 21 个 $(M,n)$ 的全局系数分母整除及固定低次数余因子。它们只防止归一化错误，不承担 (0.1)—(6.8) 的全参数证明。

值得继续检验的两处结构：

1. 用完整根单位网格的 confluent Fourier/Hermite 插值替换 $\Delta^{4n}$ 成本，避免固定坏素数的粗判别式指数；暂不计入本文已证结论
2. 对 $p>2n$ 的 $p$-整 angular primitive $P_n$，从首一 Chebyshev 基识别非径向积分是否仅含单 $p$ 层，并与已审真实 Cartier 首层合并；不能只凭系数分母上界宣称大素数层消失

一般猜想仍未证明；已审几何及主证明文件均未改动。
