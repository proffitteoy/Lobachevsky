# 该反对称量子乘积的模性异常：单个周期关系不能消去全部异常

日期：2026-09-30。本文处理 `QUANTUM_RADIAL_BRIDGE_ZH.md` 中**同一个** Ψ_q，不改换为别的 Nahm 和。结论只排除通过该乘积的模性来取得有限处下降的直接接法，不证明或反证 Milnor 猜想。

## 1. 精确局部异常

固定偶数 M≥4、I、非零整数 q、θ_a=2πa/M，令

\[
G_q(s)=\sum_{a\in I}q_a
\{\log(1-e^{i\theta_a}e^{-s})-
\log(1-e^{-i\theta_a}e^{-s})\}.
\]

各 log 在 s=0 附近由正实径向分支确定，故 G_q 是局部解析函数。直接求导得

\[
\boxed{G_q'(s)=i\sum_a\frac{q_a\sin\theta_a}{\cosh s-\cos\theta_a}.}\tag{1}
\]

所以 G_q′ 是 s 的偶函数，G_q−G_q(0) 为奇函数。

对任意固定 J，Euler–Maclaurin（保留足够项）给

\[
\log\Psi_q(e^{-t})
=-\frac M t\sum_aq_a
\{\operatorname{Li}_2(\zeta^a)-\operatorname{Li}_2(\zeta^{-a})\}
+\frac M2G_q(0)
-M\sum_{j=1}^{J}\frac{B_{2j}}{(2j)!}
G_q^{(2j-1)}(0)t^{2j-1}
+O_{M,q,J}(t^{2J+1}).\tag{2}
\]

B_{2j} 为 Bernoulli 数，均非零。式(2)是每个固定阶的渐近展开，不宣称它收敛。

原实关系仅消去第一项 1/t。额外乘 w^c（即在 t 变量乘 e^{-ct}）只能改变一次项。

## 2. 有限深度内必有剩余高阶异常

### 定理 1（全 M、全非零 q）

在 t³,t⁵,…,t^{2r+1} 中，至少有一个在式(2)中具有非零系数，r=|I|。因此即使原周期关系成立，而且任意选择 c 去消除线性项，仍不能消除全部幂级数异常。

**证明。** 写

\[
H(X)=i\sum_a\frac{q_a\sin\theta_a}{X-\cos\theta_a},
\quad G_q'(s)=H(\cosh s).
\]

H 的分母为 r 个互异线性因子乘积，分子次数≤r−1，且这些因子在 X=1 非零。

反设 G_q^{(3)}(0),G_q^{(5)}(0),…,G_q^{(2r+1)}(0) 全为零。因为 G_q′ 偶，便有

\[
H(\cosh s)-H(1)=O(s^{2r+2}).
\]

由 cosh s−1=s²/2+O(s⁴)，H(X)−H(1) 在 X=1 有至少 r+1 阶零点。但其分子次数≤r，所以只能恒零。H 在无穷远趋零，故 H≡0。取各简单极点的留数，得 q_a sinθ_a=0。所有 θ_a∈(0,π)，于是 q=0，矛盾。Bernoulli 因子非零，故(2)中确有一个所列异常项非零。证毕。

## 3. 不能直接成为有限指数模函数

### 定理 2

对任意非零 q，不存在复常数 c，使

\[
f(\tau)=e^{2\pi i c\tau}\Psi_q(e^{2\pi i\tau})
\]

成为上半平面的权零模函数，相对于 SL₂(Z) 的某个有限指数子群，并且在 cusp 0 亚纯。

**证明。** 这样的模函数在 cusp0 有有限宽度 Fourier 展开。沿 τ=it/(2π)，取非零首项并取连续对数，必为

\[
\log f(it/(2\pi))=A/t+C+O(e^{-b/t}),\quad b>0.\tag{3}
\]

允许 cusp 的零点或极点只改变 A；允许有限阶 multiplier 只改变宽度和常数。若原实关系成立，A进一步为零，但不是论证所必需。

另一方面，乘 e^{2πicτ} 只给式(2)添加−ct。由定理1，至少一个 t³,…,t^{2r+1}项非零，这与(3)及渐近展开的唯一性矛盾。证毕。

该结论甚至没有使用原周期关系。它指出**这个特定反对称乘积不具有所需模性**；不能把它与配对相乘的 Siegel/Jacobi 模单位混为一谈。这里的除法配对保留了非模异常。

### 推论：有限代数扩张也不能修复这一 cusp 异常

定理2同样排除 f 代数于一个权零模函数域，条件是该域的元素在 cusp0 亚纯。因为其局部系数是 cusp 参数 q₀ 的收敛 Laurent 级数，Newton–Puiseux 定理使代数扩张中的非零分支具有 q₀^{a/b} 乘非零解析单位的形式。沿虚轴取 log 仍只有 A/t+C+O(e^{−b′/t})，不能容纳定理1的高阶幂项。

这里必须保留“系数域在 cusp0 亚纯”的条件；不允许具有任意本性 cusp 奇点的函数域。此结论也不排除量子模形式或非全纯完成。

## 4. 对跨实现桥梁的影响

`QUANTUM_RADIAL_BRIDGE_ZH.md` 已从原关系推出无限根单位点的实际径向极限，且 CGZ 使其 Kummer 次数等于对应素数 ℓ。CGZ 在 Nahm 和中通过模性取得的“固定次幂下降”不能移植到这里，因为定理2排除了该乘积本身的这类模性。

因此这条尝试现在留下准确分界：

- 已得到：原关系取消一个 leading dilogarithm action；有真实代数径向常数；该常数与有限 Kummer 检测器相连
- 已排除：该反对称乘积乘一个简单 w^c 后自动成为权零有限指数模函数；由此取得统一下降
- 尚可能但未证明：某种额外完成项、不同但保持同一 Bloch 类的模对象，或独立的算术下降机制

不能仅靠补上任意非全纯/指数完成项来宣称解决：必须证明完成项的算术性、全部变换律和有限处下降，并保证没有把待证周期关系作为隐含输入。

## 5. 证据边界

全 M 结论由有理函数的极点及次数论证给出，不需要数值或参数扫描。Euler–Maclaurin 用于每个固定有限阶，因此无需假设全渐近级数收敛。模 cusp 展开的使用限定为亚纯的权零模函数；不排除量子模形式、非全纯完成或其他变换行为。

外部方法对照：CGZ arXiv:1712.04887v3 §7.3 的 Theorem7.5 使用模性提供精确变换关系和固定次幂下降；本稿不把该定理应用于 Ψ_q。https://arxiv.org/html/1712.04887v3#S7.SS3

## 附录 A：Zhang 的精确 S 型变换保留了什么

本附录合并独立核查的精确变换，补充正文的有限阶异常证明。设 τ∈H，w=e^{2πiτ}，w*=e^{−2πi/τ}，α_a=a/M。Changgui Zhang 的 Theorem3.2（arXiv:1112.4979v1，PDF第6页，式(14)）分别用于 ±α_a；其条件 α/τ 不落在非正实轴，对这里的实非零 α 和 τ∈H 成立。

用与正文不同的记号记 Gamma 余项

\[
\mathcal G(\tau,\alpha)=
-\log\Gamma(1+\alpha/\tau)
+(\alpha/\tau+1/2)\log(\alpha/\tau)
-\alpha/\tau+\tfrac12\log(2\pi).
\]

再令 P=P⁻ 为该文式(9)–(11)的解析拼接：

\[
P_d(\tau,\alpha)=\int_0^{\infty e^{id}}
\frac{\sin(\alpha u/\tau)}{e^{iu/\tau}-1}
\left(\cot(u/2)-\frac2u\right)\frac{du}{u},\quad-\pi<d<0.
\]

先在原文规定的收敛扇区使用积分，再依照原文延拓；不可随意换成穿过极点的直线积分。P 在 α 上为奇函数。

记

\[
\mathscr A_q=M\sum_aq_a(\operatorname{Li}_2(\zeta^a)-\operatorname{Li}_2(\zeta^{-a})),
\quad\varepsilon_q=(-1)^{\sum_aq_a(a-M/2)}.
\]

两次单因子公式相除给出

\[
\boxed{\Psi_q(e^{2\pi i\tau})=
\varepsilon_q\exp\left(\frac{\mathscr A_q}{2\pi i\tau}\right)
\mathscr D_q(\tau)\exp\bigl(\mathscr B_q(\tau)\bigr),}\tag{A1}
\]

\[
\mathscr D_q(\tau)=\prod_a
\left(\frac{((w^*)^{1-\alpha_a};w^*)_\infty}
{((w^*)^{1+\alpha_a};w^*)_\infty}\right)^{Mq_a},
\]

\[
\mathscr B_q(\tau)=M\sum_aq_a
\left[\mathcal G(\tau,\alpha_a)-\mathcal G(\tau,-\alpha_a)
+2P(\tau,\alpha_a)\right].\tag{A2}
\]

(w*)^b 始终解释为 exp(−2πib/τ)。这不是声称 𝒟_q=Ψ_q(e^{−2πi/τ})；S 将根相位特征变成分数平移特征。

关键是反对称比值中的 P 变成 **2P**，并未相消。原关系恰好消去 𝒜_q，留下完整的(A2)。沿虚轴 𝒟_q=1+O(e^{−c_M/t})，故正文证明的高阶 t 异常确实属于未消去的(A2)，不会被双 nome 乘积抵消。

最简单的对称化虽可消去这类异常，却同时把 Bloch 符号 [ζ^a]−[ζ^{-a}] 改成 [ζ^a]+[ζ^{-a}]=0（有理 Bloch 群中）。因此它没有保留原问题的非零反对称类，不能从对称模单位的下降返回原类。若选择非全纯、Gamma 或其他完成项，则必须另证其算术性及有限处下降，不能仅靠形式变换抵消异常。

来源及版本：Changgui Zhang, *On the modular behaviour of the infinite product (1−x)(1−xq)(1−xq²)…*, C. R. Math. 349 (2011), 725–730，DOI 10.1016/j.crma.2011.06.019；期刊在线2011-07-01，预印本v1上传2011-12-21。实际核对 Theorem3.2、式(9)、(12)、(14)、(18)。https://arxiv.org/pdf/1112.4979v1 ；https://www.numdam.org/articles/10.1016/j.crma.2011.06.019/

### 独立核查记录

2026-09-30：独立核查通过径向常数的2ℓ次幂恒等式、CGZ非平凡类的素数次数结论、正文有理函数有限深度证明及有限代数扩张的Puiseux论证。相应修订明确了“指定复嵌入的调节子坐标”而不是全调节子向量；有限代数扩张结论明确要求基础模函数域在 cusp0 亚纯。Zhang 精确式另与原文公式逐项核对。
