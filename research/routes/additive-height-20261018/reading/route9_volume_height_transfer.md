# 实际体积滤波对象的全共轭平均高度定理

> 阅读维护：2026-10-20。来源：[逐字节原件](../route9_volume_height_transfer.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026 年 10 月 18 日。本文固定仓库提交 c1415b65b05e3f5e670587fd0ad5226419b377ad，迁移对象为[体积变换报告](https://github.com/proffitteoy/Lobachevsky/blob/c1415b65b05e3f5e670587fd0ad5226419b377ad/research/routes/volume-transforms-20261013/REPORT_ZH.md) §§3.2–3.3、4.4–4.5 的同一个 $\Gamma_{n-1,p}$ 与 $Z_{n,p}$。没有把固定 $n$ 的隐含常数用于增长的 $n$。

## 1. 假设与对象

$N\ge4$ 为偶数，$q\in\mathbb Z^{I_N}$ 非零。令
$e_a=aq_a$、$A=\sum_a|e_a|$、$n=2^s$、$M=2nN$、
$R_n=\sum_{r=1}^n|w_r|$，其中 $w_r$ 是仓库的整数 Bernoulli 滤波权。
置 $t_r=r/(2n)$。
$p$ 为满足

$$
p>\max I_N,\quad p\nmid M,\quad p\equiv\pm1\pmod{2n}
$$

的奇素数。原对象是

$$
F_{p,a}(t)=
\frac{\prod_{k=0}^{p-1}
2\sin\!\frac{\pi a(k+t)}{Np}\,
2\sin\!\frac{\pi a(k+1-t)}{Np}}
{2\sin(\pi t)},\quad
\alpha_p(t)=\prod_aF_{p,a}(t)^{e_a},
$$

$$
\Gamma_{n-1,p}=\prod_{r=1}^n\alpha_p(t_r)^{w_r},
\qquad Z_{n,p}=\Gamma_{n-1,p}^{\varepsilon_n}.
$$

$\varepsilon_n$ 按仓库的实际二进赋值选取，使 $Z_{n,p}$ 整。
环境实域为 $L=\mathbb Q(\zeta_{Mp})^+$，其次数精确为

$$
d=[L:\mathbb Q]=\frac{\varphi(M)(p-1)}2.
$$


## 2. 显式平均高度定理

置

$$
\mathcal K(M,N,p)=
3\log M+
\frac{2Np}{p-1}\mathcal H_{(p-1)/2}
\bigl(\mathcal H_{p-1}+\log M+\pi+1\bigr).
$$

则

$$
\boxed{h(Z_{n,p})\le A R_n\,\mathcal K(M,N,p).}
\tag{1}
$$

这是对所有上述 $N,n,p,q$ 同时成立的显式估计。因此可写为

$$
h(Z_{n,p})
=O\!\left(A R_n N\log p\,(\log p+\log(nN))\right)
$$

而绝对隐含常数与 $n$ 无关。式 (1) 使用了同一个 $Z_{n,p}$ 的已经证明的整性，故有限处贡献为零。

### 2.1 带固定单位根相位的离散对数核

设 $\eta\ne1$ 是 $M$ 次根，$(M,p)=1$，定义
$g_\eta(r)=\log|1-\eta\zeta_p^r|$。
所有值均有限。未规范化 Fourier 变换满足

$$
\widehat g_\eta(0)=\log|1-\eta^p|.
$$

对 $1\le m<p$，令 $x=m/p$、$z=\eta^p$、
$S_x(z)=\sum_{k\ge0}z^k/(k+x)$（Abel 值），则

$$
\widehat g_\eta(m)
=-\frac12\left(\eta^mS_x(z)
+\overline\eta^{\,p-m}S_{1-x}(\overline z)\right).
$$

这是 $\log|1-\rho\eta\zeta_p^r|$ 的绝对收敛级数经离散正交性后令 $\rho\uparrow1$ 所得。

分离第一项，并比较 $\sum_{k\ge1}z^k/(k+x)$ 与 $-\log(1-z)$：

$$
|S_x(z)|\le x^{-1}+|\log(1-z)|+1.
$$

因为

$$
\sum_{k\ge1}\left|\frac1{k+x}-\frac1k\right|
=\sum_{k\ge1}\frac{x}{k(k+x)}
\le\sum_{k\ge1}\frac1{k(k+1)}=1.
$$

$z$ 是非平凡 $M$ 次根，故 $|1-z|\ge4/M$、
$|1-z|\le2$，从而
$|\log(1-z)|\le\log M+\pi$。
所以

$$
\boxed{
\frac1p\sum_{m=1}^{p-1}|\widehat g_\eta(m)|
\le\mathcal H_{p-1}+\log M+\pi+1,
\qquad
|\widehat g_\eta(0)|\le\log M.
}
\tag{2}
$$


### 2.2 对相对共轭平均

固定 $u\in(\mathbb Z/M\mathbb Z)^\times$，让模 $p$ 的 Galois 分量
$v\in(\mathbb Z/p\mathbb Z)^\times$ 变化。
以 CRT 写 $\zeta_{Mp}=\zeta_M^c\zeta_p^d$，
$c=p^{-1}\pmod M$、$d=M^{-1}\pmod p$。

每一个正弦的模可写成弦
$|1-\zeta_{Mp}^{a(2nk+r)}|$ 或
$|1-\zeta_{Mp}^{a(2nk+2n-r)}|$。
把 $0\le k<p$ 按 $k=s+N\ell$ 分成 $N$ 个区间。
在每个区间，模 $M$ 的分量变成一个固定的 $\eta\ne1$；
模 $p$ 的分量是

$$
\zeta_p^{v(a\ell+b_s)}.
$$

$\eta\ne1$ 来自 $1\le r\le n$、$2n\nmid r$ 以及
$(a,M)=1$。后者在 $N$ 偶、$n$ 为二次幂时对全部活跃 $a$ 成立。

对长度 $J_s$ 的区间使用式 (2)。非零 Fourier 模式出现平移后的 Dirichlet 核，平移因子模长为 $1$；$v\mapsto mav$ 置换非零剩余类。因此每段的非零频率平均至多

$$
\frac p{p-1}\mathcal H_{(p-1)/2}
(\mathcal H_{p-1}+\log M+\pi+1).
$$

零频率费用为 $(J_s/p)\log M$。
$N$ 段长度和为 $p$，所以一个完整等差数列的零频率费用总计至多 $\log M$。

两个正弦等差数列的费用合计至多

$$
2\log M+\frac{2Np}{p-1}\mathcal H_{(p-1)/2}
(\mathcal H_{p-1}+\log M+\pi+1).
$$

固定正弦分母在任何基准共轭下的对数绝对值至多
$\log(2n)\le\log M$。
故对每个节点 $r$，

$$
\frac1{p-1}\sum_v
\left|\log|\sigma_{u,v}\alpha_p(t_r)|\right|
\le A\mathcal K(M,N,p).
$$


乘上 $|w_r|$ 求和，再对 $u$ 平均，得到

$$
\frac1d\sum_{\sigma:L\hookrightarrow\mathbb R}
|\log|\sigma Z_{n,p}||
\le A R_n\mathcal K(M,N,p).
$$

实域平均与完整圆分域的共轭平均一致。由于 $Z_{n,p}$ 是非零代数整数，
其高度只有无限处正部，因此得到式 (1)。

## 3. 新预算对应的实际整数范数证书

仓库在原关系 $\Xi=0$ 下给出

$$
\delta_{n,p}=\frac{32ApR_n}{3n(4p^2)^n},
\qquad
0<|Z_{n,p}-1|\le e^{\delta_{n,p}}-1.
$$

若只用这一个指定小因子，对其余共轭使用高度，新的充分证书为

$$
\boxed{
(e^{\delta_{n,p}}-1)\,2^{d-1}
\exp\!\left(d A R_n\mathcal K(M,N,p)\right)<1.
}
\tag{3}
$$

这已经把旧的线性 $p$ 高度费用替换为全部共轭平均的对数平方费用。

但式 (3) 的左端作为这个显示上界仍然严格大于 $1$。
证明可用很粗的数值不等式完成，且不涉及实际高度的下界：
$M=2nN$、$n$ 为二次幂、$N$ 偶，给出
$\varphi(M)\ge2n$，故 $d\ge n(p-1)$。
$p\ge3$ 时 $\mathcal H_{(p-1)/2}\ge1$、
$\mathcal H_{p-1}\ge3/2$，所以

$$
d A R_n\mathcal K(M,N,p)\ge3Nnp\ge12np.
$$

此外 $e^\delta-1\ge\delta$。因此该左端的对数不小于

$$
12np+\log\frac{32ApR_n}{3n}
-n\log(4p^2)+(d-1)\log2.
$$

利用 $A R_n\ge1$、$\log n\le n$、
$12p>\log4+2\log p+1$（$p\ge3$），此式严格为正。

这只排除了式 (3) 这个“一个指定小量加其余共轭高度”的证书。
它没有排除真实共轭乘积的额外小因子，也没有给出
$|N_{L/\mathbb Q}(Z_{n,p}-1)|$ 的非平凡下界。

## 4. 相对共轭的内部零点常数

对固定 $b>0$、$(b,M)=1$，令
$\Xi_b=\sum_aq_a\Lambda(\pi ab/N)$。
对内部零点 $x_j=jN/(ab)$，两个对称位移网格留下的常数为

$$
\kappa_{a,b,p}(t)=
\prod_{j=1}^{\lfloor ab/N\rfloor}
|4\sin\pi(t-px_j)\sin\pi(t+px_j)|.
$$

因此滤波后的常数是

$$
K_{n,b,p}=
\prod_{a,r}
\kappa_{a,b,p}(t_r)^{a q_a w_r}.
$$

固定 $N,n,q,b$ 后，Gamma 反射公式与带位移的 Stirling 展开给出

$$
\log|\sigma_b\Gamma_{n-1,p}|
=\log K_{n,b,p}
-\frac{2NpW}{\pi b}\Xi_b
+O_{N,n,q,b}(p^{1-2n}).
$$

所有逆奇次项的系数仍由 $B_{2\ell}(t_r)$ 组成，所以前 $n-1$ 项被权消去。
但上述乘法常数并不是这些 Bernoulli 矩之一。

一个精确桥接检验是 $N=4,n=2,w=(4,-1),q_1=1,b=17$。
这里 $b\equiv1\pmod{2nN}$。
对 $p\equiv1\pmod{68}$，该常数为

$$
K=\prod_{j=1}^4
\frac{(\zeta_{17}^{4j}+\zeta_{17}^{-4j})^4}
{2+\zeta_{17}^{4j}+\zeta_{17}^{-4j}}.
$$

其近似值为 $0.04502245690208214$。
分子减分母模 $\Phi_{17}$ 的余式，在基 $1,X,\ldots,X^{15}$ 中为

$$
(216,0,-535,-1132,-1468,-1348,-850,-238,
159,159,-238,-850,-1348,-1468,-1132,-535),
$$

因此 $K\ne1$ 有精确整数证书。
$K$ 还是 $\mathbb Q(\zeta_{17})^+$ 中的单位；若它有理，则正性和单位性迫使它为 $1$，矛盾。所以它不在与该域相交为 $\mathbb Q$ 的基准域
$\mathbb Q(\zeta_{16})^+$ 中。
该例只否定“固定原端点与节点就自动得到更多趋于 1 共轭”的推断，
没有提供原周期关系的反例。

关于随 $b$ 增长时的统一内部零点分解，应使用负责边界支线的另稿所给
$d=p/b$ 估计；本节仅声明固定 $b$ 的渐近式。

