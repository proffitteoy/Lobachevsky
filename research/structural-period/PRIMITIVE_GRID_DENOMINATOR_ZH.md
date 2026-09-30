# 完整根单位网格消除粗判别式成本

相关：[安全系数格与高度](PRIMITIVE_HERMITE_ARITHMETIC_ZH.md)、[审定](PRIMITIVE_HERMITE_ARITHMETIC_REVIEW_ZH.md)、[全网格改良](PRIMITIVE_GRID_DENOMINATOR_ZH.md)、[网格审定](PRIMITIVE_GRID_DENOMINATOR_REVIEW_ZH.md)。

2026-09-30。§§1–7 已通过独立全参数审读，见 [PRIMITIVE_GRID_DENOMINATOR_REVIEW_ZH.md](PRIMITIVE_GRID_DENOMINATOR_REVIEW_ZH.md)。本稿独立加强 `PRIMITIVE_HERMITE_ARITHMETIC_ZH.md` 的系数分母界；不修改其已冻结版本。所有构造均为有限截断形式代数，不需要解析延拓或外来程序。

## 1. 结论

固定 $M\ge3,n\ge1$，沿用原本原 Hermite 插值多项式 $P_n,Q_n$ 及齐次权重 $F_n$。取
\[
T=2M,\quad K=2n+1,\quad
(j!)_T=\prod_{p\mid T}p^{v_p(j!)}.
\]
则
\[
\boxed{\mathcal D_n=4L_{2n}T^{4n+1}((2n)!)_T}
\tag{1.1}
\]
同时清掉 $P_n,Q_n,F_n$ 的全部有理系数。

所以对 $p\nmid2M$，系数分母指数至多 $\lfloor\log_p(2n)\rfloor$。对 $p\mid2M$，明确上界为
\[
2\mathbf1_{p=2}+\lfloor\log_p(2n)\rfloor
 +(4n+1)v_p(T)+v_p((2n)!).
\tag{1.2}
\]
它不含 $\operatorname{disc}(f_M)^{4n}$，固定坏素数的主系数也不带 $\deg f_M$ 的乘数。由 Legendre 公式，固定素数的成本仍严格线性于 $n$。

临时构造的 Laurent 次数可以较高；最后对首一目标插值模取余，回到原来的 $\deg P_n<R(2n+1)+2n$，**不增加分母**。因此不能因为临时网格较大再多收一次最终次数成本。

## 2. 原节点嵌入完整网格

$f=f_M$ 的全部根可写成 $\zeta+\zeta^{-1}$，其中 $\zeta\in\mu_T\setminus\{\pm1\}$。令
\[
G=\{\zeta\in\mu_T:f(\zeta+\zeta^{-1})=0\}.
\]
集合 $G$ 在 Galois 作用与取逆下稳定。其特征函数的 Fourier idempotent 为
\[
e_G(\rho)=\frac1T\sum_{j=0}^{T-1}c_j\rho^j,
\qquad c_j=\sum_{\zeta\in G}\zeta^{-j}\in\mathbb Z.
\tag{2.1}
\]
整数性因为 $c_j$ 是有理代数整数；也可把它写成有限 Ramanujan 和。在 $\rho^T=1$ 的每个点，它等于 1 或 0。类似定义 $e_+,e_-$，分别投到 $\rho=1,-1$。

工作于有限代数
\[
\mathcal A=\mathbb Q[z,z^{-1}]/(z^T-1)^K,
\quad y=z^T-1.
\]
定义截断根 lift
\[
\rho=z(1+y)^{-1/T}\pmod{y^K}.
\tag{2.2}
\]
形式二项式恒等式给 $\rho^T=1$，且 $z=\rho(1+y)^{1/T}$。它给出
\[
\mathcal A\simeq\mathbb Q[\rho]/(\rho^T-1)[y]/(y^K).
\]
在 $z=\zeta$ 附近的局部分量，$\rho$ 就是常数根 $\zeta$。

## 3. 内点局部解在 z 坐标下的简化

令 $X=z+z^{-1}$。由 $4-X^2=-(z-z^{-1})^2$ 及直接微分，原方程
\[
\mathcal D(P)=-1,\quad P(\zeta+\zeta^{-1})=0
\]
的局部解恰为
\[
P=-\frac{\log(z/\zeta)}{z-z^{-1}}.
\tag{3.1}
\]
这与原 $X$ 坐标的正号积分解一致；例如 $P'(X_\zeta)=1/(4-X_\zeta^2)$。

置 $\tau=(1+y)^{1/T}$，则内点局部资料在网格环中统一写为
\[
\mathcal P_G(\rho,y)
=-e_G(\rho)\frac{\log(1+y)}{T}\,
\frac1{\rho\tau-\rho^{-1}\tau^{-1}}\pmod{y^K}.
\tag{3.2}
\]
这里逆元只在 $e_G$ 分量使用。

定义整数 Laurent 和除以 $T$：
\[
J(\rho)=\frac\rho T\sum_{j=1}^{T-1}j\rho^{2j}.
\]
对 $\rho^T=1$ 且 $\rho\ne\pm1$，有限几何和给
\[
J(\rho)=(\rho-\rho^{-1})^{-1}.
\tag{3.3}
\]
因而在 $e_G$ 分量，若
\[
E(y)=\rho(\tau-1)-\rho^{-1}(\tau^{-1}-1),
\]
则
\[
(\rho\tau-\rho^{-1}\tau^{-1})^{-1}
=J\sum_{r=0}^{K-1}(-JE(y))^r\pmod{y^K}.
\tag{3.4}
\]
这给显式有限构造，不使用判别式逆矩阵。

## 4. 端点局部资料

在 $X=2$ 的 jets 为
\[
p_j=\frac{(-1)^{j+1}}{2(2j+1)\binom{2j}{j}},\qquad0\le j<n.
\]
只需要这些原本规定的 $n$ 个 $X$-jets，不必人为加上第 $n$ 个。

置
\[
G_+(y)=\sum_{j=0}^{n-1}p_j(\tau+\tau^{-1}-2)^j,
\quad
\mathcal P_\partial=(e_+-e_-)G_+(y)\pmod{y^K}.
\tag{4.1}
\]
在 $-1$ 分量该式正是奇性要求的 $-2$ 端点资料。在其余非 $G$ 网格点，规定资料为 0。该选择只是构造全网格插值的辅助数据，不增加原任务的节点条件。

## 5. 精确的总阶分母账本

### 5.1 二项式系数只在固定坏素数处付阶乘赋值

对任意整数 $r$，$[y^j]{(1+y)^{r/T}}$ 的分母整除
\[
E_j:=T^j(j!)_T.
\tag{5.1}
\]
若 $p\nmid T$，则 $r/T\in\mathbb Z_p$，用整数的 $p$-adic 逼近和 $\binom{x}{j}$ 的连续性可知该系数 $p$-整。若 $p\mid T$，直接将有限乘积除以 $T^j j!$ 给所列赋值上界。

此外 $E_aE_b\mid E_{a+b}$，因为 $a!b!\mid(a+b)!$。所以同一总次数的乘积不会重复收取多个完整阶乘。

### 5.2 内点系数

考虑 $y^\ell$，$\ell\ge1$。其中 log 提供次数 $j\ge1$，余下逆元部分总次数 $h=\ell-j$；(3.4) 的幂指数 $r\le h$。分母来源恰为：

- $e_G$ 的 $T$
- log 外部的 $T$ 和系数 $1/j$
- $J^{r+1}$ 的 $T^{r+1}$
- $E(y)^r$ 的总阶成本 $T^h(h!)_T$

因此分母整除
\[
L_\ell T^{h+r+3}(h!)_T
\mid L_\ell T^{2\ell+1}(\ell!)_T.
\tag{5.2}
\]
这一总阶约束是避免平方级成本的关键。每个 $\rho$ 系数先在 $\rho^T-1$ 下化为次数 $<T$ 的代表；该操作是整数系数运算。

### 5.3 端点系数

全部端点 $p_j$ 的分母由 $2L_{2n-1}$ 清除。故 $y^\ell$ 系数的分母整除
\[
2L_{2n}T^{\ell+1}(\ell!)_T.
\tag{5.3}
\]
其中 $T$ 来自 endpoint idempotent。这里端点的 $X-2$ 从 $y^2$ 开始，但无需利用该额外节省。

### 5.4 把 root lift 代回 z：不再乘一次最高阶成本

对化简后的单项式 $\rho^r$，$0\le r<T$，代入
\[
\rho^r=z^r(1+y)^{-r/T}.
\]
若原系数在第 $\ell$ 阶，而代入增加第 $j$ 阶，总阶为 $d=\ell+j$。由 (5.1)—(5.3)
\[
T^{2\ell+1}T^j\mid T^{2d+1},\qquad
(\ell!)_T(j!)_T\mid(d!)_T.
\]
所以所有 $d\le2n$ 的系数统一由
\[
2L_{2n}T^{4n+1}((2n)!)_T
\tag{5.4}
\]
清除。再将 $y=z^T-1$ 代回，不增分母。得到某个有理 Laurent（实际上此步可取普通）多项式 $R(z)$，其局部资料是 (3.2)+(4.1)。

## 6. 取逆对称、降回最小次数

局部数据在 $z\mapsto z^{-1}$ 下不变：内点的 log 与分母同时变号，endpoint 的 $\tau+\tau^{-1}$ 不变，零资料不变。因此
\[
R^{\rm inv}(z)=\frac{R(z)+R(z^{-1})}{2}
\]
保持所需 jets，仅多一个因子 2。对称 Laurent 整多项式环等于
\[
\mathbb Z[z,z^{-1}]^{z\mapsto z^{-1}}=\mathbb Z[z+z^{-1}].
\]
因此 $R^{\rm inv}(z)=\widetilde P(X)$，其全部有理系数由 (1.1) 清除。

在内点 $z=\zeta\ne\pm1$，$dX/dz\ne0$，所以 $K=2n+1$ 阶 $z$-jets给出所需的 $X$-jets。在端点 $X-2=(z-1)^2/z$、$X+2=(z+1)^2/z$；由于最终函数是 $X$ 的多项式，$z$ 的消失阶自动为偶数，因此同样覆盖原来的 $n$ 个 $X$-jets。

最后将 $\widetilde P$ 对首一整数多项式
\[
f(X)^{2n+1}(X^2-4)^n
\]
取余。余式保留全部原 jets，次数 $<N$，故由唯一性恰为原 $P_n$。首一除法不增加分母，得到 (1.1)。$Q_n=1+\mathcal D(P_n)$ 和齐次化亦不增加分母。

## 7. 算术收益与不可省略的后续成本

由 (1.1)
\[
\log\mathcal D_n
\le n\left(2+4\log(2M)
+2\sum_{p\mid2M}\frac{\log p}{p-1}\right)+o_M(n).
\tag{7.1}
\]
固定坏素数部分现在不依赖粗 $\log\operatorname{disc}f$；临时全网格的次数也没有进入最终 degree。

主安全稿的全部实高度与正化界描述的是同一个唯一 $P_n$，因此仍适用，且可把其中的系数分母 $D_n$ 替换为 $\mathcal D_n$。因 $F_n$ 的 $z,w$ 展开没有额外 $2^{-d}$，period 代数项的共同清分母因子变为
\[
\mathcal D_nL_{d+2}^2\quad(t=0),\qquad
2L_t\mathcal D_nL_{d+2}^2\alpha^t\quad(t>0).
\tag{7.2}
\]
仍没有删去 $L_{d+2}^2$，也没有证明真实最小理想等于这个上界。完整净量是否衰减继续开放。

[grid_checks.json](primitive-weight-qa/grid_checks.json) 对此前 21 个回归样本另核了 (1.1) 的整除关系；这些有限检查不承担本证明。
