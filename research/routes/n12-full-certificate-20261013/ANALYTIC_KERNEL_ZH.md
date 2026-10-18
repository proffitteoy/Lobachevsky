# N=12 自然核的解析低秩逼近与完整奇异值乘积证书

2026-10-13。本稿为本地推导及内部复核，不称外部独立审定。自然矩阵、周期身份与完整费用沿用[旧周期对齐行列式](../catalan-determinant-20261007/REPORT_READABLE_ZH.md)及[一般自然矩阵](../five-routes-20261009/REPORT_READABLE_ZH.md#full-schur)。新增步骤是对真实积分核作统一 Chebyshev 低秩逼近，控制全部奇异值的乘积；旧自然矩阵的范数 Gram 界没有使用这个二次收益。

**主猜想保持未证。** 下文给出同一自然行列式的更强实处证书，没有证明足够的全有限处约消；[MAIN](../../../proof/MAIN.md) 与 [BLOCKER](../../../proof/BLOCKER.md) 的原构造和未证命题保持。本目录的完整算术合账由 [REPORT_ZH.md](REPORT_ZH.md) 维护，本文只负责解析部分。

## 1. 固定对象与结论

固定 $q=(q_1,q_5)\in\mathbb Z^2\setminus\{0\}$，记 $Q=|q_1|+|q_5|$、
$a=q_1+q_5$、$b=q_1-q_5$、$K=\mathbb Q(\sqrt3)$。保持同一个原周期 $\xi_q$，只在指定实嵌入反设 $\xi_q=0$。真实核为

$$
W_q(t)=\frac{a(1+t^2)+\sqrt3bt}{1-t^2+t^4}.
$$

定义自然分析矩阵和 Gram 矩阵

$$
(\mathcal M_n)_{ij}=\int_0^1\int_0^1x^{12i}y^{12j}W_q(xy)\,dx\,dy,\qquad
(H_n)_{ij}=\frac1{12(i+j)+1},\quad 0\le i,j<n.
\tag{1.1}
$$

旧周期身份为 $\mathcal M_n=A_n+\xi_qI_n$。在指定关系下，$\det A_n=\det\mathcal M_n$；其它嵌入不使用零关系。

**定理。** 取有理 $\rho=5/2$，则

$$
\boxed{|\det\mathcal M_n|
\le(20\cdot40^4Q)^n(5/2)^{-n(n-1)/2}\det H_n.}
\tag{1.2}
$$

对另一实嵌入 $\sigma$，有 $|\sigma\det A_n|\le((26/3)Q)^n$。因此，当 $\det A_n\ne0$ 时，完整整数范数的充分反证证书为

$$
\boxed{\mathcal U_n(q)=N\mathfrak d(\det A_n)
\left(\frac{520}{3}\,40^4Q^2\right)^n
(5/2)^{-n(n-1)/2}\det H_n.}
\tag{1.3}
$$

若指定关系成立，则 $1\le N\mathfrak d(\det A_n)|N(\det A_n)|\le\mathcal U_n(q)$。只有实际完整分母范数被同阶认证、行列式非零且右端严格小于1，才能反证关系。

## 2. 积分算子压缩的全部奇异值

在实 Hilbert 空间 $L^2[0,1]$ 上定义

$$
(T_qf)(x)=\int_0^1W_q(xy)f(y)\,dy.
$$

核连续有界，$T_q$ 是 Hilbert–Schmidt 紧算子。其核对称，但不假设正定。记奇异值为 $s_1(T_q)\ge s_2(T_q)\ge\cdots\ge0$。

令 $E_n:\mathbb R^n\to L^2[0,1]$ 的列为 $x^{12j}$。则
$E_n^*E_n=H_n$，$E_n^*T_qE_n=\mathcal M_n$。$H_n$ 正定，$V_n=E_nH_n^{-1/2}$ 等距，因此

$$
\mathcal M_n=H_n^{1/2}(V_n^*T_qV_n)H_n^{1/2}.
$$

紧算子奇异值的逼近数刻画给 $s_k(V_n^*T_qV_n)\le s_k(T_q)$：将任一秩小于 $k$ 的逼近算子同样压缩即可；压缩不会增大范数或秩。有限矩阵行列式绝对值等于奇异值乘积，故

$$
\boxed{|\det\mathcal M_n|\le\det H_n\prod_{k=1}^ns_k(T_q).}
\tag{2.1}
$$

这是无需正定性的新步骤。仅以 $s_k(T_q)\le\|T_q\|$ 代入，会回到旧范数 Gram 界。

## 3. Bernstein 椭圆的统一性和显式有理界

令 $\mathcal E_\rho$ 为焦点0、1的闭 Bernstein 椭圆，边界的焦点距离和为
$S_\rho=(\rho+\rho^{-1})/2$。它凸且包含0，所以

$$
y\mathcal E_\rho\subseteq\mathcal E_\rho\qquad(0\le y\le1).
\tag{3.1}
$$

因此只要 $W_q$ 在 $\mathcal E_\rho$ 的邻域解析，就可对函数 $x\mapsto W_q(xy)$ 作对全部 $y\in[0,1]$ 一致的逼近。这里没有省略 $y$ 参数。

分母的四根为 $e^{\pm i\pi/6},e^{\pm5i\pi/6}$。最近两根的焦点距离和为
$S_*=1+\sqrt{2-\sqrt3}$，其余两根更远。因为 $\sqrt3<7/4$，有 $S_*>3/2$。取 $\rho=5/2$，则 $S_\rho=29/20$；任一根 $z_*$ 与任一 $z\in\mathcal E_\rho$ 由三角不等式满足

$$
2|z_*-z|\ge(|z_*|+|z_*-1|)-(|z|+|z-1|)>1/20,
$$

所以四个距离都大于 $1/40$。分母首一，故
$|1-z^2+z^4|>40^{-4}$。又椭圆上

$$
|z|\le\frac{1+S_\rho}{2}=\frac{49}{40}<\frac54.
$$

于是 $1+|z|^2<3$、$\sqrt3|z|<(7/4)(5/4)<3$，并且
$|a|+|b|\le2Q$，得到

$$
|a(1+z^2)+\sqrt3bz|
\le3(|a|+|b|)\le6Q,\qquad
\boxed{\sup_{\mathcal E_\rho}|W_q|\le B_\rho=6\cdot40^4Q.}
\tag{3.2}
$$

由 (3.1)，相同常数适用于所有 $x\mapsto W_q(xy)$。严格的根距离保证闭椭圆之外仍有解析邻域；端点与 $y=0$ 不造成例外。

## 4. Chebyshev 秩指标及二次收益

对每个固定 $y$，把 $W_q(xy)$ 展开于 $T_j(2x-1)$。标准 Joukowski 轮廓的 Laurent 系数界给 $j\ge1$ 的 Chebyshev 系数绝对值至多 $2B_\rho\rho^{-j}$。截断到次数 $k-1$，$k\ge1$，给

$$
\sup_{x,y\in[0,1]}|W_q(xy)-P_{k-1}(x,y)|
\le\frac{2B_\rho\rho}{\rho-1}\rho^{-k}.
\tag{4.1}
$$

$P_{k-1}(x,y)=\sum_{j=0}^{k-1}a_j(y)T_j(2x-1)$，对应积分算子的像位于这 $k$ 个多项式的张成空间，故秩至多 $k$。区间乘积的面积为1，误差算子范数不超过核的统一误差；因此

$$
s_{k+1}(T_q)\le C_\rho\rho^{-k},\qquad
C_\rho=\frac{2B_\rho\rho}{\rho-1}=20\cdot40^4Q.
\tag{4.2}
$$

$k=0$ 时用零算子及 $\|T_q\|\le B_\rho<C_\rho$。所以对所有 $j\ge1$，
$s_j(T_q)\le C_\rho\rho^{-(j-1)}$。乘 $j=1,\ldots,n$ 正好给
$\rho^{-n(n-1)/2}$，不存在多乘或少乘一个秩指标。代入 (2.1) 证明 (1.2)。

这里的 Bernstein 常数很宽，但仅贡献 $O_q(n)$；$\rho^{-n(n-1)/2}$ 是真实新增的负二次项。

## 5. 另一嵌入的完整常数

另一嵌入只把 $\sqrt3$ 的符号改变；$|a|,|b|\le Q$。对 $t\in[0,1]$，

$$
1-t^2+t^4\ge3/4,\qquad
|a(1+t^2)+\sigma(\sqrt3)bt|
\le(2+7/4)Q,
$$

故真实核算子满足 $\|T_{\sigma q}\|\le5Q$。

为避免遗漏 monomial Gram 的范数，下面给 $\|H_n\|\le16/15$ 的统一有理证明。按下标0与其余下标分块，写
$H_n=\left(\begin{smallmatrix}1&v^T\\v&G\end{smallmatrix}\right)$。
有 $\|v\|^2\le\sum_{j\ge1}(12j)^{-2}<1/72$。对下标 $i,j\ge1$，
$G_{ij}\le[12(i+j)]^{-1}$。以权 $w_j=j^{-1/2}$ 作 Schur 测试，

$$
\sum_{j\ge1}\frac{w_j}{12(i+j)}
\le\frac1{12}\int_0^\infty\frac{dt}{(i+t)\sqrt t}
=\frac\pi{12\sqrt i}<\frac{w_i}{3}.
$$

因此 $\|G\|\le1/3$。二阶比较矩阵
$\left(\begin{smallmatrix}1&1/\sqrt{72}\\1/\sqrt{72}&1/3\end{smallmatrix}\right)$ 的范数小于 $16/15$：两对角差为正，行列式差为
$(1/15)(11/15)-1/72=11/225-1/72>0$。从而 $\|H_n\|\le16/15$，故
$\|\mathcal M_{\sigma,n}\|\le(16/15)5Q=(16/3)Q$。

原周期序列满足 $|\sigma U(k)|\le2Q$。由
$\zeta(2)<\sum_{j=1}^5j^{-2}+1/5=5989/3600<5/3$，有
$|\xi_{\sigma,q}|<(10/3)Q$。保持周期身份
$\sigma A_n=\mathcal M_{\sigma,n}-\xi_{\sigma,q}I$，得到

$$
\|\sigma A_n\|\le(26/3)Q,\qquad
|\sigma\det A_n|\le((26/3)Q)^n.
\tag{5.1}
$$

这里没有假设 $\xi_{\sigma,q}=0$。将 (5.1) 与 (1.2) 相乘得到 (1.3) 中
$20\cdot(26/3)=(520/3)$ 的系数。

## 6. 最优椭圆参数与完整费用的边界

若最近两极点没有被分子消掉，该椭圆族的精确首遇参数为

$$
\rho_*=S_*+\sqrt{S_*^2-1},\qquad
S_*=1+\sqrt{2-\sqrt3},\qquad
\rho_*\approx2.6592270586.
\tag{6.1}
$$

任意固定 $1<\rho<\rho_*$ 都可用同一证明；当 $\rho=\rho_*$，核有极点落在边界，不能直接使用有限统一常数。最近两极点只在 $q_1=0$ 时被消掉；那是单一非零正周期方向，不产生可能关系。下文所谓最优参数仅指这个 uniform Bernstein 椭圆方法，不是所有有理逼近、移动 contour 或 singular-value 方法的最优率。

Gram 行列式有准确有理公式

$$
\det H_n=12^{-n}\frac{\prod_{j=0}^{n-1}(j!)^2}
{\prod_{j=0}^{n-1}(j+1/12)_n},
$$

由 Cauchy 行列式或 Gamma/Stirling 计算得
$\log\det H_n=-(\log4)n^2+O(n\log n)$。因此实际采用的 $\rho=5/2$ 给

$$
\log|\det A_n|
\le-\left(\log4+\tfrac12\log(5/2)\right)n^2+O_q(n\log n),
$$

$$
\log4+\tfrac12\log(5/2)\approx1.8444397271.
\tag{6.2}
$$

取 $\rho\uparrow\rho_*$ 的可保证二次率的上确界为约 $1.8753121117$；不把边界参数本身当成可用常数。

与 N12 已有完整粗有限处系数 $145/6$ 合账，当前 $\rho=5/2$ 的净二次上界系数仍为

$$
145/6-\log4-\tfrac12\log(5/2)\approx22.3222269396>0.
$$

这个正上界本身不排除成功；2026-10-15补齐的[三阶块全素数下界](REPORT_ZH.md#51-三阶块把下界提高到-9239)进一步证明同一真实分母费用至少为 $(92/39+o(1))n^2$。因此 (1.3) 的对数实际趋向正无穷，当前证书不能沿任何无限子列获胜。由于 $\rho_*<3$ 且 $\log4+\frac12\log3<2<92/39$，整个固定统一椭圆证书族同样受限。这个结论只排除所列证书，不是实际行列式的下界，也不排除更强有理核逼近或另一辅助构造。完整比较见[主报告第8节](REPORT_ZH.md#8-解析核强化及其证书的全子列限制)。

