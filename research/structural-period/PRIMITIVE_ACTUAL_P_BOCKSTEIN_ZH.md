# 真实除 p 的系数 Bockstein：Frobenius 高位导数与两态降参

2026-10-01。全文通过独立逐式审定，见 [PRIMITIVE_ACTUAL_P_BOCKSTEIN_REVIEW_ZH.md](PRIMITIVE_ACTUAL_P_BOCKSTEIN_REVIEW_ZH.md)。本文与形式 ε-Smith 并列：前者是特征 p 参数形变，本稿是同一整数多项式算子在 Z_(p) 中实际除 p 的运算；二者不可互代。

## 0. 主结论

固定原 f=f_M∈Z[X] 首一，A=4−X²，F=Af，g=Xf−Af′，d=deg f+1。取好奇素数 p，使 Af mod p 平方自由且 p∤d。引入两个已明确规范的算子

\[
\mathcal T_{n,\delta}(Y)=F Y'
+(n+\tfrac12+\delta)A'fY
+(2n+1+\delta)Af'Y,
\qquad\delta\in\{0,1\}.
\tag{0.1}
\]

δ=0 正是原 circle 算子。写 n=ap+b，0≤b<p，h=(p−1)/2，令

\[
u=b+\tfrac12+\delta\in\mathbb F_p,\quad
v=2b+1+\delta\in\mathbb F_p,
\]

\[
\alpha=[-u]_p,\quad\beta=[-v]_p,
\quad Q_{b,\delta}=A^\alpha f^\beta,
\quad M_{b,\delta}=A^{p-1-\alpha}f^{p-1-\beta}.
\tag{0.2}
\]

依原整数 A、f 提升 Q。对 U∈F_p[Z] 任取系数在 Z_(p) 的 lift Ũ，置

Y=Ũ(X^p)Q_(b,δ)。

则 T_(n,δ)(Y) 的全部系数被 p 整除。以无根式系数算子

\[
\mathcal C\!\left(\sum_{i=0}^{p-1}a_i(X^p)X^i\right)=a_{p-1}(Z),
\quad\ell_{b,\delta}(B)=\mathcal C(M_{b,\delta}B),
\]

定义真正的系数 Bockstein

\[
\mathcal B^{\rm ar}_{n,\delta}(U)
=\ell_{b,\delta}\left(\frac{\mathcal T_{n,\delta}(Y)}p\bmod p\right).
\tag{0.3}
\]

这个运算良定义，且精确为

\[
\boxed{\mathcal B^{\rm ar}_{n,\delta}(U)
=F(Z)U'(Z)
+\left(\frac{\alpha+n+1/2+\delta}{p}A'(Z)f(Z)
+\frac{\beta+2n+1+\delta}{p}A(Z)f'(Z)\right)U(Z).}
\tag{0.4}
\]

其中含1/2的系数在 Z_(p) 中理解，两个除 p 都在约化前进行；其分子确被 p 整除。特别令

\[
\delta'=\mathbf1_{\{b+\delta>h\}},
\]

则有简洁的两态降参

\[
\boxed{\mathcal B^{\rm ar}_{n,\delta}=\mathcal T_{a,\delta'}
\quad\text{on }\mathbb F_p[Z].}
\tag{0.5}
\]

这是全参数恒等式，不来自有限计算。输入高位 U 的导数项不可省去：它来自真实导数 ∂_X(X^p)=pX^(p−1)。

## 1. 整格识别与 lift 独立性

对任意 δ，模 p 的算子可写为

T_(b,δ)=F(∂+uA′/A+vf′/f)。

Q′/Q=−uA′/A−vf′/f，所以 T_(b,δ)Q=0。Q 和 M 的各根重数小于p，均为 F_p[Z] 上本原向量。与 RESONANT_SMITH 的闭纤维证明相同，Af 平方自由时有整格正合列

\[
0\to\mathbb F_p[Z]\xrightarrow{U\mapsto U(X^p)Q}
\mathbb F_p[X]\xrightarrow{T_{b,\delta}}\mathbb F_p[X]
\xrightarrow{\ell_{b,\delta}}\mathbb F_p[Z]\to0.
\tag{1.1}
\]

具体地，MT_(b,δ)(B)=(MFB)′，故 ℓT=0；在 Af 非零处 gauge 到 derivative，在每个简单根处 gauge 到 u∂−m（0≤m<p），全部闭纤维 rank p−1。因此 (0.3) 正是整数两项复形约化后，由除 p 所得的 kernel→cokernel Bockstein。

若改变 Y 的 lift 为 Y+pZ₀，则 T(Y)/p 改变 T(Z₀)，模 p 后被 ℓ 杀掉。因此 (0.3) 不依赖 lift。特别不必把 Ũ 的任一具体提升误认成额外全局结构。

该 Bockstein 只要求 F_p-线性，**不是** F_p[Z]-线性的，因为原混合特征 T 不与乘 X^p 交换。这正是 (0.4) 中出现 U′ 的原因。

## 2. 实际计算，保留全部导数

在 Z_(p)[X] 中直接乘积微分：

\[
\frac{\mathcal T_{n,\delta}(U(X^p)Q)}p
=FQX^{p-1}U'(X^p)
+Q\left(\frac{\alpha+n+1/2+\delta}{p}A'f
+\frac{\beta+2n+1+\delta}{p}Af'\right)U(X^p).
\tag{2.1}
\]

每个括号系数 p 整，因为 α、β 的定义正是相应 residue 的负值。乘 M 后用 MQ=F^(p−1)：

- 导数项为 F^pX^(p−1)U′(X^p)，C 精确给 F(Z)U′(Z)
- C(F^(p−1)A′f)=A′(Z)f(Z)
- C(F^(p−1)Af′)=A(Z)f′(Z)

后两个等式由 C(A^(p−1)A′)=A′(Z)、C(f^(p−1)f′)=f′(Z)，再提出另一因子的 p 次幂得到。这证明 (0.4)，没有丢掉 n 的高位 a。

## 3. 两态转换的精确整数阈值

以下 u、v 临时取约化前的半整数/整数代表。

### δ=0

若 b≤h，

α=h−b，β=p−2b−1（在 b=h 时两者都为0）。

于是

(α+n+1/2)/p=a+1/2，
(β+2n+1)/p=2a+1。

若 b>h，

α=(3p−2b−1)/2，β=2p−2b−1，

所得两个系数为 a+3/2、2a+2。

### δ=1

若 b≤h−1，

α=h−b−1，β=p−2b−2，

所得两个系数仍为 a+1/2、2a+1。

若 b≥h，

α=(3p−2b−3)/2，β=2p−2b−2，

所得系数为 a+3/2、2a+2。b=p−1 时 β=0，公式仍成立，没有遗漏末位 carry。

因此四种情形统一为 δ′=1_(b+δ>h)，即 (0.5)。这同时核准了 δ=0 低位扇区是原整步对象、高位扇区是明确的半步对象；再从半步应用同一结论仍只落入这两种算子。

## 4. 对应权重与 relative period 空间

T_(n,δ) 的 exact 恒等式是

\[
(FY w_{n,\delta})'=\mathcal T_{n,\delta}(Y)w_{n,\delta},
\qquad
w_{n,\delta}=A^{n-1/2+\delta}f^{2n+\delta}.
\tag{4.1}
\]

所以 (0.5) 的两种低参圈权确为

\[
A^{a-1/2}f^{2a},\qquad
A^{a+1/2}f^{2a+1}.
\tag{4.2}
\]

第二种是第一种乘 Af，并非可以不加证明地重命名为原 period coefficient=1 的 primitive 权重。当前 (0.5) 只识别算子和整格 Bockstein，不会自动提供低参多项式的原 Hermite 端点约束。

对 general polynomial circle weight，角 primitive 可作原分解 Q=b+𝒟(P)。原完整三角形 period–log 公式含

(2−H_m−log(2−X_a))P(X_a)。

原 primitive 族因 f|P_n 把该整项精确杀掉；降参后的半步或任意 U 尚未证明仍有这些端点零。因此 triangle state 至少须保留：

1. 原各角的 Lobachevsky/dilogarithm period 坐标及其实际 b 系数
2. 各 log(2−X_a) 的端点系数 P(X_a)
3. 同一分解的代数项、harmonic/radial 项和弦边界数据

这些都在完整同对象分解中逐项确定，不能先丢掉 log 再宣布仍只含原 Λ。未知实数关系仍只在指定嵌入成立，不能通过 Galois 操作制造额外 period 关系。最终是否在原完整方向中抵消，需要实际 relative forcing/lift 的证明。

## 5. 形式 ε 与真实 p 的并列边界

形式 t=b+ε 时，X^p 真的是常数坐标，所以参数 Bockstein 是 F_p[Z]-线性的乘 −2g；其余核 F_p[Z]/g 承接 fixed-d 的临界值谱。

真实 Z_(p) 算子中，X^p 的导数只被 p 除一次，并非为零；实际 Bockstein 是 (0.4) 的 differential operator。两者不是相互矛盾，而是不同的变形方向；不能将 formal ε 的简单 Smith 因子直接翻译为原 raw 分母的一层。

两态闭合使“第一次真实除 p 后得到什么低参算子”完全明确。若要进一步递归计算 p^e lift 或整个 raw double/single copy，还须核对各层 lift 的比较、forcing、实际齐次次数、period/log 端点与所选原方向。形式上重复低参算子不自动等于完整 Bockstein spectral sequence 的所有高阶 differential。

本稿没有证明 nonkernel 一般密度、没有证明全方向配对非零，也没有改变现有有限处账本或主猜想状态。

## 6. 来源

圈 T_(n,0)、真实 Hermite 桥及完整 period–log 公式来自本项目已审的 EXACT_TRANSFER_AND_RESIDUE、CIRCLE_RELATIVE_FROBENIUS、LARGE_PRIME_PROFILE。同一 polynomial integral 的角 primitive 与端点数据全程保留。

Cartier 对数导数公式在 Katz 1970 Theorem7.2 的规范中成立；本稿只用可由 coefficient extraction 自足核对的公式。未把一般 p-curvature、generic Hasse–Witt 或 p-adic hypergeometric 文献当作本对象的非零分布定理。
