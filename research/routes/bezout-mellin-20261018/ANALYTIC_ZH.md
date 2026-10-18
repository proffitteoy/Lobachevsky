# 线路② Bézout–Mellin：全阶解析余项与非零嵌入乘性渐近

日期：2026-10-18。研究草稿。固定原域、固定 $m=0$ 的原 Bézout–Mellin 商；原 MAIN 保持不变。本文给出解析侧的严格精化，**没有证明完整 scalar 分母上界，也没有证明 Milnor 猜想 B**。

## 1. 既有结果与本次新增范围

既有原稿 BROWN_BIVARIATE_FULL_SCHUR_RATE_ZH.md 已证明 $C_*=4\log2+16G_{\rm Cat}/\pi$、全部实嵌入的 Schur 行列式主率、末端链代表的迹界，以及按实际零周期嵌入数 $z(q)$ 计数的范数主率。这些均属于既有结果。

本次精化如下：

1. Chebyshev 节点双重对数和具有全阶有界余项及确定符号。
2. arcsine Schur 行列式具有全阶上界 $\log\det S_{\omega,n}\le-C_*n^2$，并有显式下界余项。
3. 原关系下的同一个 $b_n$ 具有显式有限阶上界；其中 $n\log n$ 的上界系数可取 $4-8/M$。
4. 非零周期嵌入的乘性误差为 $1+O_{M,q}(\log n/n)$，比旧稿的对数误差 $O(\log n)$ 更精确。
5. 原完全有理 $C_s$ 的对数误差降至 $O(\log n/n)$，另给一个仅需有理迹界的全阶上界。
6. 固定权的行列式主率可写成 $-C_*n^2+O_{M,q}(n\log n)$。这一余项由本文的乘积公式证明，没有从旧 $o(n^2)$ 直接升级。
7. 相应得到更弱的充分算术接口：同一子列上若完整分母对数不超过 $C_*n^2-(4-8/M+\varepsilon)n\log n$，即可反证原关系。这个算术接口仍未证明。

## 2. 原辅助数及一般分母量词

固定偶数 $M\ge4$、$K=\mathbb Q(\zeta_M+\zeta_M^{-1})$、$r=[K:\mathbb Q]$、非零整数方向 $q=(q_a)_{a\in I_M}$。记

$$
u_k=\frac{\zeta_M^k-\zeta_M^{-k}}{\zeta_M-\zeta_M^{-1}},
\qquad U_q(k)=\sum_aq_au_{ak},
\qquad \Xi_\sigma(q)=\sum_{k\ge1}\frac{\sigma U_q(k)}{k^2}.
$$

原 Bézout 正则化在同一个 $K$ 中给出 $G_q=R/D$、$S\in\mathcal O_K[t]$、正整数 $\lambda$，满足 $RS\equiv\lambda\pmod D$ 和每个实嵌入中 $\sigma S\ge1$。于是

$$
\rho_q=\frac{R^2S}{D}=\lambda G_q+H,
\qquad H\in\mathcal O_K[t].
$$

每个实嵌入的 $\rho_q$ 非负、有界、非零，零点仅有有限多个且阶数有限。这一构造覆盖每个固定偶 $M$ 与每个固定非零 $q$，不依赖已知的周期关系，也不需要扩域。所有正则化高度保留在实际矩阵和下文的 $A$ 中。

置 $X=x^M,Y=y^M$。在 $\mathcal P_{n,n}$ 中采用整可逆链基，其边界为 $1,X,\ldots,X^n,Y,\ldots,Y^n$，内部为 $(1-XY)\mathcal P_{n-1,n-1}$。令 $s=2n+1$，则同一个原代数矩阵与其正 Gram 矩阵在任意嵌入满足

$$
\sigma b_n=\frac{\sigma\Gamma_n}{\sigma\Delta_n}
=\det(S_{\sigma,n}-c_\sigma J),
\qquad c_\sigma=\lambda\Xi_\sigma(q).
$$

其中 $S_{\sigma,n}>0$ 是正 Gram 的实际 Schur 补，$J$ 将权差 $d$ 与 $-d$ 配对，$J^2=I$、$J^T=J$。仅指定嵌入的 $\Xi_{\rm id}(q)=0$ 被反设；其余周期按各自的收敛级数定义。

奇数原分母 $N$ 经原有 $\theta_N=T_N\theta_{2N}$、$T_N\in GL_r(\mathbb Q)$ 约化。非零有理关系经 $T_N^T$ 后仍非零，清分母得到以上整数 $q$。因此此处没有遗漏一般 $N$ 的量词；以下常数允许依赖固定 $M,q$，不要求在全部 $N,q$ 上统一。

## 3. 节点双重和的精确乘积及统一有界余项

令 $n\ge1$，并置

$$
\theta_i=\frac{(2i-1)\pi}{2n},
\qquad x_i=\frac{1+\cos\theta_i}{2},
\qquad \eta_i=\operatorname{arcosh}(2/x_i-1),
\qquad 1\le i\le n.
$$

定义 $I=-4\log2+8G_{\rm Cat}/\pi$ 与 $K_0=\pi^2/48+e^{-\pi}/(1-e^{-2\pi})$。对所有 $n\ge1$ 有

$$
\boxed{
0\le\sum_{i,j=1}^n\log(1-x_ix_j)-n^2I\le K_0.
}
$$

### 证明

移位首一 Chebyshev 多项式为 $p_n(t)=2^{1-2n}T_n(2t-1)$，其根为 $x_1,\ldots,x_n$。固定 $i$，利用 $T_n(\cosh\eta)=\frac12(e^{n\eta}+e^{-n\eta})$ 得

$$
\begin{aligned}
\prod_{j=1}^n(1-x_ix_j)
&=x_i^np_n(1/x_i)\\
&=\left(\frac{1+\sqrt{1-x_i}}2\right)^{2n}
(1+e^{-2n\eta_i}).
\end{aligned}
$$

此处使用精确恒等式 $x_ie^{\eta_i}=(1+\sqrt{1-x_i})^2$。$n=1$ 时，左侧为 $1-(1/2)^2=3/4$，右侧亦严格为 $3/4$，没有缺失 $2$ 的因子。

令 $g(\theta)=2\log((1+\sin(\theta/2))/2)$。求对数后求和给

$$
\sum_{i,j}\log(1-x_ix_j)
=n\sum_i g(\theta_i)+\sum_i\log(1+e^{-2n\eta_i}).
$$

直接微分得 $g''(\theta)=-1/[2(1+\sin(\theta/2))]$。所以 $g$ 凹且 $\lVert g''\rVert_\infty\le1/2$。中点公式误差与 Jensen 不等式共同给

$$
0\le n\sum_i g(\theta_i)
-\frac{n^2}{\pi}\int_0^\pi g(\theta)\,d\theta
\le\frac{\pi^2}{48}.
$$

又 $\eta(\theta)=2\operatorname{artanh}(\sin(\theta/2))$ 满足 $\eta(0)=0$、$\eta'(\theta)=\sec(\theta/2)\ge1$，所以 $\eta_i\ge\theta_i$。因而

$$
0\le\sum_i\log(1+e^{-2n\eta_i})
\le\sum_{i\ge1}e^{-2\pi(i-1/2)}
=\frac{e^{-\pi}}{1-e^{-2\pi}}.
$$

最后，$g(\theta)=4\log\cos(\theta/4-\pi/4)$，因此

$$
\frac1\pi\int_0^\pi g(\theta)\,d\theta
=\frac{16}{\pi}\int_0^{\pi/4}\log\cos t\,dt
=-4\log2+\frac{8G_{\rm Cat}}\pi=I.
$$

最后一个积分可先对 $\log\cos$ 的 Fourier 级数作 Abel 正则化再逐项积分。合并以上式子即证。

## 4. arcsine Schur 行列式的全阶界

令 $d\omega(X)=dX/[\pi\sqrt{X(1-X)}]$，$S_{\omega,n}$ 为同一链基、同一内部空间相对于 $\omega\otimes\omega$ 的 Schur 补。置

$$
C_*=4\log2+\frac{16G_{\rm Cat}}\pi.
$$

则对所有 $n\ge1$，

$$
\boxed{
-C_*n^2-2K_0-(2n+1)\log(1+16n^4)
\le\log\det S_{\omega,n}\le-C_*n^2.
}
$$

### 证明

arcsine 首一正交多项式的范数为 $h_0=1$、$h_j=2\cdot16^{-j}$（$j\ge1$）。设 $H_n$ 是次数小于 $n$ 的单项式矩矩阵，则 $\det H_n=2^{n-1}16^{-n(n-1)/2}$。

令 $P$ 为 $\mathcal P_{n-1,n-1}$ 的正交投影，$T$ 为乘 $XY$，$J_n$ 为乘 $X$ 的一变量 Jacobi 压缩。内部 Gram 在正交归一基中为

$$
C_n^{\rm orth}=P(I-T)^2P=A_n^2+E_n,
\quad A_n=I-J_n\otimes J_n,
\quad E_n=PT(I-P)TP\succeq0.
$$

有 $\operatorname{rank}E_n\le2n+1$、$\lVert E_n\rVert\le1$。$J_n$ 的特征值恰为第 3 节的 $x_i$，所以 $\det A_n=\prod_{i,j}(1-x_ix_j)$。此外

$$
\lambda_{\min}(A_n)=1-x_1^2
\ge1-x_1=\sin^2(\pi/(4n))\ge\frac1{4n^2}.
$$

由正秩扰动的特征值界得

$$
0\le\log\det C_n^{\rm orth}
-2\sum_{i,j}\log(1-x_ix_j)
\le(2n+1)\log(1+16n^4).
$$

原链换基整可逆；内部单项式到正交归一基的行列式费用为 $(\det H_n)^{2n}$。因此

$$
\det S_{\omega,n}
=\frac{(\det H_{n+1})^{2(n+1)}}
{(\det H_n)^{2n}\det C_n^{\rm orth}}.
$$

前两个因子的对数差精确等于 $-12n^2\log2$。代入第 3 节有符号余项，以及 $-12\log2-2I=-C_*$，即得全阶界。

## 5. 原对象的显式全阶上界

沿原 SCHUR_QUOTIENT_CERTIFICATE_ZH.md，令 $A=Z_*M^3\lVert q\rVert_1/64>0$，全部嵌入满足 $0\le\sigma\rho_q\le A$。arcsine 的一变量次数至多 $n$ 的再生核不超过 $2n+1=s$。因此对任意 $p\in\mathcal P_{n,n}$，

$$
\lVert p\rVert_{\mu_\sigma}^2
\le A\lVert p\rVert_\infty^2
\le As^2\lVert p\rVert_{\omega\otimes\omega}^2.
$$

Schur 补的变分式保持二次型次序，所以 $S_{\sigma,n}\preceq As^2S_{\omega,n}$。指定关系下有全部阶成立的上界 $0<b_n\le(As^2)^s e^{-C_*n^2}$。这一简单界还可利用 $M$ 的真实权重改进。

### 5.1 一变量权比较的显式改进

记 $\alpha=1/M\le1/2$、$d\mu_\alpha(X)=\alpha X^{\alpha-1}dX$。对次数至多 $n$ 的一变量多项式 $p$，取 $\delta=(n+1)^{-2}$。在 $[0,\delta]$ 上，

$$
\int_0^\delta p^2\,d\mu_\alpha
\le(2n+1)\delta^\alpha\lVert p\rVert_\omega^2
\le2(n+1)^{1-2\alpha}\lVert p\rVert_\omega^2.
$$

在 $[\delta,1]$ 上，密度比满足

$$
\frac{d\mu_\alpha}{d\omega}
=\pi\alpha X^{\alpha-1/2}\sqrt{1-X}
\le\pi\alpha\delta^{\alpha-1/2}.
$$

合并得对全部 $n\ge1$ 成立的二次型界

$$
\lVert p\rVert_{\mu_\alpha}^2
\le(2+\pi\alpha)(n+1)^{1-2\alpha}
\lVert p\rVert_\omega^2.
$$

对两个变量依次使用此界。原实际测度满足 $\mu_\sigma\le A(\mu_\alpha\otimes\mu_\alpha)$，故令

$$
L_{M,q}(n)
=A(2+\pi/M)^2(n+1)^{2-4/M},
$$

便有 $S_{\sigma,n}\preceq L_{M,q}(n)S_{\omega,n}$。因而在指定关系下，

$$
\boxed{
0<b_n\le L_{M,q}(n)^s e^{-C_*n^2}.
}
$$

其对数形式是

$$
\log b_n
\le-C_*n^2
+s\left[\log\bigl(A(2+\pi/M)^2\bigr)
+(2-4/M)\log(n+1)\right].
$$

特别地，

$$
\boxed{
\log b_n\le-C_*n^2+(4-8/M)n\log n+O_{M,q}(n).
}
$$

这里的正则化高度仍在 $A$ 中。没有把某个固定参数当成没有算术费用的参数。

### 5.2 同一个完全有理参考证书

原参考矩阵 $H=C_n\otimes C_n$ 对应 $\mu_\alpha\otimes\mu_\alpha$，满足 $S_H^{-1}=T_n$。因此

$$
\log\det T_n
\ge C_*n^2
-s\left[2\log(2+\pi/M)+(2-4/M)\log(n+1)\right].
$$

所以原来的完全有理量 $B_s=A^s/\det T_n$ 满足上述同一个显式上界。逐阶应用继续精确计算有理 $B_s$，不必把它换成更松的指数界。

## 6. 固定正权的双侧余项

为得到真实主率的下界，还须使用原固定权的有限阶零点性质。实际密度相对 arcsine 乘积测度的比为

$$
\frac{d\mu_\sigma}{d(\omega\otimes\omega)}
=c_M X^{1/M-1/2}Y^{1/M-1/2}
\sqrt{(1-X)(1-Y)}
\,\sigma\rho_q((XY)^{1/M}).
$$

由于原有理权无极点、非负且只有有限阶零点，这一密度可从下方用
$cX^aY^a(1-X)(1-Y)\prod_j|XY-t_j|^{b_j}$ 控制，其中指数为固定非负整数、$t_j>0$。

此有限乘积的低值集在 arcsine 乘积测度下的质量至多 $C\varepsilon^\delta$，某固定 $\delta>0$。端点短区间的质量为 $O(\sqrt\varepsilon)$；当 $XY$ 接近固定正 $t_j$ 时，先限制 $X\ge t_j/2$，再对 $Y$ 用短区间界。有限乘积的低值集用并集界处理。

选择 $\varepsilon=(n+1)^{-L}$，固定 $L$ 充分大，使该低值集的质量不超过 $1/(2s^2)$。再生核上界保证其承载的 $p^2$ 积分不超过总 arcsine 范数的一半。于是存在固定 $c,a>0$，使

$$
cn^{-a}\lVert p\rVert_{\omega\otimes\omega}^2
\le\lVert p\rVert_{\mu_\sigma}^2
\le As^2\lVert p\rVert_{\omega\otimes\omega}^2.
$$

先取 Schur 补，再取 $s$ 维行列式，并使用第 4 节的全阶界，得到

$$
\boxed{
\log\det S_{\sigma,n}
=-C_*n^2+O_{M,q}(n\log(n+1)).
}
$$

嵌入只有有限个，可以统一取固定常数。上面的 $O(n\log n)$ 由第 3 节乘积公式支持。

## 7. 非零周期嵌入的乘性渐近

本节采用已有末端链代表的迹界，改进行列式误差的估计。

沿同一条链加上内部差分，原边界代表可改为 $X^nY^k$（$0\le k\le n$）及 $X^kY^n$（$0\le k<n$）。边界 Schur 坐标保持，末端代表的 Gram 从上方控制 $S_{\sigma,n}$。因此

$$
\operatorname{tr}S_{\sigma,n}\le A\tau_M(n),
\quad
\tau_M(n)=\frac1{2Mn+1}
\left(\frac1{2Mn+1}
+2\sum_{k=0}^{n-1}\frac1{2Mk+1}\right)
=O_M\left(\frac{\log(n+1)}n\right).
$$

固定一个 $c_\sigma\ne0$ 的嵌入。置 $B_n=-JS_{\sigma,n}/c_\sigma$，则

$$
S_{\sigma,n}-c_\sigma J=(-c_\sigma J)(I+B_n),
\qquad
\lVert B_n\rVert_*=
\frac{\operatorname{tr}S_{\sigma,n}}{|c_\sigma|}.
$$

$\lVert\cdot\rVert_*$ 是奇异值之和；等式使用 $J$ 正交及 $S_{\sigma,n}>0$。当 $A\tau_M(n)\le|c_\sigma|/2$ 时，$\lVert B_n\rVert\le1/2$。$B_n$ 与实对称矩阵 $-S_{\sigma,n}^{1/2}JS_{\sigma,n}^{1/2}/c_\sigma$ 相似，所以其特征值 $\beta_j$ 为实数，且 $|\beta_j|\le1/2$；又 $\sum_j|\beta_j|\le\lVert B_n\rVert_*$。于是

$$
\left|\log\det(I+B_n)\right|
\le\sum_j\frac{|\beta_j|}{1-|\beta_j|}
\le\frac{2A\tau_M(n)}{|c_\sigma|}.
$$

尤其 $\det(I+B_n)>0$，且

$$
\boxed{
\sigma b_n=\det(-c_\sigma J)
\left(1+O_{M,q}\left(\frac{\log(n+1)}n\right)\right).
}
$$

$$
\boxed{
\log|\sigma b_n|
=s\log|c_\sigma|
+O_{M,q}\left(\frac{\log(n+1)}n\right).
}
$$

隐含常数允许依赖固定非零 $c_\sigma$。这里没有提供不依赖未知周期大小的有效起始阶。

若 $c_\sigma=0$，则 $\sigma b_n=\det S_{\sigma,n}>0$，对全部阶非零。若 $c_\sigma\ne0$，上式给充分大阶非零。因此对任意固定非零 $q$，无须预设关系，$b_n\ne0$ 对充分大的 $n$ 成立；在指定关系下，原来的全部阶 $b_n>0$ 继续成立。

## 8. 同一个完全有理全嵌入证书的精化

令 $c_0=\lambda(M/2)\lVert q\rVert_1>0$。原全嵌入界为

$$
C_s=\frac{\det(AI+c_0T_n)}{\det T_n}
=c_0^s\det\left(I+\frac A{c_0}S_H\right).
$$

参考末端代表给 $\operatorname{tr}S_H\le\tau_M(n)$。因此

$$
\boxed{
0\le\log C_s-s\log c_0
\le\frac A{c_0}\tau_M(n)
=O_{M,q}\left(\frac{\log(n+1)}n\right).
}
$$

这一式使用实际原 $C_s$，没有更换 scalar 商。

另外，原对称扰动估计给
$|\det(S_{\sigma,n}-c_\sigma J)|\le\det(S_{\sigma,n}+|c_\sigma|I)$。
正特征值的算术平均—几何平均不等式及迹界给全有理界

$$
\boxed{
|\sigma b_n|
\le\widetilde C_n
:=\left(c_0+\frac{A\tau_M(n)}s\right)^s
}
$$

对全部嵌入、全部 $n\ge1$ 成立。$C_s$ 本身满足 $C_s\le\widetilde C_n$，因为对 $c_0I+AS_H$ 应用同一不等式即可。因此 $\widetilde C_n$ 是便宜的有理替代界；原精确 $C_s$ 仍逐阶至少同样好。无需宣称取两者最小能进一步改进原精确界。

## 9. 全范数、真实分母与更弱的充分算术接口

记 $Z(q)=\{\sigma:\Xi_\sigma(q)=0\}$、$z(q)=|Z(q)|$。这一集合使用实际实周期值，没有把一个零关系作 Galois 传播。对充分大的 $n$，

$$
|N_{K/\mathbb Q}b_n|
=
\left(\prod_{\sigma\in Z(q)}\det S_{\sigma,n}\right)
\left(\prod_{\sigma\notin Z(q)}|\lambda\Xi_\sigma(q)|\right)^s
\left(1+O_{M,q}\left(\frac{\log(n+1)}n\right)\right).
$$

空乘积为 $1$。因此

$$
\log|Nb_n|
=-z(q)C_*n^2
+s\sum_{\sigma\notin Z(q)}\log|\lambda\Xi_\sigma(q)|
+O_{M,q}(n\log(n+1)).
$$

若 $z(q)=0$，误差可直接强化为 $O_{M,q}(\log n/n)$；若 $z(q)\ge1$，由非零整理想范数给

$$
1\le N\mathfrak d_K(b_n)|Nb_n|,
\qquad
\log N\mathfrak d_K(b_n)
\ge z(q)C_*n^2-O_{M,q}(n\log(n+1)).
$$

只使用指定关系和全部嵌入上界，并结合第 5、8 节的精化，可得更具体的必要下界

$$
\boxed{
\log N\mathfrak d_K(b_n)
\ge C_*n^2-(4-8/M)n\log n-O_{M,q}(n).
}
$$

因此足够的全局算术输入可以弱化为：

对每个固定可能关系方向，存在 $\varepsilon>0$ 及同一无界子列 $n_j$，使

$$
\boxed{
\log N\mathfrak d_K(b_{n_j})
\le C_*n_j^2-(4-8/M+\varepsilon)n_j\log n_j.
}
$$

此时合法完整证书 $\mathcal Q_n=N\mathfrak d_K(b_n)B_sC_s^{r-1}$ 满足
$\log\mathcal Q_{n_j}\le-\varepsilon n_j\log n_j+O_{M,q}(n_j)\to-\infty$，
与非零整理想范数下界矛盾。

这个接口允许分母的二次系数达到 $C_*$，比旧要求固定二次缺口的
$\log N\mathfrak d_K(b_{n_j})\le(C_*-\varepsilon)n_j^2$ 更弱。
**本文没有证明这个更弱的算术输入。**

真实分母仍严格为

$$
N\mathfrak d_K(\Gamma_n/\Delta_n)
=
\frac{|N\Delta_n|}
{N(\Gamma_n\mathcal O_K+\Delta_n\mathcal O_K)}.
$$

本文没有控制右侧的新素数、全部小素数、分歧分支或共同理想的无限阶大小。因此不能写成无条件完整证明。

此外，第 6 节表明：在同一固定空间及内部空间中，满足上述固定权条件的正则化的二次解析系数都恰为 $C_*$。更换一个固定正则化不能提高该主系数；它可以改变有限阶余项和真实算术费用。

## 10. 源文件与核验范围

原域构造、一般 $M,q$ 与完整商：

- experiments/results/2026-09-30-arithmetic-integration/REPORT_ZH.md，Git blob 62d1b932b066cead9a5708ae66a9a6dffce1dafc，§§2–4。
- proof/lemmas/01-rational-reduction.md，Git blob a0e5cc793236c52d804f0ce3302915de85008b06。

原精确主率、迹界、零嵌入计数及其独立复核：

- research/structural-period/BROWN_BIVARIATE_PERIOD_UNIT_SPACE_ZH.md，Git blob e1fe3c68e6f5be04657146a7b75870de3aa9f23b。
- research/structural-period/BROWN_BIVARIATE_FULL_SCHUR_RATE_ZH.md，Git blob 86a97c6a2334057cd77c4baa079f97bef89e019d。
- research/structural-period/BROWN_BIVARIATE_FULL_SCHUR_RATE_REVIEW_ZH.md，Git blob 96cee2c299a1b8ad7fea4ea2b956494f5e818c3b。

相同 scalar 商的应用核对与有理证书：

- research/structural-period/bezout-mellin-schur-20261003/PRIOR_SCHUR_RATE_COMPARISON_ZH.md，Git blob 0bdc26bf0865f50f30c5062d103924c4a35d7db6。
- research/structural-period/bezout-mellin-schur-20261003/SCHUR_QUOTIENT_CERTIFICATE_ZH.md，Git blob b6a5be13b2f42831cfb1066393c6a6c100791860。

全阶结论由正文证明。整合时另附有限精确验算及独立审读记录；有限验算不承担全阶量词，浮点数值不充当严格超越数不等式的证据。
