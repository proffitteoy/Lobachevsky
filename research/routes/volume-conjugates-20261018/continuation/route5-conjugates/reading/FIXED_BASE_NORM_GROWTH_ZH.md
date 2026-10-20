# 实际相对差值范数在其他固定基域嵌入的指数增长

> 阅读维护：2026-10-20。来源：[逐字节原件](../FIXED_BASE_NORM_GROWTH_ZH.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


日期：2026-10-18。配套 FIBER_CONSTANT_CLASSIFICATION_ZH.md 与 ODD_SCALE_NORM_AND_DIVISIBILITY_ZH.md。本笔记研究真实代数整数

$$
R_m=N_{E_D(m)/E_0(m)}\big((V_m-1)/\ell\big),
\qquad V_m^2=U_m,
$$

不将其高度或 $N(U_m)$ 代替为 $N(V_m-1)$。

## 1. 固定嵌入版本

沿用偶数 $N\ge4$、非零整数方向 $q$、$a_*,A_0,J,D=\ell^{J+1}$。
固定一个正奇整数 $b_0$，$\gcd(b_0,N)=1$，并取奇素数

$$
\boxed{\ell>16N(a_*b_0+1),\qquad \ell\equiv1\pmod N.}
\tag{1.1}
$$

本定理同时假设 $a_*b_0>1$。
令 $m\to\infty$ 为合法奇采样，
$\gcd(m,\ell NA_0b_0)=1$，沿固定剩余类
$m\equiv\mu\pmod{A_0b_0D}$。
写

$$
\Xi_{b_0}=\sum_aq_a\Lambda(\pi ab_0/N).
$$

本笔记证明：

**定理 1.1。** 若 $\Xi_{b_0}\ne0$，则

$$
\boxed{
\log|\sigma_{b_0}R_m|
=\frac{N}{\pi b_0}\,P_J\,|\Xi_{b_0}|\,m+O(1),
}
\tag{1.2}
$$

其中 $P_J>0$ 是第 4 节给出的显式整数，并满足

$$
P_J\ge C(\ell)
=(\ell-1)\prod_{k=1}^{J}(\ell^{2k}-1)>0.
\tag{1.3}
$$

特别地，$J=1$ 时

$$
\boxed{
P_1=(\ell-1)(\ell^2-1).
}
\tag{1.4}
$$

余项常数可以依赖固定的全部参数和剩余类；定理不允许把 $b_0$ 换成未经核算的 $b_0\asymp m$。

## 2. 任意奇导子的截断字符存在引理

这是前一分类笔记中区间引理的推广，允许 $A=a_*b_0$ 大于 $N/2$。

**引理 2.1。** 固定奇整数 $A>1$，$\gcd(A,N)=1$。设

$$
\ell>16N(A+1),\quad \ell\equiv1\pmod N,\quad
d=\ell^k,\quad H=\lfloor Ad/N\rfloor.
$$

则存在本原偶字符 $\chi$，导子恰为 $Ad$，满足

$$
\chi(2)\ne1,\qquad \sum_{j=1}^{H}\chi(j)\ne0.
\tag{2.1}
$$


**证明。** 任选本原模 $A$ 字符 $\chi_A$，不要求其为偶字符。
在 $G=(\mathbb Z/d\mathbb Z)^\times$ 上定义压缩函数

$$
F(x)=
\sum_{\substack{j\in\mathbb Z\\0<|j|\le H\\j\equiv x\pmod d}}\chi_A(j),
\qquad
\mathcal D(x)=F(2x)-\chi_A(2)F(x).
\tag{2.2}
$$

此处多个 $j$ 可以落在同一个 $x$ 上，必须保留完整和。
仍有 $F(-x)=\chi_A(-1)F(x)$。

写

$$
A=qN+a_0,\qquad1\le a_0<N,\qquad \gcd(a_0,N)=1.
$$

由于 $d\equiv1\pmod N$，

$$
H=qd+r,\qquad r=a_0(d-1)/N,\quad0<r<d.
\tag{2.3}
$$

把 $F(x)$ 写成满足 $-H\le x+sd\le H$ 的 $\chi_A(x+sd)$ 之和，则在 $0<x<d$ 中，求和上下界只在 $x=r$ 或 $x=d-r$ 变化。
跨过 $r$ 向右时，恰好丢掉上端 $s=q$ 的一项。
$F(2x)$ 的相应边界是

$$
r/2,\quad(d+r)/2,\quad(d-r)/2,\quad d-r/2.
\tag{2.4}
$$

使用未约化的表达 $\sum_s\chi_A(2x+sd)$ 可见，$2x$ 穿过 $d$ 只是重新编号，并不额外产生边界。

除了 $r$ 本身，所有 (2.4) 中的点及 $d-r$，与 $r$ 的距离至少

$$
\frac{d}{2N}-2.
\tag{2.5}
$$

例如，可能较近的距离是 $|3r-d|/2$ 与 $|3r-2d|/2$；
其主系数分别包含 $3a_0-N$、$3a_0-2N$，均为非零整数。
因为 $N$ 为偶数、$a_0$ 为奇数，它们不可能为零。
额外边界 $d-r$ 使用
$\gcd(a_0,N)=1,\ N\ge4\Rightarrow2a_0\ne N$，
从而 $|d-2r|\ge2d/N-2$。
其余距离直接由 $1\le a_0\le N-1$ 得到。
端点 $0,d$ 离 $r$ 也更远。

置 $r_0=\ell^{k-1}$、$M=Ar_0$。由 (1.1) 型阈值，

$$
M<d/(16N).
$$

选最大的不超过 $r$ 的整数 $x$，满足

$$
x\equiv1\pmod{r_0},\qquad
x\equiv1-qd\pmod A,
$$

并令 $y=x+M$。CRT 保证其存在；有

$$
r-M<x\le r<y\le r+M.
$$

这些点均位于 $(0,d)$。
当 $k\ge2$ 时二者均为 $1\bmod\ell$，当 $k=1$ 时二者位于 $1,\ldots,\ell-1$；因此 $x,y\in G$。

从 $x$ 到 $y$ 只越过 $F$ 的上端边界 $r$，没有越过 $F(2x)$ 的任何边界。
又 $x\equiv y\pmod A$，所以没有边界变化的求和项逐项相等。
由所选同余，

$$
F(y)-F(x)=-\chi_A(x+qd)=-1,\qquad F(2y)=F(2x).
$$

于是

$$
\mathcal D(y)-\mathcal D(x)=\chi_A(2)\ne0.
\tag{2.6}
$$

而 $x,y$ 属于同一个模 $\ell^{k-1}$ 的约化纤维。

因此 $\mathcal D$ 有一个导子恰为 $d$ 的本原字符分量；$k=1$ 时这表示一个非主模 $\ell$ 分量。
存在本原 $\psi\bmod d$，使

$$
0\ne\sum_{x\in G}\psi(x)\mathcal D(x)
=\{\psi(2)^{-1}-\chi_A(2)\}
\sum_{x\in G}\psi(x)F(x).
$$

最后一个和等于

$$
\{1+\chi_A(-1)\psi(-1)\}
\sum_{j=1}^{H}\chi_A(j)\psi(j).
$$

其非零性同时强制偶性、截断和非零以及
$\chi_A(2)\psi(2)\ne1$。
取 $\chi=\chi_A\psi$ 即证。证毕。

## 3. 固定 $b_0$ 的非主常数分类

对有效相位导子 $d$、单位相位标签 $t$ 和实际标签
$b=b_0+2Nm t$，内部根仍按相位距离编号，但现在斜率是
$ab_0/N$。令 $A=ab_0$，则全部内部根恰为

$$
1\le h\le\lfloor Ad/N\rfloor,\qquad \rho_h=Nh/(Ad).
$$

同一个奇数 $u_h$ 满足

$$
at u_h\equiv-h\pmod d,\qquad\tau_h=u_h/(2d).
$$

这给出精确恒等式

$$
\left|2\sin\pi(\tau_h-m\rho_h)\right|
=|1+\zeta_{Ad}^{\gamma h}|,
$$

其中

$$
\boxed{
\gamma\equiv-\frac{b_0+2Nmt}{2t}\pmod d,\qquad
\gamma\equiv-mN\pmod A.
}
\tag{3.1}
$$

两分量皆为单位：第一条来自实际嵌入的合法性，第二条来自
$\gcd(m,NA)=1$。

端点仍位于 $\mathbb Q(\zeta_{Nd})^+$，因为端点角只含
$ab_0/N+R/d$，不需要加入导子 $ab_0$。
将全部常数升到 $D$ 次幂后，可以合法作圆分对数的 Galois 投影。

对最大 $A=a_*b_0$ 与最高有效 $\ell$ 导子使用引理 2.1。
前一分类证明完全适用：本原导子 $A d$ 杀掉端点和较低 $\ell$ 层，也杀掉其他 $A'=a'b_0<A$，因为
$A\mid A'$ 等价于 $a_*\mid a'$，不可能发生。
本原偶字符的加号弦 Fourier 分量为

$$
\chi(\gamma)(\chi(2)-1)
\{-\tau(\overline\chi)L(1,\chi)\}
\sum_{h=1}^{\lfloor Ad/N\rfloor}\chi(h)\ne0.
$$

故得到

$$
\boxed{\kappa_{t;b_0}\ne1
\quad\text{对所有非主合法 }t.}
\tag{3.2}
$$

这一结论保留了精确的相位、内部根和实际共轭。

若 $a_*b_0=1$，则 $a_*=b_0=1$。主问题的原关系已由 Lobachevsky 正性排除该方向，所以这里不需要此例。
在 $\Xi_{b_0}\ne0$ 的增长定理中，我们显式排除这个不满足引理条件的单指标单标签例；其他固定标签满足 (3.2)。

## 4. 尺度主项的符号与显式正质量

置 $d_0=J+1$，以避免把多项式次数与有效相位导子混淆。
对 $1\le\nu\le d_0$，定义

$$
H_\nu=\sum_{j\le\nu}c_j\ell^j
+\ell^{2\nu}\sum_{j>\nu}c_j\ell^{-j}.
$$

若 $t\ne0$ 且 $v_\ell(t)=\nu$，则体积系数就是 $H_\nu$；
$t=0\bmod D$ 对应 $H_{d_0}=C(\ell)$。
单位 $t$ 的系数为 $H_0=C(\ell^{-1})=0$。

**引理 4.1。**

$$
\boxed{\operatorname{sign}H_\nu=(-1)^{d_0-\nu}
\quad(1\le\nu\le d_0).}
\tag{4.1}
$$

证明可对 $J$ 归纳。增加最高滤波因子时，

$$
C_J(X)=(\ell^{2J-1}X-1)C_{J-1}(X),
$$

且

$$
H_\nu(C_J)=\ell^{2J}H_{\nu-1}(C_{J-1})
-H_\nu(C_{J-1})\quad(\nu\ge1).
$$

内部两项的符号相同；$\nu=1$ 使用 $H_0=0$；
最顶端使用 $H_{J+1}(C_J)=C_J(\ell)>0$。
初值 $J=1$ 为

$$
H_1=-(\ell^2-1),\qquad
H_2=(\ell-1)(\ell^2-1).
$$

故全部非零且符号如 (4.1)。

因为 $\ell>b_0$，主基准 $b_0$ 与 $\ell$ 互素。
被排除的不合法 $t\bmod\ell$ 属于单位 $t$ 类，系数本来为 $0$，所以不影响下面的和。
计数为

$$
n_\nu=(\ell-1)\ell^{d_0-\nu-1}\quad(1\le\nu<d_0),
\qquad n_{d_0}=1.
$$

真实相对范数 $N(U)=1$，或直接对这些有限和计算，给出

$$
\sum_{\nu=1}^{d_0}n_\nu H_\nu=0.
$$

定义

$$
\boxed{P_J=\frac12\sum_{\nu=1}^{d_0}n_\nu|H_\nu|.}
\tag{4.2}
$$

它既等于所有正 $H$ 的和，也等于负 $H$ 的绝对值之和，且至少包含顶端的 $C(\ell)$。
这证明 (1.3)–(1.4)。
以相对次数 $h=(\ell-1)\ell^J$ 为尺度，还得到精确下界

$$
\boxed{
\frac{P_J}{h}\ge
\ell^{J^2}\prod_{k=1}^J(1-\ell^{-2k}).
}
\tag{4.3}
$$

它衡量的是以下实际指数系数的量级。
该恒等式本身允许任意整数 $J$，但后面的渐近余项仍按固定 $J$ 证明，不能据此未经统一估计就排除增长 $J$ 的方案。

## 5. 真实乘积的首项，而非高度替代

令

$$
\mathcal T_\mu(b_0)
=\{t\bmod D:\gcd(b_0+2N\mu t,D)=1\},\qquad
h=|\mathcal T_\mu(b_0)|=(\ell-1)\ell^J.
$$

把集合分为

$$
T_+=\{t:-H_t\Xi_{b_0}>0\},\quad
T_-=\{t:-H_t\Xi_{b_0}<0\},\quad
T_0=\{t:H_t=0\}.
$$

沿固定剩余类，平方根的实际符号记为 $\eta_t$。
分块展开给

$$
\sigma_{b_0+2Nm t}V_m
=\eta_t\sqrt{\kappa_{t;b_0}}\,
\exp\left(-\frac{Nm}{\pi b_0}H_t\Xi_{b_0}\right)
(1+O(m^{-1})).
$$

当 $t\in T_+$，差值与该共轭本身渐近相等；
当 $t\in T_-$，差值趋于 $-1$；
当 $t\in T_0$，差值趋于
$\eta_t\sqrt{\kappa_{t;b_0}}-1\ne0$，其中非零性来自 (3.2)。

因此得到完整的真实相对范数首项

$$
\boxed{
\sigma_{b_0}R_m
=B_{b_0,\mu}
\exp\left(\frac{N}{\pi b_0}P_J|\Xi_{b_0}|m\right)
(1+O(m^{-1})),
}
\tag{5.1}
$$

其中非零常数为

$$
B_{b_0,\mu}
=\ell^{-h}(-1)^{|T_-|}
\prod_{t\in T_+}\eta_t\sqrt{\kappa_{t;b_0}}
\prod_{t\in T_0}
(\eta_t\sqrt{\kappa_{t;b_0}}-1).
\tag{5.2}
$$

这保留了实际符号和全部 generic 因子；它们在 (1.1) 的范围内不会隐藏指数小量，也不会仅凭未知的余项被丢弃。
取绝对值的对数即得定理 1.1。

## 6. 对最终范数问题的确切含义

在假设 $\Xi_1=0$ 下，前一笔记给出主基准嵌入

$$
\log|R_m|=-(2J+1)\log m+O(1).
$$

若另一个固定标签 $b_0$ 满足 $\Xi_{b_0}\ne0$，且选择的 $\ell$ 满足 (1.1)，本笔记则给出该实际共轭的严格正指数增长

$$
\log|\sigma_{b_0}R_m|=c_{b_0}m+O(1),\qquad c_{b_0}>0.
$$

因此相对范数下降本身并没有将剩余嵌入统一变成小量。若最后仍要得到 $|N_{E_0(m)/\mathbb Q}(R_m)|<1$，其他基域嵌入的真实差值乘积必须提供至少相应的负指数补偿。

一种足以完成路线的统一命题必须直接控制

$$
\sum_{\substack{\sigma:E_0(m)\hookrightarrow\mathbb R\\
\sigma\ne\mathrm{id}}}\log|\sigma R_m|
<(2J+1)\log m-\log|B_{\mathrm{id},\mu}|+o(1),
$$

并与同一个 $m,\ell,J,q$ 下的非零性和整数性配合。
本文只建立固定 $b_0$ 的精确渐近，**没有**将它错误地套用于随 $m$ 增长的全部基域标签，也没有证明该统一上界。


## 7. 新增的全常数多项式：需另作判别

同轮后续构造选取一个首一多项式 $P\in\mathbb Z[X]$，其根包括主基准完整 $\ell$ 纤维的全部带符号常数 $\lambda_t$，并把最小多项式的重复因子去除。
因此

$$
P(1)=0,\quad P'(1)\ne0,\quad P(0)=\pm1,\qquad \delta=\deg P.
$$

其新辅助数是

$$
R^{P}_m=N_{E_D(m)/E_0(m)}\big(P(V_m)/\ell\big).
\tag{7.1}
$$

它与前六节的 $R_m$ 不同。在原关系下，全部主基准纤维都趋于 $P$ 的根；这确实可给出至少

$$
R^{P}_m=O(m^{-(2J+1+h-1)})
$$

的相对范数小量，而不仅是旧辅助数的 $m^{-(2J+1)}$。

不能由 $\kappa_{t;b_0}\ne1$ 推出
$P(\eta_t\sqrt{\kappa_{t;b_0}})\ne0$。
下面为一个明确的固定标签子族提供所需的新判别。

### 7.1 原主纤维的常数字段

置

$$
F=\mathbb Q(\zeta_{NA_0D}).
$$

原主纤维每个 $\lambda_t$ 都满足

$$
\lambda_t^{2D}=\kappa_t^D\in F.
\tag{7.2}
$$

因为 $F/\mathbb Q$ 为 Galois 扩张，$\lambda_t$ 的每个代数共轭也满足其 $2D$ 次幂位于 $F$。
因此 $P$ 的**每个根** $\lambda$ 都满足

$$
\boxed{\lambda^{2D}\in F.}
\tag{7.3}
$$


### 7.2 加入一个真正的新素因子的基域标签

现在额外要求 $b_0$ 是奇素数且

$$
\boxed{b_0\nmid NA_0\ell.}
\tag{7.4}
$$

仍保留 (1.1)，并假设 $\Xi_{b_0}\ne0$。
对任意非主合法 $t$，第 3 节的非零 Fourier 投影使用的本原字符具有导子

$$
a_*b_0\,v,\qquad v=\ell^{J+1-v_\ell(t)}.
$$

这个导子包含 (7.4) 中的新素因子 $b_0$，因而该字符不能从 $F$ 的 Galois 群诱导。
第 3 节证明的非零投影不仅说明常数不等于 $1$，还说明

$$
\boxed{\kappa_{t;b_0}^{D}\notin F.}
\tag{7.5}
$$

这里在共同圆分域
$\mathbb Q(\zeta_{NA_0b_0D})$
中比较两个域；若元素来自 $F$，其沿这个本原字符的投影必为零。
较低尺度、其他支持及端点的消失仍按第 3 节逐项成立。

若 $\eta_t\sqrt{\kappa_{t;b_0}}$ 是 $P$ 的根，则由 (7.3)，其 $2D$ 次幂应在 $F$；这与 (7.5) 矛盾。
故

$$
\boxed{
P(\eta_t\sqrt{\kappa_{t;b_0}})\ne0
\quad(t\ne0).
}
\tag{7.6}
$$

这才是新 $P$ 辅助数所需的判别；它不是从旧 $\kappa\ne1$ 直接推出的。

### 7.3 新辅助数的真实指数率

当 $t\in T_+$，$V_t$ 指数增长，首一性给
$P(V_t)\sim V_t^\delta$。
当 $t\in T_-$，$V_t\to0$，且 $P(V_t)\to P(0)=\pm1$。
当 $t\in T_0$，(7.6) 给出非零极限。
因此真实相对范数满足

$$
\boxed{
\log|\sigma_{b_0}R^P_m|
=\delta\,\frac{N}{\pi b_0}
P_J|\Xi_{b_0}|\,m+O(1).
}
\tag{7.7}
$$

其完整非零首项常数是

$$
\ell^{-h}P(0)^{|T_-|}
\prod_{t\in T_+}\eta_t^\delta\kappa_{t;b_0}^{\delta/2}
\prod_{t\in T_0}P(\eta_t\sqrt{\kappa_{t;b_0}}).
$$

于是新 $P$ 带来的整个主基准纤维的多项式小量是真实收益；与此同时，在这个经过独立域判别的固定标签子族中，正指数通道也被精确乘以 $\delta$。

式 (7.7) 仍不控制所有随 $m$ 增长的基域嵌入。
它没有排除那些嵌入提供额外负项的可能，也没有宣称新 $P$ 辅助路线不可能成功。


## 8. 新 $P$ 的整体范数不会小于旧差值范数

由于 $P(1)=0$ 且 $P\in\mathbb Z[X]$，存在

$$
Q_P(X)=P(X)/(X-1)\in\mathbb Z[X].
$$

令

$$
A_m=(V_m-1)/\ell,\qquad B_m=P(V_m)/\ell.
$$

则在**同一个实际数域**中有

$$
\boxed{B_m=A_m\,Q_P(V_m).}
\tag{8.1}
$$

$V_m$ 是代数整数，故 $Q_P(V_m)$ 也是代数整数。
当原关系下的主嵌入非零定理确保 $B_m\ne0$ 时，两个因子均非零。
因此

$$
\boxed{
|N_{E_D(m)/\mathbb Q}(B_m)|
=
|N_{E_D(m)/\mathbb Q}(A_m)|
\,|N_{E_D(m)/\mathbb Q}(Q_P(V_m))|
\ge |N_{E_D(m)/\mathbb Q}(A_m)|.
}
\tag{8.2}
$$

同样可先向 $E_0(m)$ 取范数，再取绝对范数；结果完全相同。

这不否认主基准相对纤维中由 $m^{-(2J+1)}$ 改进到
$m^{-(2J+1+h-1)}$ 的真实局部收益。
式 (8.2) 则证明，该收益在其余所有嵌入中必须得到至少同等的真实乘积补偿。
第 7 节进一步定位了一个明确的补偿通道：在满足其全部条件的固定新素数标签 $b_0$ 处，实际正指数系数精确乘以 $\deg P$。

所以这个整数多项式操作能组织局部消去，但不能单凭消掉更多常数就降低该对象的绝对整数范数。
这个结论限于式 (8.1) 所定义的同域整数多项式后处理，不排除其他真正改变辅助数或完整算术费用的机制。



