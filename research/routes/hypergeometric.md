# 完整周期的超几何变换路线

来源：[Rodrigues 两路线续稿](../../history/submissions/2026-09-26/RODRIGUES_TWO_ROUTES_READABLE.md)；历史衔接见[旧主稿 §9.3](../../archive/submissions/2026-09-26-main-proof-018.md)。本页记录候选算术工具，当前 [MAIN](../../proof/MAIN.md)不依赖此路线。

## 合法作用的对象

对 $A,B,C>0$，设 $I(A,B,C)=\int_0^1u^{A-1}(1-u)^{B-1}(1+u)^{-C}\,du$。直接 Beta 积分恒等式将其提升为参数 $1$ 处的超几何值及 Gamma 倍率。完整积分满足

$$
J_{n,L}(s)=\sum_{k=0}^n\frac{(1-s)_{n-k}}{(n-k)!}
I(L+s+k,n+1,k+1),\qquad T_{n,L}(s)=-\partial_sJ_{n,L}(s).
$$

这样才能将经典 120 阶 Thomae 群作用于完整残差；不是把它直接套在任意参数 $-1$ 的级数上。

## 导数与分母成本

在保持参数函数属于 $\mathbb Q(s)$ 的规范下，续稿枚举得到 40 个元素及四种有理 Gamma 倍率。若 $H(c(s))=R(s)H(gc(s))$，则完整导数向量按

$$
\binom{H(c)}{-\partial_sH(c)}
=\begin{pmatrix}R&0\\-R'&R\end{pmatrix}
\binom{H(gc)}{-\partial_sH(gc)}
$$

变换。还必须运输求和式中 Pochhammer 权重的导数；遗漏任一导数项都会改变周期形式。

对四种倍率及其一阶导数的完整族，$m\le N$ 的共同最简分母对数仍为 $8hN+o(N)$。端点 $k=n$ 的四个倍率都是 1，单靠这些倍率不能取得逐项共同素因子。这是所选有理变换的成本结论，不是所有群选择或完整求和的普遍下界。

## 停点

合法群恒等式和有限精确验证没有提供完整代数和的新整性或公共因子增长定理。仍须证明这些变换给出的收益确实作用于 [BLOCKER](../../proof/BLOCKER.md) 中同一个 $b_m(q)$ 的全部有限处，并足以使其净量趋零。原报告与实验的核验边界见[实验索引](../../experiments/README.md)和[文献目录](../../literature/README.md)。
