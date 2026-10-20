# 线路 9 的独立门函数：指数小 Mahler 差、全部共轭与有限采样阈值

日期：2026 年 10 月 18 日。

## 0. 本次新增的内容

本稿继续使用此前已经证明的半圆编码，不将该编码和 $4I-T$ 的逆重新计为新成果。本次新增的是：

1. 在原有理函数之外引入一个独立门函数，构造整数次数增长的二变量多项式。
2. 将其 Mahler 测度准确分成线性主项、原 Lobachevsky 线性形式与严格非负的局部缺陷。
3. 证明局部缺陷具有明确的指数渐近式，其收缩率和首项常数都是显式代数数。
4. 计算全部系数共轭：原周期项在相对自同构下成对消失，得到无条件的、指数小的两个整数多项式 Mahler 测度之差。
5. 在素数阶单位根处完成整性和全部有限处核算，并给出实际的全正阿贝尔单位缺陷乘积。
6. 证明一个采样阈值：在未归一化指数缺陷趋零的范围，所有狭窄负区都会被采样漏掉，实际缺陷单位恒等于 $1$；单嵌入产品则退回原半圆圆分乘积，门参数完全消失。
7. 在附录 B 中进一步用双尺度非圆分单位节点同时实现局部指数近根和单位圆均匀分布，并严格证明保留原周期的半圆部分根迹。
8. 对该部分根乘积给出明确的整选集多项式、次数和高度上界；保留归一化极限与所需未归一化小量的区别。

这些结论没有证明 Milnor 猜想 B。特别地，Mahler 测度是一个实数积分；其指数小差不能未经证明就替换为非零代数整数的小量。

## 1. 已有半圆编码及符号

固定 $N\ge3$，令

$$
I_N=\{1\le a<N/2:(a,N)=1\},\qquad
L_N(q)=\sum_{a\in I_N}q_a\Lambda(\pi a/N),
\qquad q\in\mathbb Z^{I_N}.
$$

在奇子空间

$$
V_N^-=\{u\in\mathbb Q^{\mathbb Z/N}:u_{-a}=-u_a\}
$$

上，令 $T$ 为倍增推前 $(Tu)_b=\sum_{2a=b}u_a$。记

$$
d_N=|\det(4I-T)|,\qquad
n=d_N(4I-T)^{-1}\widetilde q.
$$

$\widetilde q$ 为 $q$ 的奇延拓。此前已经证明：$n$ 为整数奇向量，$q\ne0$ 时 $n\ne0$，且 $n_0=n_{N/2}=0$，最后一个等式只在 $N$ 为偶数时使用。

记 $\alpha_a=\zeta_N^a$，并取

$$
A(X)=\prod_{n_a>0}(X-\alpha_a)^{n_a},\qquad
B(X)=\prod_{n_a<0}(X-\alpha_a)^{-n_a},\qquad
R=A/B.
$$

两多项式互素、首一，系数为圆分整数，所有根位于单位圆上。奇性给出 $B=\overline A$。因此

$$
H(t)=\log|R(e^{it})|,\qquad
H(-t)=-H(t),\qquad H(0)=H(\pi)=0,
$$

并且已经有精确恒等式

$$
\int_0^\pi H(t)\,dt=-2d_NL_N(q).
\tag{1.1}
$$

以下只在这些已经证明的事实之上增加独立门函数。

## 2. 独立门函数与二变量多项式

令

$$
K=\mathbb Q(\zeta_{4N}),\qquad
\eta=\zeta_{4N},\qquad
G_\eta(X)=\frac{X-\overline\eta}{X-\eta},\qquad
F(t)=\log|G_\eta(e^{it})|.
$$

$\eta$ 是本原 $4N$ 次单位根，因而不等于任意 $N$ 次单位根。它位于上半圆。直接比较距离的平方，可得

$$
|e^{it}-\overline\eta|^2-|e^{it}-\eta|^2
=4\sin t\,\operatorname{Im}\eta.
$$

因此 $F>0$ 在 $0<t<\pi$ 上成立，$F<0$ 在下半圆成立，且

$$
F(-t)=-F(t),\qquad F(0)=F(\pi)=0.
$$

在 $t=\arg\eta$ 处，$F$ 趋于 $+\infty$；这个点与 $H$ 的全部奇点分离。

对整数 $k\ge1$，构造

$$
P_{k,q}(X,Y)
=YB(X)(X-\eta)^k-A(X)(X-\overline\eta)^k
\in\mathcal O_K[X,Y].
\tag{2.1}
$$

它对应的有理函数是 $G_\eta^kR$。$G_\eta$ 是额外引入的独立有理函数，故这一步超出了此前仅考虑 $\Phi(R)$ 的一元后复合。

定义门函数的基础测度

$$
M_\eta=m\bigl(Y(X-\eta)-(X-\overline\eta)\bigr)
=\frac1{2\pi}\int_0^\pi F(t)\,dt>0.
$$

若 $D(z)$ 为 Bloch–Wigner 双对数，则

$$
M_\eta=\frac{4D(\eta)-D(\eta^2)}{2\pi}.
\tag{2.2}
$$

这是沿上半圆积分对数距离的直接结果；使用 $D(z)+D(-z)=D(z^2)/2$ 即可核对常数。

## 3. 精确分解：原关系确实消去一个完整主项

### 定理 3.1

对全部 $k\ge1$，有

$$
m(P_{k,q})
=kM_\eta-\frac{d_N}{\pi}L_N(q)+E_k(q),
\tag{3.1}
$$

其中

$$
E_k(q)=\frac1\pi\int_0^\pi[-kF(t)-H(t)]_+\,dt\ge0,
\qquad [x]_+=\max(x,0).
\tag{3.2}
$$

**证明。** 因为 $B(X)(X-\eta)^k$ 的全部根在单位圆上且首一，其一变量 Mahler 测度为零。先对 $Y$ 使用 Jensen 公式，得到

$$
m(P_{k,q})=\frac1{2\pi}\int_0^{2\pi}[kF(t)+H(t)]_+\,dt.
$$

$kF+H$ 关于 $t\mapsto-t$ 为奇函数，故上式等于

$$
\frac1{2\pi}\int_0^\pi|kF(t)+H(t)|\,dt.
$$

再使用 $|u|=u+2[-u]_+$，并代入式 (1.1)，即得结论。证毕。

特别地，若原关系成立，则得到真实的解析收益

$$
L_N(q)=0\quad\Longrightarrow\quad
m(P_{k,q})-kM_\eta=E_k(q).
\tag{3.3}
$$

下一节证明右侧是指数小量，而不是只有 $O(1/k)$ 的形式误差。

## 4. 所有边界与局部负区

### 4.1. 两个半圆端点

在 $0$ 和 $\pi$ 的邻域，$F,H$ 都是实解析函数，并且均在端点为零。$F$ 在两个端点的一阶导数均不为零。因此 $H/F$ 在端点两侧延拓为有界函数。充分大的 $k$ 不会在这些端点制造额外负区。

### 4.2. 门函数的极点

在 $t=\arg\eta$ 附近，$F\to+\infty$，而 $H$ 有界。因此充分大的 $k$ 也不会在那里产生负区。

### 4.3. 原函数的极点和零点

若 $0<a<N/2$ 且 $n_a<0$，则 $H(t)\to+\infty$ 当 $t\to2\pi a/N$，不产生负区。

若 $n_a>0$，则 $H(t)\to-\infty$。因为门函数在那里有限且严格为正，这个零点附近对每个有限的 $k$ 都存在非空负区。

在除去上述有限个邻域的紧集上，$F$ 有严格正下界而 $H$ 有界。因此当 $k$ 足够大时，全部负区恰好集中在这些 $n_a>0$ 的上半圆零点附近。

## 5. 指数渐近式及代数首项

对每个 $0<a<N/2$、$n_a>0$，令

$$
C_a=\lim_{X\to\alpha_a}\frac{R(X)}{(X-\alpha_a)^{n_a}}
\in K^*,\qquad
\rho_a=|G_\eta(\alpha_a)|^{-1/n_a}\in(0,1).
$$

### 定理 5.1

当 $k\to\infty$ 时，

$$
E_k(q)=
\sum_{\substack{0<a<N/2\\n_a>0}}
\frac{2n_a}{\pi}|C_a|^{-1/n_a}\rho_a^k
\bigl(1+O(k\rho_a^k)\bigr).
\tag{5.1}
$$

全部隐含常数只依赖已经固定的 $N,q$。式中 $\rho_a$ 与 $|C_a|^{-1/n_a}$ 均为显式正代数数。

**证明。** 记 $t_a=2\pi a/N$，$s=t-t_a$。因为 $|\alpha_a|=1$，有

$$
H(t_a+s)=n_a\log|s|+\log|C_a|+O(|s|),\qquad
F(t_a+s)=F(t_a)+O(|s|).
$$

设置

$$
\varepsilon_{a,k}=|C_a|^{-1/n_a}\rho_a^k.
$$

则

$$
kF(t_a+s)+H(t_a+s)
=n_a\log\frac{|s|}{\varepsilon_{a,k}}+O(k|s|).
$$

在足够小的左右邻域，导数中的 $n_a/s$ 主项控制其余项。因此负区左右各只有一个边界，分别为

$$
s_-=-\varepsilon_{a,k}(1+O(k\varepsilon_{a,k})),\qquad
s_+=\varepsilon_{a,k}(1+O(k\varepsilon_{a,k})).
$$

主积分为

$$
\int_{-\varepsilon}^{\varepsilon}
-n_a\log\frac{|s|}{\varepsilon}\,ds
=2n_a\varepsilon.
$$

被积函数余项的积分为 $O(k\varepsilon^2)$，边界移动的费用不超过这个量。乘以 $1/\pi$，再对各个互不相交的负区求和，得到式 (5.1)。证毕。

如果 $q\ne0$ 且 $L_N(q)=0$，上半圆中必有 $n_a>0$。否则所有 $n_a\le0$；对每个上半圆 $\alpha_a$，

$$
\log\left|\frac{e^{it}-\alpha_a}{e^{it}-\overline\alpha_a}\right|<0
\qquad(0<t<\pi),
$$

从而 $H$ 在上半圆严格为正，违背式 (1.1)。所以原零关系下的 $E_k$ 确实严格正，且指数趋零。

## 6. 全部系数共轭：一个无条件的整数多项式测度差

设 $r=[K:\mathbb Q]=\varphi(4N)$。对 $\sigma\in\operatorname{Gal}(K/\mathbb Q)$，令

$$
\eta_\sigma=\sigma(\eta),\quad
\epsilon_\sigma=\operatorname{sgn}(\operatorname{Im}\eta_\sigma),\quad
H_\sigma(t)=\log|\sigma(R)(e^{it})|,
$$

并令 $f_\sigma(t)=\epsilon_\sigma\log|G_{\eta_\sigma}(e^{it})|>0$，其中 $0<t<\pi$。

同样的 Jensen 计算给出

$$
m(\sigma P_{k,q})
=kM_{\eta_\sigma}
+\frac{\epsilon_\sigma}{2\pi}\int_0^\pi H_\sigma(t)\,dt
+E_{k,\sigma},
$$

$$
E_{k,\sigma}=\frac1\pi\int_0^\pi
[-kf_\sigma(t)-\epsilon_\sigma H_\sigma(t)]_+\,dt.
\tag{6.1}
$$

这里 $M_{\eta_\sigma}$ 表示相应二变量门多项式的正 Mahler 测度。

考虑相对自同构

$$
\tau(\eta)=-\eta,\qquad
\tau=\sigma_{1+2N}.
$$

$1+2N$ 与 $4N$ 互素，且 $(-\eta)^4=\eta^4=\zeta_N$，所以 $\tau$ 固定整个 $\mathbb Q(\zeta_N)$。于是

$$
H_{\tau\sigma}=H_\sigma,\qquad
\epsilon_{\tau\sigma}=-\epsilon_\sigma.
$$

所有周期主项成对消失。定义

$$
Q_{k,q}=N_{K/\mathbb Q}(P_{k,q})\in\mathbb Z[X,Y],\qquad
Q_{1,0}=N_{K/\mathbb Q}\bigl(Y(X-\eta)-(X-\overline\eta)\bigr).
$$

由于原多项式系数为代数整数、最高 $X$ 次项系数为 $Y-1$，这些范数是非零本原整数多项式。得到

$$
\boxed{
m(Q_{k,q})-k\,m(Q_{1,0})
=\sum_\sigma E_{k,\sigma}.
}
\tag{6.2}
$$

### 推论 6.2

对每个固定的 $q\ne0$，存在显式可计算的 $C>0$、$0<\rho_*<1$，使得

$$
0<m(Q_{k,q})-k\,m(Q_{1,0})\le C\rho_*^k
$$

对充分大的 $k$ 成立。这个结论不要求 $L_N(q)=0$。

**理由。** 相对配对 $\sigma,\tau\sigma$ 使 $\epsilon H$ 符号相反；任何非零零极点重数会在其中一个共轭上变成上半圆零点，因此至少一个缺陷严格正。每个共轭的门根仍为本原 $4N$ 次根，与所有 $N$ 次根分离，定理 5.1 对各个共轭适用。取所有实际缺陷的收缩率的最大值，即为 $\rho_*$。

这项结论也说明：两个整数多项式的 Mahler 测度可以在本显式族中指数接近。不能把这种接近本身当作整数数值之间的接近。

## 7. 素数采样：所有有限处成本确实消失

令 $p$ 为不整除 $4N$ 的素数，$\xi=\zeta_p$，并令

$$
L_p=\mathbb Q(\zeta_{4Np}),\qquad
d_p=[L_p:\mathbb Q]=r(p-1).
$$

对任意非实 $N$ 次根 $\alpha$，$\xi-\alpha$ 都是 $L_p$ 的单位。事实上，$\xi/\alpha$ 的阶为 $p\operatorname{ord}(\alpha)$，它含有至少两个不同的素因子。圆分多项式满足

$$
\Phi_m(1)=1
$$

当 $m>1$ 不是素数幂时成立。因此 $1-\xi/\alpha$ 的绝对范数为 $1$。同理，$\xi-\eta$、$\xi-\overline\eta$ 也是单位。

所以

$$
U_{p,k}=R(\xi)G_\eta(\xi)^k\in\mathcal O_{L_p}^{\times},\qquad
V_p=G_\eta(\xi)\in\mathcal O_{L_p}^{\times}.
\tag{7.1}
$$

这里确实没有遗漏任何有限处高度。全部高度由复嵌入给出。

## 8. 完整高度差与实际的全正阿贝尔单位

由 $p\nmid4N$，各个嵌入可独立用 $\sigma\in\operatorname{Gal}(K/\mathbb Q)$ 和 $1\le j<p$ 编号。记 $t_j=2\pi j/p$。

因为 $F_\sigma,H_\sigma$ 均为奇函数，先配对 $j$ 和 $p-j$，再使用相对自同构 $\tau$，得到精确公式

$$
\boxed{
d_p\bigl(h(U_{p,k})-k h(V_p)\bigr)
=2\sum_\sigma\sum_{j=1}^{(p-1)/2}
[-kf_\sigma(t_j)-\epsilon_\sigma H_\sigma(t_j)]_+.
}
\tag{8.1}
$$

定义实际负区采样集合

$$
\mathcal S_{p,k}
=\{(\sigma,j):1\le j<p/2,\
-kf_\sigma(t_j)-\epsilon_\sigma H_\sigma(t_j)>0\}.
$$

令

$$
u_{\sigma,j}=\sigma(R)(\xi^j)G_{\eta_\sigma}(\xi^j)^k.
$$

这里 $u_{\sigma,j}$ 正是 $U_{p,k}$ 在嵌入 $(\sigma,j)$ 下的像；大写 $U_{p,k}$ 始终表示原单位，小写 $u_{\sigma,j}$ 始终表示指定共轭。

则

$$
Z_{p,k,q}
=\prod_{(\sigma,j)\in\mathcal S_{p,k}}
(u_{\sigma,j}\overline{u_{\sigma,j}})^{-\epsilon_\sigma}
\in\mathcal O_{L_p^+}^{\times}
\tag{8.2}
$$

是一个全正代数单位，并且在指定嵌入上满足

$$
\log Z_{p,k,q}
=d_p\bigl(h(U_{p,k})-k h(V_p)\bigr)\ge0.
\tag{8.3}
$$

它是完全具体的代数对象；每个因子及其选择条件都已经写明。

若 $\mathcal S_{p,k}\ne\varnothing$，每个选入因子在指定嵌入上都大于 $1$，从而 $Z_{p,k,q}>1$、$Z_{p,k,q}-1\ne0$。此外

$$
N_{L_p/\mathbb Q}(Z_{p,k,q})=1.
$$

所以指定实嵌入上的 $Z>1$ 伴随其他共轭的补偿；仅有全正性和整性不能给出 $Z-1$ 的全部共轭乘积收缩。

## 9. 精确的采样阈值

令 $\rho_*$ 为第 6 节全部实际缺陷收缩率的最大值。定理 5.1 的证明同时给出：对充分大的 $k$，所有共轭负区都包含在有限个旧 $N$ 次根周围、半径不超过 $C\rho_*^k$ 的角邻域内。

但对 $p\nmid N$，单位根采样点和旧根的圆周角距离满足

$$
\operatorname{dist}_{\mathbb R/2\pi\mathbb Z}
\left(\frac{2\pi j}{p},\frac{2\pi a}{N}\right)
\ge\frac{2\pi}{Np}.
\tag{9.1}
$$

因此得到以下结论。

### 定理 9.1：高度平台

如果 $k\to\infty$、$p\nmid4N$，并且

$$
p\rho_*^k\longrightarrow0,
$$

则对充分大的参数，

$$
\mathcal S_{p,k}=\varnothing,\qquad
Z_{p,k,q}=1,\qquad
h(U_{p,k})=k h(V_p).
\tag{9.2}
$$

这个结论对全部整数 $q$ 成立，无须假设原关系。

**证明。** 由 $p\rho_*^k\to0$，充分大时 $C\rho_*^k<2\pi/(Np)$。式 (9.1) 排除每个采样点进入任意一个实际负区。因此集合为空，式 (8.1) 和 (8.2) 直接给出结论。证毕。

这是一个实质的参数兼容性障碍：试图令未归一化的总缺陷 $pE_k$ 趋零时，有限采样会完全漏掉产生严格正缺陷的区域，得到的代数单位成为 $1$。

相反，要让实际采样看到非零缺陷，至少必须达到 $p\rho_*^k$ 不趋零的分辨率。这时不能仅凭 $E_k=O(\rho_*^k)$ 宣称 $Z_{p,k,q}-1\to0$；必须逐点分析实际采样及其全部代数共轭。

一个较粗但方便使用的版本是：存在 $C_0,C_1>0$，当 $k>C_0+C_1\log p$ 时，完整高度差恒为零。其证明也可直接从端点处 $H/F$ 的有界性、门极点的分离和其余根附近 $H=O(\log p)$ 得到。

## 10. 保留指定系数嵌入时，门参数在有限产品中消失

如果暂时不对 $\sigma$ 求和，并处于没有采样负区的范围，那么

$$
\sum_{j=1}^{p-1}
\left([kF_\sigma(t_j)+H_\sigma(t_j)]_+
-[kF_\sigma(t_j)]_+\right)
=\epsilon_\sigma\sum_{j=1}^{(p-1)/2}H_\sigma(t_j).
\tag{10.1}
$$

于是对应的正实代数产品恰好为

$$
\prod_{j=1}^{(p-1)/2}
|\sigma(R)(\xi^j)|^{\epsilon_\sigma}.
\tag{10.2}
$$

右侧完全不含 $k$。它正是原来的半圆圆分乘积，仍需处理相应的有限采样误差与全部共轭。

因此，门函数确实在连续 Mahler 积分中提供了指数局部缺陷；在低分辨率有限采样中，这项指数收益没有自动转化为更好的代数逼近。对这个具体构造，门参数在有限产品中的精确消去已经解释了原因。

## 11. 当前算术化结论

本稿完成了以下三层对象间的精确核对：

| 层次 | 实际结论 |
|---|---|
| 指定系数嵌入的连续测度 | $L_N(q)=0$ 给出严格正、指数小的 $m(P_{k,q})-kM_\eta$ |
| 全部系数共轭的连续测度 | 周期线性项无条件成对消失，得到两个整数多项式测度的指数小差 |
| 素数阶有限采样 | 有明确全正单位 $Z_{p,k,q}$；在 $p\rho_*^k\to0$ 时它恒等于 $1$ |

所以本轮并未得到同时满足非零性和所需小量估计的代数整数。高分辨率缺陷单位的全部共轭范数尚未闭合；指定嵌入的低分辨率产品则恢复原半圆圆分乘积。

## 原始文献与使用范围

- David W. Boyd and Fernando Rodriguez-Villegas, *Mahler’s Measure and the Dilogarithm (I)*, Canadian Journal of Mathematics 54 (2002), 468–492。公开全文：<https://frvillegas.github.io/pdf/frv-mahlers-measure-and-the-dilogarithm-i.pdf>。使用其所研究的 Jensen–Deninger 链框架作为背景；本稿门函数、局部缺陷及采样阈值已经直接给出证明。
- David W. Boyd, Fernando Rodriguez-Villegas and Nathan M. Dunfield, *Mahler’s Measure and the Dilogarithm (II)*, arXiv:math/0308041。公开全文：<https://arxiv.org/pdf/math/0308041>。用于核对代数曲线、torus 边界和调节子之间的实际接口。
- 本稿所有 $N,q,k,p$ 的一般结论依靠上述证明；有限数值计算只用于核对局部渐近常数，不作为猜想或一般定理的证明。

## 附录 A：绕过均匀网格的非圆分单位节点

素数网格的限制没有排除全部代数节点。以下构造确实产生低次数、指数靠近所需旧根的单位节点，并且能够逐个核对有限处。

令 $F_0(X)\in\mathbb Z[X]$ 为首一、无重根的圆分多项式乘积，使其根集包含 $R$ 的全部零极点和 $\eta,\overline\eta$。取整数 $M\ge3$，定义

$$
T_k(X)=1+X F_0(X)(X+M)^k\in\mathbb Z[X].
\tag{A.1}
$$

它首一，常数项为 $1$，次数为 $k+\deg F_0+1$。

### 命题 A.1

对任意根 $\xi$，$\xi$ 为代数单位；对每个 $F_0$ 的根 $\alpha$，$\xi-\alpha$ 也为代数单位。因此 $R(\xi)$ 和 $G_\eta(\xi)$ 都是单位。对每个 $F_0$ 的根 $\alpha$，当 $k$ 足够大时，$T_k$ 在 $\alpha$ 附近恰有一个根，并且

$$
\xi_{\alpha,k}
=\alpha-
\frac1{\alpha F_0'(\alpha)(\alpha+M)^k}
\left(1+O\bigl(k|\alpha+M|^{-k}\bigr)\right).
\tag{A.2}
$$

**证明。** 首一和常数项 $1$ 表明所有根都是代数单位。并且 $T_k(\alpha)=1$。在包含所有根和 $\alpha$ 的数域中，

$$
\prod_{T_k(\xi_j)=0}(\alpha-\xi_j)=1.
$$

每个因子都是代数整数，其乘积为单位，因此每个因子都是单位。这不要求 $T_k$ 不可约。

对局部公式，设

$$
a_k=\alpha F_0'(\alpha)(\alpha+M)^k.
$$

因为 $|\alpha+M|\ge M-1>1$，在 $X=\alpha+s$、$|s|=O(|a_k|^{-1})$ 的圆盘上，

$$
T_k(\alpha+s)=1+a_ks\bigl(1+O(k|s|)\bigr).
$$

用 Rouché 定理或解析隐函数定理，得到一个且仅一个根，并得到式 (A.2)。证毕。

这个构造的实际优势是：每个单独节点的代数次数至多为 $k+\deg F_0+1$，但它到旧根的距离已经指数小；有限处单位条件也完全成立。

它尚未给出本问题的周期逼近。单独一个近根节点没有编码整个半圆积分；如果取由几何条件选出的多个根的乘积，还必须控制所选根集合的 Galois 轨道。$T_k$ 的次数上界不能直接当作这个部分根乘积的次数上界，也不能直接当作其所在分裂域的次数上界。本稿没有证明这个选择集为 Galois 稳定，也没有把这种稳定性作为默认事实。

若要用这些节点继续算术化，下一项实际工作应是构造一个明确的、保留式 (1.1) 的求积或迹公式，并同时计算其系数、所选根的真实次数及全部共轭。当前仅完成了命题 A.1 的单位节点及指数局部接近性质。

## 附录 B：双尺度单位节点、实际半圆迹与选根次数

本附录完成上一附录提出的一个具体改造。它同时给出指数近根、整个单位圆的根分布、保留原周期的半圆对数迹，以及相应代数单位的次数与高度上界。它没有把归一化的迹极限提升成未归一化的小量。

固定附录 A 中的 $F_0,M$，记 $f=\deg F_0$，并定义

$$
T_{m,k}(X)=1+X^mF_0(X)(X+M)^k,\qquad D=m+f+k.
\tag{B.1}
$$

取 $k\to\infty$ 和正整数 $m=m(k)$，满足

$$
\frac{k}{m}\longrightarrow0,
\qquad (m+k)(M-1)^{-k}\longrightarrow0.
\tag{B.2}
$$

例如 $m=k^2$ 满足这两项要求。下文的根都按重数计，不要求 $T_{m,k}$ 不可约。

### B.1. 有限处单位条件与指数近根

与附录 A 完全相同，$T_{m,k}$ 首一、常数项为 $1$，且对每个 $F_0$ 的根 $\alpha$，都有 $T_{m,k}(\alpha)=1$。因此，每个根 $\xi$ 及每个差 $\xi-\alpha$ 都是代数单位；$R(\xi)$ 与 $G_\eta(\xi)$ 也都是代数单位。

每个旧根附近的局部展开变为

$$
\boxed{
\xi_{\alpha,m,k}
=\alpha-
\frac{1}{\alpha^mF_0'(\alpha)(\alpha+M)^k}
\left(1+O\bigl((m+k)|\alpha+M|^{-k}\bigr)\right).
}
\tag{B.3}
$$

这里的常数对固定的 $F_0,M$ 一致。证明中令

$$
a_{\alpha,m,k}=\alpha^mF_0'(\alpha)(\alpha+M)^k.
$$

当 $|s|\le 2|a_{\alpha,m,k}|^{-1}$ 时，

$$
T_{m,k}(\alpha+s)
=1+a_{\alpha,m,k}s\left(1+O((m+k)|s|)\right).
$$

式 (B.2) 使这个误差一致趋零。Rouché 定理先在该圆盘中给出恰好一个根，再代回方程给出式 (B.3)。这说明增加大量圆周采样根并未破坏原来的指数近根。

### B.2. 统一根界与完整根的 Haar 极限

记 $\|F_0\|_1$ 为系数绝对值之和。所有根一致满足

$$
|\xi|<M+2.
\tag{B.4}
$$

事实上，在 $|X|=M+2$ 上，

$$
|X^mF_0(X)(X+M)^k|
\ge(M+2)^m(M+1)^f2^k>1.
$$

与这个首一多项式应用 Rouché 定理，得到全部 $D$ 个根都在该圆内。另外，当 $|X|\le1/2$ 时，

$$
|X^mF_0(X)(X+M)^k|
\le2^{-m}\|F_0\|_1(M+1/2)^k<1
$$

对充分大的参数成立，所以最终所有根还满足

$$
|\xi|>1/2.
\tag{B.5}
$$

令 $m(T_{m,k})$ 表示这个一元首一多项式的对数 Mahler 测度。由系数长度上界和 Jensen 公式，

$$
0\le m(T_{m,k})
=\sum_{T_{m,k}(\xi)=0}\log^+|\xi|
\le k\log(M+1)+\log(1+\|F_0\|_1).
\tag{B.6}
$$

常数项为 $1$ 又给出 $\sum\log|\xi|=0$，因此正、负径向对数质量相等。对任何固定 $0<\delta<1$，根中满足 $|\xi|\le1-\delta$ 或 $|\xi|\ge1+\delta$ 的比例为 $O_\delta(k/D)$，趋于零。

设

$$
\mu_{m,k}=\frac1D\sum_{T_{m,k}(\xi)=0}\delta_\xi.
$$

两个首一多项式 $T_{m,k}$ 与 $X^mF_0(X)(X+M)^k$ 仅在常数项上不同。Newton 恒等式因而给出精确公式

$$
\sum_{T_{m,k}(\xi)=0}\xi^j
=\sum_{F_0(\alpha)=0}\alpha^j+k(-M)^j,
\qquad 1\le j<D.
\tag{B.7}
$$

对每个固定 $j\ge1$，将式 (B.7) 除以 $D$，右侧趋于零。统一根界 (B.4) 保证可以在任意弱极限中传递这些固定次矩；径向估计保证弱极限支撑在单位圆。单位圆上的所有非零 Fourier 系数于是为零，弱极限唯一地等于归一化弧长测度。我们得到

$$
\boxed{
\mu_{m,k}\ \Longrightarrow\ \frac{dt}{2\pi}\quad (|X|=1).
}
\tag{B.8}
$$

这一步同时使用了统一根界，不能只用 Mahler 测度较小来传递可能无界的幂函数积分。

### B.3. 完整 resultant 与对数核的一致可积性

对 $F_0$ 的每个根 $\alpha$，恒等式 $T_{m,k}(\alpha)=1$ 给出

$$
\prod_{T_{m,k}(\xi)=0}(\alpha-\xi)=1,
\qquad
\int\log|z-\alpha|\,d\mu_{m,k}(z)=0.
\tag{B.9}
$$

虽然 $z\mapsto\log|z-\alpha|$ 在单位圆上无界，式 (B.9) 恰好提供了所需的尾部控制。令

$$
\ell_{A,\alpha}(z)=\max\{\log|z-\alpha|,-A\}.
$$

该函数在包含所有根的紧圆盘上连续且有界。由式 (B.8)、(B.9)，

$$
\lim_{m,k}
\int\bigl(\ell_{A,\alpha}(z)-\log|z-\alpha|\bigr)
\,d\mu_{m,k}(z)
=\frac1{2\pi}\int_0^{2\pi}\ell_{A,\alpha}(e^{it})\,dt.
\tag{B.10}
$$

右侧在 $A\to\infty$ 时趋于零，因为单位圆上的 $\log|e^{it}-\alpha|$ 可积且积分为零。因此

$$
\lim_{A\to\infty}\limsup_{m,k}
\int\bigl(\ell_{A,\alpha}-\log|z-\alpha|\bigr)
\,d\mu_{m,k}=0.
\tag{B.11}
$$

这是实际的一致可积性结论。它包含指数近根的贡献，没有将这些节点删除，也没有默认弱收敛可以处理对数奇点。

### B.4. 保留原关系的半圆迹公式

定义上半平面根的实际乘积

$$
W_{m,k,q}
=\prod_{\substack{T_{m,k}(\xi)=0\\ \operatorname{Im}\xi>0}}
R(\xi).
\tag{B.12}
$$

它位于 $K$ 与 $T_{m,k}$ 分裂域的合成中，并且是代数单位。设上半平面根数为 $s=s_{m,k}$，按重数计。由式 (B.8)，$s/D\to1/2$。

对每个固定截断高度 $A$，函数

$$
\mathbf 1_{\operatorname{Im}z>0}\ell_{A,\alpha}(z)
$$

的全部不连续点都在实轴上，而单位圆弧长测度给这些点的质量为零。所以式 (B.8) 可用于这个有界函数，再用式 (B.11) 去掉截断。所得公式为

$$
\lim_{m,k}\frac1D
\sum_{\substack{T_{m,k}(\xi)=0\\ \operatorname{Im}\xi>0}}
\log|\xi-\alpha|
=\frac1{2\pi}\int_0^\pi\log|e^{it}-\alpha|\,dt.
\tag{B.13}
$$

将所有旧根按 $n_a$ 加权，并调用第 1 节已经证明的半圆周期公式，就得到真正保留 $q$ 的迹极限：

$$
\boxed{
\lim_{m,k}\frac{\log|W_{m,k,q}|}{D}
=-\frac{d_N}{\pi}L_N(q).
}
\tag{B.14}
$$

这是双尺度构造的一个正向桥梁：单位节点不仅指数接近局部奇点，它们的实际半平面部分根乘积还编码了原来的 Lobachevsky 线性形式。

必须保留式 (B.14) 的归一化。若 $L_N(q)=0$，目前仅能推出

$$
\log|W_{m,k,q}|=o(D),
\qquad |W_{m,k,q}|^{1/D}\longrightarrow1.
\tag{B.15}
$$

这既没有推出 $W_{m,k,q}-1\to0$，也没有推出 $|W_{m,k,q}|-1\to0$。即使只考虑正实数，$e^{\sqrt D}$ 也满足相同的归一化极限。式 (B.14) 也没有证明 $W_{m,k,q}-1$ 在任何无限子列上非零。

### B.5. 全部根乘积精确等于 $1$

由于 $\sum_a n_a=0$，完整根乘积满足

$$
\boxed{
\prod_{T_{m,k}(\xi)=0}R(\xi)
=\prod_a\left((-1)^D T_{m,k}(\alpha_a)\right)^{n_a}
=1.
}
\tag{B.16}
$$

同样，$\prod G_\eta(\xi)=1$。这些等式对所有 $q$ 成立。因而直接使用全部根的 resultant 确实避免了选根次数问题，但同时精确消去了原周期；式 (B.14) 的信息来自上半平面这个部分根选择。

### B.6. 部分根乘积的合法 resolvent、次数与高度

给根编号 $\xi_1,\ldots,\xi_D$，令 $v_i=R(\xi_i)$。对 $0\le s\le D$ 定义

$$
\mathcal R_{s,m,k,q}(Z)
=\prod_{\substack{S\subset\{1,\ldots,D\}\\ |S|=s}}
\left(Z-\prod_{i\in S}v_i\right).
\tag{B.17}
$$

该式在根的任意置换下不变，故系数属于 $K$。每个 $v_i$ 是代数单位，所以系数都是代数整数。由式 (B.16)，其常数项为 $(-1)^{\binom Ds}$。因此

$$
\mathcal R_{s,m,k,q}\in\mathcal O_K[Z]
$$

是一个首一、常数项为单位的显式代数多项式，并且 $W_{m,k,q}$ 是它的一个根。特别地，

$$
[K(W_{m,k,q}):K]\le\binom Ds.
\tag{B.18}
$$

这里是经过证明的上界。它并不是实际次数的下界，也没有证明任何构造必定支付这个二项式量级的费用。只有在另行证明某种代数对称性、因式分解或较小 Galois 轨道后，才能把当前上界换成更小的实际上界；解析条件 $\operatorname{Im}\xi>0$ 本身不能提供这种结论。

次数之外，高度也有明确控制。记 $d_R=\deg A=\deg B$，取

$$
C_R=d_R\log2+\log(d_R+1).
$$

因为 $A,B$ 都是单位根线性因子的首一乘积，每个系数共轭的绝对值不超过 $2^{d_R}$。标准的齐次代入估计直接给出

$$
h(R(\xi))\le d_R h(\xi)+C_R.
\tag{B.19}
$$

把首一整数多项式 $T_{m,k}$ 按不可约因子分解，可得根高度的精确总和

$$
\sum_{T_{m,k}(\xi)=0}h(\xi)=m(T_{m,k}).
\tag{B.20}
$$

因此任意选集 $S$ 都满足

$$
h\left(\prod_{i\in S}R(\xi_i)\right)
\le d_R m(T_{m,k})+|S|C_R.
\tag{B.21}
$$

对半圆乘积，这给出

$$
h(W_{m,k,q})
\le d_R\bigl(k\log(M+1)+\log(1+\|F_0\|_1)\bigr)+sC_R
=O_{N,q,F_0,M}(k+D).
\tag{B.22}
$$

若 $B_s=\binom Ds$，选集 resolvent 的系数向量高度也满足安全上界

$$
h(\mathcal R_{s,m,k,q})
\le B_s\log2+
\binom{D-1}{s-1}
\left(d_Rm(T_{m,k})+D C_R\right),
\quad 1\le s\le D.
\tag{B.23}
$$

证明只需对首一多项式系数使用根的乘积估计，并注意每个 $v_i$ 恰好出现在 $\binom{D-1}{s-1}$ 个选集乘积中。式 (B.23) 同样是上界，不是不可降低的成本。

作为比较，若只选固定的 $r$ 个指定近根，允许对这些根分别编号，则其合成域在 $K$ 上的次数至多为 $D^r$，对应 $R$ 值乘积的高度至多为 $d_Rm(T_{m,k})+rC_R=O(k)$。单个近根的高度也至多为 $m(T_{m,k})=O(k)$。因此不能把固定数目局部节点的费用与约 $D/2$ 个半圆节点的费用混为一谈。

### B.7. 局部近根的主项与全部系数共轭的门迹

对于 $R$ 的旧零极点 $\alpha=\alpha_a$，写

$$
R(X)=(X-\alpha)^{n_a}C_a(X),\qquad C_a(\alpha)\ne0.
$$

由式 (B.3)，

$$
\log|R(\xi_{\alpha,m,k})|
=-k n_a\log|\alpha+M|
+\log|C_a(\alpha)|-n_a\log|F_0'(\alpha)|
+O\bigl((m+k)|\alpha+M|^{-k}\bigr).
\tag{B.24}
$$

旧根与门的零极点不重合。故若再取非负整数门指数 $\ell$，则

$$
\begin{aligned}
\log|R(\xi_{\alpha,m,k})G_\eta(\xi_{\alpha,m,k})^\ell|
={}&\ell\log|G_\eta(\alpha)|-k n_a\log|\alpha+M|\\
&+\log|C_a(\alpha)|-n_a\log|F_0'(\alpha)|\\
&+O\bigl((m+k+\ell)|\alpha+M|^{-k}\bigr).
\end{aligned}
\tag{B.25}
$$

这些有限个局部主项由固定代数数的实对数构成。原来的半圆周期由大量主圆节点的整体极限产生，不能仅凭局部近根的指数准确性认定式 (B.25) 已经编码了原周期。

另外，门的符号恒等式并不限于单位圆。对任意 $z$，

$$
|z-\overline\eta|^2-|z-\eta|^2
=4\operatorname{Im}z\operatorname{Im}\eta.
\tag{B.26}
$$

对每个系数嵌入 $\sigma$，记

$$
H_\sigma(z)=\log|\sigma(R)(z)|,\quad
F_\sigma(z)=\log|G_{\eta_\sigma}(z)|,
\quad f_\sigma(z)=\epsilon_\sigma F_\sigma(z)>0
\quad (\operatorname{Im}z>0).
$$

由于 $\overline{\sigma(R)}=1/\sigma(R)$，有 $H_\sigma(\bar z)=-H_\sigma(z)$，门函数也满足相同的奇性。$T_{m,k}$ 为实系数多项式，根集关于复共轭对称；在实根上，两项对数都为零。把每对非实根配在一起，得到精确恒等式

$$
\begin{aligned}
&\sum_{T_{m,k}(\xi)=0}
\left([H_\sigma(\xi)+\ell F_\sigma(\xi)]_+
-\ell[F_\sigma(\xi)]_+\right)\\
&\qquad=
\epsilon_\sigma\sum_{\operatorname{Im}\xi>0}H_\sigma(\xi)
+2\sum_{\operatorname{Im}\xi>0}
[-\ell f_\sigma(\xi)-\epsilon_\sigma H_\sigma(\xi)]_+.
\end{aligned}
\tag{B.27}
$$

再对全部系数共轭求和，$\tau:\eta\mapsto-\eta$ 固定 $R$ 的系数并反转 $\epsilon_\sigma$，所以第一项仍然精确、无条件地消去：

$$
\begin{aligned}
&\sum_\sigma\sum_{T_{m,k}(\xi)=0}
\left([H_\sigma(\xi)+\ell F_\sigma(\xi)]_+
-\ell[F_\sigma(\xi)]_+\right)\\
&\qquad=2\sum_\sigma\sum_{\operatorname{Im}\xi>0}
[-\ell f_\sigma(\xi)-\epsilon_\sigma H_\sigma(\xi)]_+.
\end{aligned}
\tag{B.28}
$$

这是对整个根多重集的迹公式，不需要假设 $T_{m,k}$ 不可约，也不需要假设系数域与单个根域线性不交。它再次说明：直接取全部系数共轭的完整门迹，会无条件消掉式 (B.14) 中保留的周期项。

### B.8. 双尺度构造的确切结论

本附录已经证明：

1. 代数节点、旧根差、$R$ 值和门值都是单位，有限处分母完全受控。
2. $m=k^2$ 等合法双尺度同时给出局部指数近根和全体根的单位圆 Haar 极限。
3. 通过完整 resultant 与截断论证，实际半圆部分根乘积满足保留 $L_N(q)$ 的式 (B.14)。
4. 对这个部分根乘积存在明确的整系数域 resolvent、式 (B.18) 的次数上界和式 (B.22) 的高度上界。
5. 完整根 resultant 恒为 $1$；完整系数共轭门迹也无条件消去周期项。

仍未得到的是：在假设 $L_N(q)=0$ 时，从这些实际代数单位推出非零的 $W_{m,k,q}-1$，并同时给出足以支付其真实全部共轭成本的未归一化小量。式 (B.15) 只是归一化极限，不能替代这项任务。因此双尺度改造给出了一条新的、已经证明的周期到单位部分根迹的桥梁，但尚未完成 Milnor 猜想 B 的整数范数收尾。
