# 线路 8 的全共轭账本

> 阅读维护：2026-10-20。来源：[逐字节原件](../norm_budget_route8.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


基线为 proffitteoy/Lobachevsky 的提交 c1415b65b05e3f5e670587fd0ad5226419b377ad。本文补充 [加性圆分构造](notes-volume.md) 的完整全共轭上界。主猜想没有由下述上界推出。

## 1. 同一对象和准确环境域

固定偶数 $N\ge4$，整数方向 $q\ne0$，整体换号使 $S=\sum_a aq_a\le0$。记 $A=\sum_a a|q_a|$。对 $n=2^s$ 和允许的奇素数 $p$，沿用节点 $a_r=\alpha_p(r/(2n))$、本原整权 $w_r$，并令

$$
R=\sum_r|w_r|,\qquad k=2n,\qquad
D_k=\operatorname{lcm}(1,\ldots,k),\qquad
H_k=\sum_{j=1}^k\frac1j,
$$

$$
B=D_k\sum_{r=1}^n w_rT_k(a_r),\qquad
T_k(X)=\sum_{j=1}^k\frac{(-1)^{j+1}}j(X-1)^j.
$$


全部节点和 $B$ 属于同一个实圆分域
$L=\mathbb Q(\zeta_{2nNp})^+$。由于 $N$ 为偶数、$n$ 是二幂，且 $p\nmid2nN$，环境次数准确为

$$
d=[L:\mathbb Q]
=\frac{\varphi(2nNp)}2
=n\varphi(N)(p-1).
$$


不将其改写为原 Rodrigues 或新 Sobolev 构造的固定域次数。

## 2. 节点的全部高度成本

绝对对数 Weil 高度满足 $h(xy)\le h(x)+h(y)$、$h(x^{-1})=h(x)$。每个 $2\sin$ 可以写成两个根单位之差，再乘一个根单位，因此高度至多 $\log2$。原节点中有 $2p$ 个分子正弦与一个分母正弦，故

$$
h(a_r)\le A(p\log4+\log2)=:H
$$


对所有节点成立。这里 $A$ 计入了全部正负原指数。

由于各 $a_r$ 已经是代数整数，

$$
\sum_{\sigma:L\hookrightarrow\mathbb R}
\log\max\{1,|\sigma a_r|\}=d\,h(a_r).
$$


这一步核算的是全体真实共轭；没有把指定嵌入的近一估计用于别的共轭。

## 3. 加法多项式的完整全共轭上界

对任意实数 $x$，直接对有限多项式取绝对值得

$$
|T_k(x)|
\le \sum_{j=1}^k\frac{(1+|x|)^j}{j}
\le H_k2^k\max\{1,|x|\}^k.
$$


记

$$
C=D_k R H_k2^k,\qquad
M_\sigma=\max_{1\le r\le n}\max\{1,|\sigma a_r|\}.
$$


则每个实际共轭都满足
$|\sigma B|\le C M_\sigma^k$。因此

$$
\begin{aligned}
\prod_{\sigma\ne\mathrm{id}}|\sigma B|
&\le C^{d-1}\prod_\sigma M_\sigma^k\\
&\le C^{d-1}
\exp\left(kd\sum_{r=1}^n h(a_r)\right)\\
&\le C^{d-1}\exp(kdnH).
\end{aligned}
\tag{N1}
$$


也得到实际新对象的高度上界

$$
h(B)\le \log C+knA(p\log4+\log2).
\tag{N2}
$$


这与原乘法滤波的 $h(\Gamma)\le A(p\log4+\log2)R$ 有本质不同：本原整权总质量 $R$ 在 (N2) 中只以 $\log R$ 出现。代价是新增的多项式次数与节点数 $kn$。这个改进确实属于新 $B$，而不是对原 $\Gamma$ 免费归一化。

## 4. 指定小量与全共轭上界如何合并

在假定 $\Xi=0$、满足加性构造的显式非零阈值时，已经证明 $B\in\mathcal O_L\setminus\{0\}$ 且

$$
|B|\le
U_{n,p}:=
D_kR\left[
\frac{32Ap}{3n(4p^2)^n}
+\frac{2(2A)^{2n+1}}{(2n+1)p^{2n+1}}
\right].
$$


于是同一对象的合法充分证书为

$$
1\le |N_{L/\mathbb Q}B|
\le
\mathcal Q_{n,p}
:=
U_{n,p}C^{d-1}\exp(kdnH).
\tag{N3}
$$


不存在遗漏的有限处分母。若希望获得矛盾，必须证明某个满足非零性条件的允许参数具有更强上界，小于一。

## 5. 这个显示证书本身始终不能获胜

不仅未找到参数使 (N3) 小于一，还可以直接证明这个特定上界始终大于一。

保留 $U_{n,p}$ 的第一项，有

$$
\log U_{n,p}
\ge
\log\frac{32D_kRA}{3}
-\log n-n\log4-(2n-1)\log p.
$$


另一方面，由 $\varphi(N)\ge2$、$k=2n$，

$$
kdnH\ge4A n^3p(p-1)\log4.
$$


对 $p\ge3,n\ge1$，利用 $\log n\le n$、$\log p\le p$，得到

$$
\log n+n\log4+(2n-1)\log p
\le n(1+\log4+2p)
<4n^3p(p-1)\log4.
$$


最后一个不等式在 $p=3,n=1$ 已严格成立，左右之差随两个参数增大保持正。加上
$\log(32D_kRA/3)>0$、$(d-1)\log C\ge0$，便有
$\log\mathcal Q_{n,p}>0$。

因此，继续增加 $n,p$ 并原样使用 (N1) 的逐项绝对值估计，不能完成证明。这只是对该显示证书的结论，不是对真实范数增长的下界。

## 6. 可以保留的真实目标

新的有效目标应保持先求和、后取绝对值：

$$
U_{n,p}
\prod_{\sigma\ne\mathrm{id}}
\left|
D_k\sum_r w_rT_k(\sigma a_r)
\right|<1.
\tag{N4}
$$


与 (N1) 相比，(N4) 保留了两个可能产生收益的结构：同一共轭内不同节点的有符号消去，以及不同共轭之间的小因子分布。

目前没有证明覆盖任意固定非零 $q$ 的 (N4)。Mellin 的旧二次指数率、原乘法 $\Gamma$ 的相对范数恒等式，都没有自动成为新 $B$ 的估计。

## 7. 验证范围

[verify_route8.py](../verify_route8.py) 与 [route8_checks.json](../route8_checks.json) 对同一个 $k=2n$ 对象进行了有限核查：

- 六组准确积分权及其首个未消偶矩；
- 二十四组 $(N,n,p)$ 参数，共三百零八个节点与可能有限素数处的完整赋值；
- 两个实际圆分环实例的逐节点整性、实性、加性多项式整性；
- 一个实环境域中准确的非零整数范数；
- 九组保留真实周期、再以恒等消项去掉线性周期项的非区间高精度诊断。

所测整数方向没有被假定为零关系。这些检查核对有限代数实现和首项公式；一般定理由各节证明承担。

