# 本原边界权重可以正化，但正化成本必须留在净量中

相关：[几何线性形式](CYCLOTOMIC_GEOMETRIC_FORMS_ZH.md)、[任意方向非零与本原权重](CYCLOTOMIC_GEOMETRY_NONVANISHING_PRIMITIVE_ZH.md)、[正化成本](CYCLOTOMIC_GEOMETRY_POSITIVIZATION_ZH.md)、[完整审定](CYCLOTOMIC_GEOMETRY_REVIEW_ZH.md)。

日期：2026-09-30。本补充已通过[完整审定](CYCLOTOMIC_GEOMETRY_REVIEW_ZH.md)，正化的大小成本仍须计入同一净量。

## 1. 全参数正化引理

固定 $M,n$，令 $F=F_{M,n}^{\rm prim}\in\mathbb Q[x,y]$ 是补充稿定理 4 的权重。写 $g=1-x^2-y^2$，$\mathcal T_M=\bigcup_{a\in I_M}T_{\theta_a}$。存在整数 $C_{M,n}\ge0$，使
\[
\widetilde F=F+C_{M,n}g^{2n}
\]
在 $\mathcal T_M$ 上非负，在各三角形内部严格为正，并仍在全部相关圆顶点消失至少 $2n$ 阶。

证明：在每个顶点的三角形角锥内，$g$ 与至该顶点的距离双边可比；这来自 $g$ 在两个入射边方向上均有非零正线性项（$0<\theta_a<\pi$）。而 $F$ 在该顶点消失至少 $2n$ 阶，所以 $F/g^{2n}$ 在角锥内有有限下界。离开有限个顶点后，分母不为零，可用紧致性。因此有限并上的下界存在。取整数 $C_{M,n}$ 严格大于其负值即可。

这里 $\widetilde F$ 通常不齐次，不能对其直接套原齐次 Euler 递推。应分别处理两项。

## 2. 对共同 period 系数的精确影响

当 $0\le t\le2n-1$ 时
\[
\int_{T_{\theta_a}}\frac{\widetilde F\,dxdy}{g^{t+1}}
=\int_{T_{\theta_a}}\frac{F\,dxdy}{g^{t+1}}
+C_{M,n}\int_{T_{\theta_a}}g^{2n-t-1}dxdy.
\]
额外项是代数单纯形矩。除以 $s_a$ 后，它是同一个有理多项式在 $X_a=2\cos\theta_a$ 处的值，故共同 period 系数完全不变，所有共轭仍兼容。

若 $t=2n$，额外项是 $C_{M,n}\operatorname{Cl}_2(\theta_a)$，共同系数增加 $C_{M,n}$，不能称其保持不变；不过增加量是已知的，仍可显式记账。

因此本原权重的变号不是一个绝对结构障碍。正化存在性与正化后能否得到优质逼近是不同问题。

## 3. 完整预算不能丢掉正化项

取 $k=2n-t-1\ge0$。由标准单纯形矩格，
\[
L_{2k+2}^2\,s_a^{-1}\int_{T_{\theta_a}}g^kdxdy\in\mathbb Z[X_a].
\]
所以整数 $C_{M,n}$ 不引入新的有理分母。若原代数系数的共同清分母理想为 $\mathfrak c$，新系数可由
\[
\mathfrak c\cap L_{4n-2t}^2\mathcal O_K
\]
同时清分母；任意原域整数关系方向的代数组合也可用此理想。这是有效清分母理想，不声称为真实最小分母。

然而 $C_{M,n}$ 的大小可能很大，额外代数矩也可能不小。这两者进入指定嵌入中的完整误差和其它嵌入的大小，不能因为它们没有新增未知 period 或没有新增系数分母而删去。此外，每个积分正仍不自动排除有理方向的相消：补充稿 §2 的严格指数率排序是针对 $H_L^{2n}$ 的特定正幂族，不能自动移植到 $n$ 依赖的 $\widetilde F$。

本补记只证明可正化及其完整代数接口，没有证明正化常数的合适高度或范数净量衰减。
