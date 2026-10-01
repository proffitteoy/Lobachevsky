# CT 联合域、最大 coefficient lattice 与全范数阈值：独立审读

2026-10-01。审读源：`BROWN_CT_FULL_NORM_AND_CONTENT_ZH.md`，SHA-256 `bde99aaeda078ee273035f8721950b73ba6381fdbaab30d874c532230a039f0c`。本稿逐项复核 §§1–7；其中高极点、外侧素数窗口与显示渐近常数另作独立并行核验，见 `BROWN_CT_ROW_CLEARING_AUDIT_ZH.md`。结论：全部显示命题在正文限定范围内成立。尚未得到真实 Smith 增长或联合域容量的严格负净量，不能由此推出任何未证的 period 独立性。

## 1. 同一矩阵与 CT 归一

最终函数基始终是

\[
f_{i,j}(R,V)=V^J R^iV^j,\quad 0\leq i,j\leq D,\quad N=(D+1)^2.
\]

令 \(h=i+k\)、\(n=2J+j+l\)。在两圆上直接展开得到

\[
\begin{aligned}
\int f_{i,j}(F_{CT})f_{k,l}(F_{CT})\frac{dt}{2\pi it}\frac{dz}{2\pi iz}
&=[t^{2n}](1+t)^{Ln+h}\,[z^n](1+z)^{2n}\\
&=\binom{Ln+h}{2n}\binom{2n}{n}=B_{(i,j),(k,l)}.
\end{aligned}
\]

这核定了 V 的因子 4、公共 shift 的指数 2J、两个绕数及所有归一常数。没有把双线性形式换成 Hermitian 形式。

积分式是有限 Laurent 多项式的常数项。因此 t 圆可替换成任何固定、分段光滑、避开 0、绕 0 指数为 1 的闭曲线，允许非单射参数化；保留参数化的积分测度及完整像即可。t=−1 即使位于曲线上也无 pole，因为使用的 R,V 次数全部非负。一般曲线的测度总变差由 \(\int |dt|/(2\pi|t|)\) 控制，z 单位圆的质量为 1。

## 2. 全部嵌入的复 Gram 与有限模块界

前置同对象评价已给出 \(\sigma(A)=G_\sigma-\Xi_\sigma B\)。这里 \(\Xi_\sigma\) 是经角和代数权运输重新定义的实 period；不能由指定嵌入的 \(\Xi_q=0\) 推断其为零。

在几何参数空间与 CT 参数空间的不交并上，取测度 \(\mu_\sigma\sqcup(-\Xi_\sigma\eta_{CT})\)，并在两部分使用同一组 f。其 Gram 正好为 \(\sigma(A)\)。推前到 C² 时可能有重叠或测度相消；用完整联合像与两个质量绝对值之和只会放大上界。没有漏掉混合 minor。

已重新阅读 Brown 正式版 §3.4 Proposition 3.5 的有限排列展开。相同证明对有限复测度成立：所有函数在所用紧像上有界，故有限测度 Fubini 合法，而且

\[
\det\left(\int f_i f_j\,d\mu\right)
=\frac1{N!}\int \det(f_i(x_j))^2\,d\mu^{\otimes N}.
\]

取总变差而不是 signed mass 或某个正性假设，得到正文 (Joint)。平方在取绝对值后成为 \(|\det|^2\)。其它嵌入无须 Gram 正定；主嵌入非退化由前置 signed Gram 定理独立保证。

固定 M、q 和各轮廓时，所有质量是与 D 无关的有限常数，因此其对数成本为 O(N)。同一列有限模块的 Vandermonde 不等式不要求模块嵌套。这里没有借用未经证明的 transfinite-diameter 极限。

一手文献：Francis Brown, *Mellin transforms, transfinite diameter and rational approximations of integrals*, 正式版 §§3.3–3.5，https://doi.org/10.1080/10586458.2026.2695605 。

## 3. 最大 fractional 格与 Smith 方向

设 S 为 K 上的矩形 stack \([A;B]\)。若 Sc=0，则原实嵌入下 \(Gc=Ac+\Xi_qBc=0\)，前置定号性迫 c=0。这不需假定 det A 或 det B 非零。选取一个非零满阶 minor 可知 \(\Gamma=S^{-1}(\mathcal O_K^{2N})\) 被包含在某个 fractional 满格中；它又包含某个整数倍的 \(\mathcal O_K^N\)。故确为满 fractional 格。

在固定整数基下记 \(n_0=rN\)、\(C_*=d_*\rho(S)\)。若

\[
UC_*V=\begin{bmatrix}\operatorname{diag}(s_1,\ldots,s_{n_0})\\0\end{bmatrix},
\quad U,V\text{ 为整数幺模矩阵},
\]

则令 c=Vy，有 \(s_i y_i\in d_*\mathbb Z\)。因此 Γ 的 Z 基为

\[
V\operatorname{diag}(d_*/s_i),
\]

其相对 covolume 恰为 \(\prod d_*/s_i\)。这里不能把分数方向反过来，也不能将所有 s_i 替换成 gcd(d_*,s_i)。后者才是另一个条件 \(c\in\mathcal O_K^N\) 下的小格 Λ 的公式。

矩形整数矩阵满阶 determinantal divisor 为 \(\prod s_i\)，所以正文的最大 minor gcd 表达式也正确。此量与清分母整数、整数基无关。Γ 是 \(\mathcal O_K\)-模，但无需在 \(\mathcal O_K\) 上自由；Z 格论证已经充分。由 Λ=Γ∩O^N 得 Γ⊃Λ，故 Δ≤I，允许 Δ<1。

在反设 \(\Xi_q=0\) 下，A=G 可逆，AΓ⊂O^N。实 Minkowski 空间中 A 的绝对 determinant 是 \(|\operatorname{Norm}\det A|\)，于是

\[
\Delta|\operatorname{Norm}\det A|
=[\mathcal O_K^N:A\Gamma]\in\mathbb Z_{\geq1}.
\]

同一空间的判别式 covolume 精确相消。Γ 只改变列系数的合法格，本式只收取一份 Δ；不能因 Gram 原来是二次形式而无故平方 Δ，也不能免费删除一个非幺模基变换的 determinant。

## 4. 真实充分阈值

在关系假设下，将上节正整数下界与所有嵌入的 (Joint) 相乘，得到正文 §4 的有限 D 充分条件。主嵌入可以删除 CT，恰因为该处关系值为零；其余嵌入一律保留。

令 e_D=DN。质量和 N! 的总成本为 O(N log N)=o(e_D)。因此正文的严格负 liminf 在一个无限子列上使完整显示上界趋于 0，与正整数矛盾。J(D)/D 有有限极限即可；不需指数函数或容量的极限存在。

这确为同一个 A、B、Γ 与全部嵌入的判据，不是不同族估计的拼接。但当前给出的仍是充分条件，未计算其左侧的真实主常数。

## 5. 安全清分母与 row-growth 的核验

重读前置高极点 Euler–Stokes 展开后，关键细节如下。

1. 本文分子在 z,w 坐标中为
\[
4^nR^iH_L^{2n}=(-1)^n(zw)^i(z^L-w^L)^{2n}.
\]
其系数本来为整数，故旧权 H_L^{2n} 中的 4^n 分母不应再收一次。乘 R^i 增加半次数至 m=Ln+i，但不增加非零 angular frequency；它们为 2Lh，0<|h|≤n。
2. Euler 展开的初始 simple-pole 系数为整数 \(\binom m{2n}\)，不需额外乘 L_(2n)。只有 boundary 系数需由 2L_(2n) 清除。simple-pole 代数余项由 L_(2m)^2 清，boundary 部分由 L_(2m)·2L_(2n) 清，后者整除 2L_(2m)^2。这就是 (EntryClear)；不是将整个旧 simple-pole 分母再乘第三份 LCM。
3. 对 good odd p、m<p≤2m，Euler 与 angular frequency 分母均为 p 单位。径向 simplex 的额外因子 2j+2 是小于 2p 的偶数，不能贡献 p；剩余 integration LCM 至多贡献一层。因此外窗去掉一份 p 合法。固定 p|2M 仍按未改的两层指数清除。
4. 对 good odd p，E(m) 的指数在 p≤2m<2p 时为 1，在 2m≥2p 时为 \(2\lfloor\log_p(2m)\rfloor\)，此前为 0；坏素数指数为原两层。它事实上非减，故 E(m) 还有整除链性质。正文只需逐素数支配，不依赖这个加强。
5. p-adic 检查可统一到每行最大 m 与 n。\(\alpha_a/\alpha\) 为原实圆分域的单位，\(\operatorname{Norm}\alpha=\Phi_M(1)\)，固定 ramified 成本保留为 \(2n\log\Phi_M(1)\)。

令行清分母为 δ_i，则 A(O^N) 位于 \(\bigoplus_i\delta_i^{-1}O\)。模 O^N 后像群大小给 \(I\leq\prod_i|\operatorname{Norm}\delta_i|\)，无需错误地把左行乘法理解成同一右列清分母。Δ≤I 后取得正文上界。

素数定理给 \(\log E(m)=3m+o(m)\)。利用正文两项精确求和，确得

\[
\limsup\frac{\log\Delta_D}{DN}
\leq(3rL+2\log\Phi_M(1))(2\kappa+3/2)+9r/2.
\]

这只是安全上界；它没有证明实际 Δ 达到该值，也没有排除大量共同 content。

## 6. 轮廓 minimax 与粗证书范围

对圆轮廓，z 相位给 \((1+z)^2/z\in[0,4]\)，故正文描述的相关二维像正确。L>2 时对 \((1+\rho)^L/\rho^2\) 求极小，得到 \(\rho=2/(L-2)\) 及 V 上确界 \(C_L=L^L/(L-2)^{L-2}\)。对任意固定合法 γ，由

\[
\binom{Ln}{2n}=\int_\gamma ((1+t)^L/t^2)^n\frac{dt}{2\pi it}
\]

取绝对值及 n 次根，再用 Stirling，得 \(\sup_\gamma|(1+t)^L/t^2|\geq C_L/4\)。取 z=1 即是同一 Vsup 下界。L=2 时取 C_L=4；趋于该下确界会使 R 范围增大。此结论只针对单一 Vsup。

主几何 rectangle 上，对 R、V 分别使用 monic Chebyshev 多项式，在每个变量的三角变换 determinant 为 1；保留共同 V^J 后，Hadamard 及次数和给

\[
\limsup\frac{2\log t}{DN}
\leq(2\kappa+1)\log S_*-\log16.
\]

原点中心 polydisc 给其余嵌入的显示常数 \(\log R_\sigma+(2\kappa+1)\log V_\sigma\geq0\)，仅因正文明确取 R_σ≥1、V_σ≥C_L≥4。不能从此推广到任意重新定中心的域或真实联合容量。

圆顶点方向极限给 \(S_*\geq L^2\cot^2(\theta_*/2)\)。由 Lθ_*∈πZ 和 θ_*<π，进一步有 \(S_*\geq L^2\tan^2(\pi/(2L))\geq\pi^2/4\)。因此该显示渐近证书至少为

\[
\frac92rL+\frac92r+\log(\pi^2/64)>0.
\]

这说明此特定 row-LCM + rectangle/原点 polydisc 渐近证书不能验证严格负阈值。它既不是实际 Δ 或容量的下界，也不是排除任意有限 D 的直接成功，更不是整个 Brown 方向的 no-go。

## 7. 审定范围

可发布：同一 target 矩阵的 CT 归一与全部嵌入联合复 Gram；最大 fractional Γ 的精确 Smith/covolume；范数正整数及有限/渐近充分条件；安全 row-growth 上界、单一 Vsup 轮廓 minimax、指定粗渐近证书失败。

仍未解决：真实 Γ 的全参数局部 Smith 增长、完整联合域的实际 Vandermonde 主项、两者结合的严格负净量。前置 signed Gram 非退化与 determinant 保留 target 变量，均不能替代这最后一步。

## 8. 审定状态版终读与冻结

2026-10-01。最终源 SHA-256 为 `0a64166cdd92d6c9b79a70080b3bc806f1775bbb3342f9fc1ca41009ad5f8e0b`。将首段审定状态及链接完整替回原待审句后，文件 SHA-256 精确回到本审读开头的 `bde99aaeda078ee273035f8721950b73ba6381fdbaab30d874c532230a039f0c`。故仅状态/链接变化，数学正文逐字未改；终版通过并冻结。
