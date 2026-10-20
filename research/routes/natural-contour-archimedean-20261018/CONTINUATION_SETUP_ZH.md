# 原对象、全部嵌入与整数范数原则

本节统一各篇的记号，补出接入原猜想所需的已知代数与 Fourier 桥梁。后面的新定理均作用于这里定义的原辅助数。

## 1. 原自然周期矩阵

固定 $N\ge3$，令
$I_N=\{1\le a<N/2:(a,N)=1\}$、$r=\varphi(N)/2$、
$\zeta=e^{2\pi i/N}$、$K_N=\mathbb Q(\zeta+\zeta^{-1})$。
对固定 $0\ne q\in\mathbb Q^{I_N}$，定义

$$
\nu_k=\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}}\in K_N,
\qquad U_q(k)=\sum_{a\in I_N}q_a\nu_{ak},
\qquad S_j(t)=\sum_{k=1}^{t}\frac{U_q(k)}{k^j}.
$$

$U_q$ 是非零的零均值 $N$ 周期序列。非零性可由不同正弦频率的离散 Fourier 独立性得到。
原矩阵 $A_n\in M_n(K_N)$ 的下标是 $0\le i,j<n$，元素为

$$
(A_n)_{ij}=\begin{cases}
-S_2(Ni),&i=j,\\
\big(S_1(Nj)-S_1(Ni)\big)/(N(j-i)),&i\ne j.
\end{cases}
\tag{1}
$$

特别地，原点元素恒为零。这里没有删除首行、首列，没有用新的小行列式替换原辅助数 $\alpha_n=\det A_n$。

对每个实嵌入 $\sigma:K_N\hookrightarrow\mathbb R$，只对代数系数作共轭，定义

$$
\xi_\sigma=\sum_{k\ge1}\frac{\sigma(U_q(k))}{k^2},\qquad
\mathcal M_{\sigma,n}(i,j)=\sum_{k\ge1}
\frac{\sigma(U_q(k))}{(k+Ni)(k+Nj)}.
$$

这些级数绝对收敛。周期平移与部分分式分解给精确身份

$$
\boxed{\sigma(A_n)=\mathcal M_{\sigma,n}-\xi_\sigma I_n.}
\tag{2}
$$

对角线上使用 $\sum u(k)/(k+Ni)^2=\xi-S_2(Ni)$；非对角线上使用
$((k+Ni)(k+Nj))^{-1}=((k+Ni)^{-1}-(k+Nj)^{-1})/(N(j-i))$。
一次分母的级数由零均值周期性按 Dirichlet 意义收敛，平移仍成立。

采用 $\Lambda(\theta)=-\int_0^\theta\log|2\sin t|dt$，其绝对收敛 Fourier 级数给

$$
\xi_{\mathrm{id}}=rac2{\sin(2\pi/N)}
\sum_{a\in I_N}q_a\Lambda(\pi a/N).
\tag{3}
$$

因此，假定目标有理关系成立时，指定实嵌入的 $A_n$ 等于分析矩阵 $\mathcal M_n$。式 (3) 没有允许把未知超越周期当作代数数作 Galois 共轭。

## 2. 完整 regulator 保证至少一个周期嵌入不为零

这一已知桥梁来自原仓库的 [完整 regulator 报告](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md)。为便于独立阅读，下面给出证明。

令 $d(a)=\sum_{k\ge1}\sin(2\pi ak/N)/k^2$，并在 $I_N$ 上定义 $R_N=(d(ab))_{a,b}$。实嵌入 $\sigma_b$ 对应 $\zeta\mapsto\zeta^b$，故

$$
\xi_{\sigma_b}=\frac{(R_Nq)_b}{\sin(2\pi b/N)}.
\tag{4}
$$

在单位群 $G_N$ 上取任意奇 Dirichlet 特征 $\chi$，令其本原诱导特征为 $\chi^*$，导子为 $f\mid N$，并记 $M=N/f$。
对额外的素数条件作包含排除，Gauss 和给

$$
\sum_{a\in G_N}\chi(a)d(a)
=-\frac{i\tau(\chi^*)}{M}L(2,\overline{\chi^*})
\prod_{\substack{p\mid N\\p\nmid f}}(1-p\chi^*(p)).
\tag{5}
$$

具体地，对 $D=\prod_{p\mid N,p\nmid f}p$ 的每个因子 $d$，先令 $a=db$。
相应有限指数和只在 $M/d\mid k$ 时不为零，值为
$(M/d)\chi^*(d)\tau(\chi^*)\overline{\chi^*}(k/(M/d))$。
再对 $k^{-2}$ 求和得到式 (5)；奇性把正弦和变成 Gauss 和的 $1/i$ 倍。

各因子均不为零。并且 $|\tau(\chi^*)|=\sqrt f$、
$|L(2,\overline{\chi^*})|\ge\prod_p(1+p^{-2})^{-1}=\pi^2/15$，所以式 (5) 的绝对值至少为
$\pi^2 f^{3/2}\prod_{p\mid N,p\nmid f}(p-1)/(15N)$。
奇导子满足 $f\ge3$，从而这个下界至少是 $\pi^2\sqrt3/(5N)$。

把 $q$ 奇延拓到 $G_N$。有限群上的 Fourier 变换将矩阵 $(d(ab))$ 化为这些乘子再复合一个反演置换；限制到半群代表 $I_N$ 后，乘子除以 $2$。因此

$$
\boxed{\|R_Nq\|_2\ge\frac{\pi^2\sqrt3}{10N}\|q\|_2.}
\tag{6}
$$

式 (4)、(6) 保证至少存在一个固定嵌入满足
$|\xi_\sigma|\ge\pi^2\sqrt3\|q\|_2/(10N\sqrt r)>0$。
这只排除了所有嵌入的周期同时为零，并未排除某一个指定实嵌入的周期为零；因此它没有直接证明 Milnor 猜想 B。

## 3. 真正需要闭合的整数范数

对 $0\ne\alpha\in K_N$，记
$\mathfrak d(\alpha)=\{x\in\mathcal O_{K_N}:x\alpha\in\mathcal O_{K_N}\}$。
则 $\mathfrak d(\alpha)$ 是整分母理想，$(\alpha)\mathfrak d(\alpha)$ 是非零整理想。因此

$$
\boxed{N\mathfrak d(\alpha)\prod_\sigma|\sigma(\alpha)|
=N\big((\alpha)\mathfrak d(\alpha)\big)\in\mathbb Z_{\ge1}.}
\tag{7}
$$

原路线必须在同一非零 $\alpha_n=\det A_n$ 上，使式 (7) 左端小于 $1$。只估计一个实嵌入、只核算部分素数，或者把真实分母的下界当作可用上界，都不能完成此步骤。

原 [全有限处报告](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/n12-full-certificate-20261013/REPORT_ZH.md) 的 $N=12$ 完整费用上界为 $\log N\mathfrak d(\alpha_n)\le(145/6)n^2+o_q(n^2)$。
原 [全阶局部块报告](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/natural-rational-kernel-20261018/GENERAL_BLOCKS_READABLE_ZH.md) 对可能关系方向证明了 $\liminf n^{-2}\log N\mathfrak d(\alpha_n)\ge48/13$。
本轮保持这两种界的方向不变。

