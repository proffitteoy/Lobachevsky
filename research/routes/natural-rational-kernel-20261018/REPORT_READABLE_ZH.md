# N=12 自然有理核：四色 Cauchy 展开与能量接口

阅读维护说明（2026-10-18）：本页完整保留[REPORT_ZH.md](REPORT_ZH.md)的正文、公式、论证及原有复核陈述，只规范公式分隔符和空行。原稿字节与指纹不变。本批按用户要求只整理已有本地结果，没有复跑计算程序，也未新增独立数学审稿；范围、版本差异和证据入口见[本地成果整理记录](../../../history/docs/local-research-organization-2026-10-18.md)。

---

2026-10-18。本稿为本地推导及内部复核。**主猜想未证，尚未得到完整负预算。** 新结果：同一自然行列式的实处二次衰减率至少为 $239/100$；严格证明见第6节。
固定对象与算术费用沿用 [N12 主报告](../n12-full-certificate-20261013/REPORT_ZH.md)；本文不改原 MAIN，也不以实处改进代替全部有限处上界。

## 1. 同一行列式的展开

令 $\zeta_1=e^{i\pi/6},\zeta_2=e^{-i\pi/6},\zeta_3=e^{5i\pi/6},\zeta_4=e^{-5i\pi/6}$。真实核

$$
W_q(t)=\frac{a(1+t^2)+\sqrt3bt}{1-t^2+t^4}=\sum_{l=1}^4\frac{c_l}{1-\zeta_l t}
$$

有固定系数 $c_l$（允许部分系数为零）。设 $\mathcal M_{ij}=\iint x^{12i}y^{12j}W_q(xy)\,dx\,dy$。双 Andréief 恒等式给

$$
\det\mathcal M_n=\frac1{(n!)^2}\int_{[0,1]^{2n}}\Delta(x^{12})\Delta(y^{12})\det[W_q(x_i y_j)]\,dx\,dy.
$$

按行展开核中四色。对任何颜色列表 $l_1,\ldots,l_n$，令 $z_i=\zeta_{l_i}x_i$，Cauchy 公式严格给

$$
\det[(1-z_i y_j)^{-1}]=\frac{\Delta(z)\Delta(y)}{\prod_{i,j}(1-z_i y_j)}.
$$

所以可对全部 $4^n$ 项逐项取绝对值；$4^n$, $(n!)^{-2}$ 和固定 $c_l$ 都只贡献 $O_q(n\log n)$。这里没有把一个混色行列式错误替换成四个单色行列式之和。

## 2. 真实四色能量

记 $\mu_l$ 为颜色 $l$ 的 x 经验测度（除以 n，质量 $\alpha_l$），$\mu=\sum_l\mu_l$，$\nu$ 为 y 经验概率测度。定义

$$
E_k(\rho)=\iint\log|x^k-y^k|\,d\rho(x)d\rho(y),\quad f_l(t)=\log|1-\zeta_l t|.
$$

离散自能去掉对角项。由上述有限公式得到的二次极限上界由以下泛函控制：

$$
\begin{aligned}
\mathcal F(\mu_1,\ldots,\mu_4,\nu)
={}&\tfrac12E_{12}(\mu)+\tfrac12E_{12}(\nu)+\tfrac12\sum_lE_1(\mu_l)+\tfrac12E_1(\nu)\\
&+\sum_{l<m}\iint\log|\zeta_l x-\zeta_m y|\,d\mu_l(x)d\mu_m(y)
-\sum_l\iint f_l(xy)\,d\mu_l(x)d\nu(y).
\end{aligned}
$$

严格使用方法：先将所有对数奇点以下截断，再取经验测度弱极限，最后单调去掉截断。各分母在实方形上无零点，故分母势连续有界。对角删除造成的截断差为 $O(n)$，不影响二次率。因此若全部概率测度及四色分拆均满足 $\mathcal F\le-c$，则 $\log|\det\mathcal M_n|\le-cn^2+o_q(n^2)$。

## 3. 已有完整粗界，可严格重建

在 [0,1] 上，任意质量 $m$ 的测度 $\rho$ 有 Chebyshev 能量展开

$$
E_1(\rho)=-m^2\log4-2\sum_{k\ge1}\frac{(\int T_k(2x-1)\,d\rho)^2}{k}.
$$

由平方和凸性

$$
\sum_lE_1(\mu_l)\le\tfrac14E_1(\mu)-\log4(\sum_l\alpha_l^2-\tfrac14).
$$

全部跨色距离 $d_{lm}=|\zeta_l-\zeta_m|$ 至少为1，且 $|\zeta_l x-\zeta_m y|\le d_{lm}$。正实两色 $f_l\ge-\log2$，负实两色 $f_l\ge0$。

交叉 Gram 矩阵 $C_n=(1/(12i+j+1))$ 的 Cauchy 公式和 Stirling 给

$$
c_C=\frac{169\log13-156\log12}{24},\qquad\tfrac12(E_{12}(\rho)+E_1(\rho))\le-c_C.
$$

最后一个能量不等式也可由单 Andréief 对 $\det C_n$ 及标准离散能量逼近推出；两 Vandermonde 在有序域同号，没有取消问题。此外 $E_{12}(\rho)\le-\log4$。因此 x 侧

$$
\tfrac12E_{12}(\mu)+\tfrac18E_1(\mu)\le-c_x,\qquad c_x=\tfrac14c_C+\tfrac34\log2.
$$

令 $s=\alpha_1+\alpha_2$。固定 s 后，颜色常数的最大值在 $\alpha_1=\alpha_2=s/2$, $\alpha_3=\alpha_4=(1-s)/2$ 达到。其值为

$$
F(s)=-\log2(s-\tfrac12)^2+s\log2+\tfrac14\log12\,s(1-s).
$$

两组内不平衡量 $d=\alpha_1-\alpha_2$, $e=\alpha_3-\alpha_4$ 的剩余二次式为
$-\frac12\log2(d^2+e^2)+\frac12\log(\sqrt3/2)de\le0$，所以对称化不是假设。

写 $A=\log2+\frac14\log12$，$B=2\log2+\frac14\log12$，则

$$
\max_{0\le s\le1}F(s)=\frac{B^2}{4A}-\frac14\log2,\qquad
c_{\rm rough}=\frac54c_C+\log2-\frac{B^2}{4A}.
$$

该精确表达式约为 2.313627，仍低于真实分母下界 $92/39$。这只说明本节证书不足；实际行列式可能有更强衰减。

## 4. 尚待联合优化的严格改善项

对不同颜色，$d=d_{lm}\ge1$，直接展开可证

$$
|\zeta_l x-\zeta_m y|^2\le d^2[1-(1-x)(1-y)].
$$

因为右侧减左侧等于 $d^2(x+y-xy)-(x^2+y^2-2xy\cos\theta)$，且 $d^2=2-2\cos\theta$；其在正方形上非负（也可按 x 固定利用凹二次式，检查两端）。因此

$$
\log|\zeta_l x-\zeta_m y|\le\log d-\tfrac12(1-x)(1-y).
$$

令 $\beta_l=\int x\,d\mu_l$, $m_y=\int y\,d\nu$，即得额外扣除

$$
\tfrac12\sum_{l<m}(\alpha_l-\beta_l)(\alpha_m-\beta_m).
$$

负实两色满足 $f_-(t)=\tfrac12\log(1+\sqrt3t+t^2)$。其二阶导为
$-(t^2+\sqrt3t+1/2)/(1+\sqrt3t+t^2)^2<0$，故由凹性弦界

$$
f_-(t)\ge\tfrac12\log(2+\sqrt3)t>\tfrac{13}{20}t\quad(0<t\le1).
$$

这给额外扣除 $(13/20)(\beta_3+\beta_4)m_y$。有理系数 $13/20$ 的严格对数比较须在最终证书程序中另行认证。

正实两色还有 $f_+(t)=-\log2+\frac12\log(1+4(t-\sqrt3/2)^2)$。因为平方项不超过 $3/4$，凹性给

$$
f_+(t)\ge-\log2+\frac23\log4\,(t-\sqrt3/2)^2.
$$

这些改进均对真实混色能量逐点成立。不能把额外项以其数值最优测度处的数值直接加到粗率上：必须对全部测度同时证明，或给可靠的能量—矩联合对偶证书。

## 5. 未完成的接口

第6节已认证 $c\ge239/100>92/39$。该解析改进只是超过既有算术**下界**；完成整数范数矛盾仍需同一行列式的实际全有限处**上界**严格小于 c，以及非零性和共轭处费用。既有上界 $145/6$ 远高于本节候选率。


## 6. 第一矩惩罚给出严格超过 92/39 的解析界

**定理（同一自然行列式）。** 对每个固定 $q$，有

$$
\log|\det\mathcal M_n|\le-\frac{239}{100}n^2+o_q(n^2).
$$

当指定实嵌入的原关系 $\xi_q=0$ 时，$\det\mathcal M_n=\det A_n$。常数 $239/100$ 不依赖关系方向。该定理只强化实处，不提供缺失的完整算术上界。

### 6.1 保留颜色能量的第一模

设 $M_{l,k}=\int T_k(2x-1)d\mu_l$，$M_k=\sum_lM_{l,k}$。第3节能量式的准确差为

$$
\sum_lE_1(\mu_l)=\tfrac14E_1(\mu)-\log4(\sum_l\alpha_l^2-\tfrac14)-2\sum_{k\ge1}\frac{\sum_l(M_{l,k}-M_k/4)^2}{k}.
$$

取 $k=1$，记

$$
s=\alpha_1+\alpha_2,\quad u=\beta_1+\beta_2,\quad v=\beta_3+\beta_4,\quad t=\int y\,d\nu.
$$

两组内用平方和不等式，有

$$
\sum_l(M_{l,1}-M_1/4)^2\ge (u-v-s+\tfrac12)^2=:D^2.
$$

注意能量式乘有 $1/2$，故真实额外扣除正好为 $D^2$，没有遗漏系数2。自然范围是
$0\le s,t\le1$, $0\le u\le s$, $0\le v\le1-s$。

由第4节的正色平方界及对质量 s 的 Jensen 不等式，真实能量相比第3节粗界至少额外扣除

$$
G=D^2+\frac{C}{s}(ut-r_0s)^2+\frac{13}{20}vt,\qquad C=\frac23\log4,\quad r_0=\frac{\sqrt3}{2}.
$$

$s=0$ 时正色项按零解释，下述最终不等式由 $s\downarrow0$ 连续延拓，或直接对没有正色的情形使用 $u=0$。

### 6.2 一个有理平方对偶

固定 $h=1/5$。使用 $C>9/10$, $r_0>6/7$，两次平方完成给

$$
D^2\ge2htD-h^2t^2,
$$

$$
\frac C s(ut-r_0s)^2\ge2h(r_0s-ut)-\frac{h^2s}{C}
\ge2h((6/7)s-ut)-\frac{h^2s}{9/10}.
$$

相加后 u 的项严格抵消，v 的系数是
$t(13/20-2h)=t/4\ge0$。丢掉这一非负项，得到

$$
G\ge ht-h^2t^2+s\left(2h(6/7-t)-\frac{h^2}{9/10}\right).
$$

右侧关于 $t\in[0,1]$ 是凹二次式，故不小于两端点的较小者：

$$
\boxed{G\ge\min\left\{\frac{94}{315}s,\frac4{25}-\frac{32}{315}s\right\}.}
$$

这是对全部四色质量及全部测度的同一不等式。无需假设数值最坏点的 $v=0,t=1$，亦未丢掉混色行列式。

### 6.3 全局常数的有理认证

记第3节 $A=\log2+\frac14\log12$, $B=2\log2+\frac14\log12$，以及

$$
K=\frac54c_C+\log2.
$$

已有粗界及刚证明的改进给

$$
-\mathcal F\ge K+As^2-Bs+
\min\left\{\frac{94}{315}s,\frac4{25}-\frac{32}{315}s\right\}.
$$

将两条二次式分别在整个实轴完成平方（比限制 $s\in[0,1]$ 更弱，但合法），得到统一下界

$$
-\mathcal F\ge \min\left\{
K-\frac{(B-94/315)^2}{4A},\quad
K+\frac4{25}-\frac{(B+32/315)^2}{4A}\right\}>\frac{239}{100}.
$$

第二项约为 $2.3940841394$；该展示小数不承担认证。最后的两个严格比较由 [check.py](check.py) 中的纯 Fraction 算术完成：对正有理 $z<1$，使用

$$
2\sum_{k=0}^{m-1}\frac{z^{2k+1}}{2k+1}
<\log\frac{1+z}{1-z}
<2\sum_{k=0}^{m-1}\frac{z^{2k+1}}{2k+1}
+\frac{2z^{2m+1}}{(2m+1)(1-z^2)}.
$$

代码取 $m=24$，认证 $\log2$, $\log(3/2)$, $\log(16/13)$；由它们组成 $c_C$, $A$, $B$。它还用同一公式认证 $C>9/10$、$\frac12\log(37/10)>13/20$，再由 $\sqrt3>17/10$ 得到第4节所需负色弦常数。所有最终判定只比较有理数；浮点仅用于展示。

### 6.4 能量极值界的依据与边界

为明确第3节交叉 Gram 极值界的方向，Cauchy 公式给

$$
\det C_n=\frac{12^{n(n-1)/2}\prod_{j=0}^{n-1}(j!)^2}{\prod_{i,j=0}^{n-1}(12i+j+1)},\quad
\lim n^{-2}\log\det C_n=-c_C.
$$

单 Andréief 给 $n!\det C_n=\int\Delta(x^{12})\Delta(x)\,dx$，被积函数非负。对任一有界密度概率测度 $\rho$，以其乘积测度及 Jensen 得

$$
\liminf n^{-2}\log\det C_n\ge\tfrac12(E_{12}(\rho)+E_1(\rho)).
$$

密度上界和 $n!$ 仅贡献 $O(n\log n)$。将一般有限能量测度先限制到内部区间并平滑，得到同一不等式；有原子或无穷负能量情形不增大右侧。这里未将行列式上界反读为能量上界：使用的是非负积分对任意给定测度的 Jensen **下界**，配合已经算出的行列式准确渐近。

标准区间对数能量界 $E_{12}(\rho)\le-\log4$ 可对推前测度 $x\mapsto x^{12}$ 使用 Chebyshev 展开直接得到。两项按 $1/4,3/4$ 组合给第3节 $c_x$。第2节的去对角截断与紧性随后把对全部测度的严格能量界转回同一行列式的 $n^2$ 渐近上界。

## 7. 本轮验收范围

[精确程序](check.py)和[结果](result.json)证明第6.3节的所有数值常数比较；第1、2、6节的恒等式与全测度推导由正文承担。内部另一代理独立核对了双 Andréief 的系数、四色展开、第一矩系数、平方对偶及端点常数。没有新增外部文献结论或文献优先权声明。

本轮没有证明主猜想，没有把 $92/39$ 的算术下界误作上界，也没有声称 $2.3940841394$ 是自然行列式的最优衰减率。下一步是与真实全部有限处费用重新合账；本节不许可直接推出整数范数小于1。
