# 当前有限处预算下，全部固定 Ore 谱滤波的无限范围边界

同一原 moment/Ore 接口：[Dixon–Anderson](PRIMITIVE_DIXON_ANDERSON_ZH.md)、[精确可分离性](PRIMITIVE_ORE_SEPARABILITY_ZH.md)、[传递与residue](PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_ZH.md)、[显示证书边界](PRIMITIVE_FILTER_BUDGET_BOUND_ZH.md)、[通用目标模块](PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md)。目标系数存活与过滤误差最终非零须分别核准。

2026-09-30。独立续稿，已通过独立审读，见 [PRIMITIVE_FILTER_BUDGET_BOUND_REVIEW_ZH.md](PRIMITIVE_FILTER_BUDGET_BOUND_REVIEW_ZH.md)。结论只针对明确的 $3(R+1)[K:\mathbb Q]$ 有限处上界证书，不是最小分母范数的下界，也不否定新算术约分或不同权重。与旧无抵消估计的区别是：这里使用已审的**全部可能真实 signed 指数**，允许先作任意认证固定阶原域有理函数 shift 消去。

## 1. 每个 lobe 都有一个统一的正相位点

固定 $M$。全部 $f_M$ 根角、以及0与 $\pi$ 都落在 $\pi\mathbb Z/M$ 上。每条弦 lobe 的角端点也是其中两个相邻有效角，因此其宽度至少 $\pi/M$。

取任一弦 lobe 的角中点 $\phi$。对每个圈根角 $\psi_j\in(0,\pi)$，
\[
|\phi-\psi_j|\ge\frac{\pi}{2M},\qquad
\min\{\phi,\pi-\phi\}\ge\frac{\pi}{2M}.
\]
由于 $\sin u\ge2u/\pi$ 在 $0\le u\le\pi/2$ 成立，
\[
2\sin\phi\ge\frac2M,
\]
\[
|2\cos\phi-2\cos\psi_j|
=4\sin\frac{\phi+\psi_j}{2}\left|\sin\frac{\phi-\psi_j}{2}\right|
\ge\frac1{M^2}.
\tag{1.1}
\]
第一因子用 $\min(\phi,\pi-\phi)\ge\pi/(2M)$ 控制，第二因子用角差控制；不能只给第二因子的下界。

原三角形角满足 $\theta_a\le\pi-\pi/M$，该方向弦半径为
\[
r_\theta(\phi)=\frac{\cos(\theta/2)}{\cos(\phi-\theta/2)}
\ge\cos(\theta/2)\ge\sin\frac{\pi}{2M}\ge\frac1M.
\tag{1.2}
\]
于是对 $h=2y r^Rf(2x/r)$，在这个点
\[
h^2=r^{2(R+1)}(2\sin\phi)^2
\prod_{j=1}^R|2\cos\phi-a_j|^2
\ge4M^{-6R-4}.
\]
每条 lobe 的真实最大值因此满足
\[
\boxed{G_{a,b}\ge4M^{-6R-4}.}
\tag{1.3}
\]
另一方面，$|X-a_j|\le4$ 与 $4-X^2\le4$ 给每个圈峰
\[
M_i\le4\cdot16^R.
\]
所以**每一个**候选真实率都有统一下界
\[
\boxed{\frac{G_{a,b}}{M_i}\ge16^{-R}M^{-6R-4}.}
\tag{1.4}
\]
这不只控制原始最大的 $G/\mu_{\min}$。

## 2. 固定有理 shift 滤波不能创造新的更小指数

考虑任意固定 $M,q$ 和固定有限个 shifts，系数为 $c_j(n)\in K(n)$。要求 $\sum_jc_j(n)=1$，从而保留同一个原 period 组合。也可以从已审的 $L(\tau J)/(L\tau)$ 构造，但本节允许任何这种固定有限组合。

精确地，
\[
\sum_jc_j(n)J_{n+j}
=\frac1{\tau_n}
\left[\sum_jc_j(n)\frac{\tau_n}{\tau_{n+j}}S^j\right] (\tau J)_n.
\tag{2.0}
\]
由于固定 shift 的 $\tau_{n+j}/\tau_n\in\mathbb Q(n)$，清去方括号中系数的有理函数分母后，得到对 $(\tau J)_n$ 的多项式系数 Ore 作用，最后再除以非零多项式和 $\tau_n$。在 Mellin 侧，这是对原有限个 compact density blocks 作用固定阶多项式微分算子。

微分与多项式乘法不产生新的支撑端点。对每个原 $E$ 群，若没有被完全消去，其 endpoint Puiseux germ 只改变有限次幂；若有正端点接触项，它也只有同一个 $E^n$ 底数。0端项只影响有限初值。不同 $E$ 的指数不能靠多项式系数互相抵消。

所以只要过滤后的误差不是最终恒零，其真实指数仍属于已审有限集合
\[
\{G_{a,b}/M_i\}.
\tag{2.1}
\]
特别地 (1.4) 仍适用。这里不能把原族 Top 非零性直接继承给过滤族：**$L\tau\ne0$ 只保证 period 系数存活，另须认证 $L(\tau J)$ 最终非零。** 后者可用各剩余群的有限 jets 判据验证。

## 3. 对明确现有证书的无限验收

记 $d=R+1$、$r=[K:\mathbb Q]=\varphi(M)/2$。固定 shift 不改变已审有限处分母上界的指数常数 $3dr$，只多 $O(\log n)$ 项。

在指定关系假设下，对一个最终非零的过滤误差，记其真实率为 $\lambda_{\rm id}$。其它嵌入必须保留未消 period 主项，因此使用同一已有上界证书时，其指数写成
\[
\mathscr E=3dr+\log\lambda_{\rm id}
+\sum_{\sigma\ne\mathrm{id}}\max\{0,\log\lambda_\sigma\}.
\tag{3.1}
\]
若某个嵌入的过滤误差最终为零，可把那一项取0。该式从不假定未知 period 关系可共轭。

由 (1.4)
\[
\boxed{\mathscr E\ge3dr-(6R+4)\log M-R\log16.}
\tag{3.2}
\]
逐素数有 $\varphi(M)^2/M\ge1/2$：奇素数的每个因子至少1，唯一可能小于1的是 $2^1$ 给 $1/2$。于是
\[
r\ge\frac{\sqrt M}{2\sqrt2}.
\]
把 (3.2) 除以 $d$，再放宽得到
\[
\frac{\mathscr E}{d}\ge
\frac{3\sqrt M}{2\sqrt2}-6\log M-\log16.
\tag{3.3}
\]
右侧在 $M>128$ 严格递增。在 $M=4096$，用 $3/(2\sqrt2)>1$ 和 $\log2<7/10$，右侧严格大于
\[
64-72\cdot\frac7{10}-4\cdot\frac7{10}=10.8>0.
\]
因此
\[
\boxed{M\ge4096\Longrightarrow\mathscr E>0}
\tag{3.4}
\]
对上述**全部最终非零的固定阶原域有理 shift 滤波**成立，不取决于其精确消去了多少坏谱。

## 4. 此结论关闭与不关闭的范围

它关闭的是：只保持当前 $3dr$ 指数级有限处上界，然后希望靠对同一 primitive family 作固定 Ore 谱消去，使这套显示范数证书变为负值。在所有 $M\ge4096$，即使完整 signed 抵消被精确利用，该计划仍不够。

它不关闭：真正更小的分母理想或全部局部 gcd；不同的几何权重；阶数随 $n$ 增长、因而可能改变指数集合的构造；或能控制其它嵌入未消主项的不同论证。

(3.2) 是给定**上界证书数值**的下界，不是实际辅助数范数的下界，更不是一般猜想的反例。它指出新 signed/Ore 实线若要用于一般主猜想，必须同时改进有限处账目或权重规模，不能只依赖固定谱投影。
