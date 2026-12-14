# 引理 3：Rodrigues 完整余项、误差证书与非零性

记号沿用[引理 2](02-algebraic-approximation.md)。本页整理 [2026-09-26 Rodrigues 报告式 (2)—(20)](../../../experiments/results/2026-09-26-rodrigues/REPORT_ZH.md)的全阶推导。原报告的有限验证范围见[实验索引](../../../experiments/README.md)，不作为下述全阶结论的证明依据。

## 1. 完整余项恒等式

逐项微分得

$$
K_{n,L}(u)=\frac1{n!}\frac{d^n}{du^n}
\bigl(u^{n+L}(1-u)^n\bigr)
=\sum_{j=0}^n(-1)^ja_{j;n,L}u^{L+j}.
$$

将引理 2 的尾项公式代入整个有限加权和，得到

$$
A_{n,L}\bigl(\xi_q-b_{n,L}(q)\bigr)
=(-1)^L\int_0^1\frac{C_q(t)(-\log t)}{1+t^h}
K_{n,L}(t^h)\,dt.
\tag{R1}
$$

这里先完成求和，再估计右端。令

$$
T_{n,L}(s)=\int_0^1\frac{u^{s-1}(-\log u)}{1+u}K_{n,L}(u)\,du.
$$

换元 $u=t^h$ 后，(R1) 右端为 $(-1)^Lh^{-2}\sum_{v=1}^hU_q(r+v)T_{n,L}((r+v)/h)$。

## 2. Mellin 计算与完整余项渐近

有限展开积分或 Rodrigues 分部积分给出

$$
V_{n,L}(s)=\int_0^1u^{s-1}K_{n,L}(u)\,du
=\frac{\prod_{j=1}^n(j-s)}{\prod_{j=0}^n(L+s+j)}.
\tag{R2}
$$

为处理完整的 $1/(1+u)$，置 $f_s(u)=u^{s-1}/(1+u)$、$p_j(s)=\prod_{a=1}^j(a-s)/j!$、$p_0(s)=1$。比较 $f_s(u(1-z))$ 的 $z^n$ 系数得精确式

$$
\frac{(-1)^n}{n!}f_s^{(n)}(u)
=\frac{u^{s-n-1}}{1+u}
\sum_{k=0}^n\left(\frac{u}{1+u}\right)^kp_{n-k}(s).
\tag{R3}
$$

固定非整数 $s>0$。在一个小复邻域内，$p_n(s)=\Gamma(n+1-s)/(\Gamma(1-s)\Gamma(n+1))$；对 $k\le n/2$，$p_{n-k}/p_n=1+O_s(k/n)$。因 $u/(1+u)\le1/2$，其余尾项指数小，而小 $k$ 的几何和为 $1+u$。由 (R3) 得统一于 $0<u\le1$ 的估计

$$
\frac{(-1)^n}{n!}f_s^{(n)}(u)
=u^{s-n-1}p_n(s)\bigl(1+O_s(n^{-1})\bigr).
$$

分部积分 $n$ 次，端点项由 $u^{n+L}(1-u)^n$ 消失。再在上述复邻域作参数导数估计，若 $L/n$ 留在 $(0,\infty)$ 的紧子区间，则

$$
T_{n,L}(s)=-V'_{n,L}(s)
+O_s\!\left(|V_{n,L}(s)|\log n/n\right).
\tag{R4}
$$

主线取 $n=3m,L=m$。Stirling 展开给出

$$
V_{3m,m}(s)=
\frac{\sqrt{2\pi}\,3^{1/2-s}}{4^{s+1/2}\Gamma(1-s)}
m^{-s-1/2}(27/256)^m\bigl(1+O_s(m^{-1})\bigr),
$$

$$
-\frac{V'_{3m,m}(s)}{V_{3m,m}(s)}
=\log m+\log12-\psi(1-s)+O_s(m^{-1}).
$$

另一方面，由二项式定理及系数积分，

$$
A_m=[z^{3m}](1+z)^{4m}(2+z)^{3m}
\sim\sqrt{\frac3{10\pi m}}\,432^m.
\tag{R5}
$$

系数积分在单位圆上的唯一最大模点为 $z=1$；归一化被积函数在 $z=e^{it}$、$t=0$ 的对数为 $-5t^2/6+O(t^3)$，局部 Gaussian 积分给出 (R5)，其余部分指数小。

## 3. 非零首项

固定非零整数向量 $q$，设 $k_* =\min\{r<k\le r+h:U_q(k)\ne0\}$。若该集合为空，反周期性会使 $U_q$ 恒零，离散正弦正交性进而迫使 $q=0$，矛盾。

令 $s_*=k_*/h$。因为 $r+h\le3h/2$，该区间唯一可能的 $h$ 倍数是 $h$，但 $U_q(h)=0$，所以 $s_*$ 非整数。不同非零项的参数至少相差 $1/h$，将 (R4)、(R5) 合入 (R1) 得

$$
\begin{aligned}
\xi_q-b_m(q)
={}&(-1)^m\frac{\sqrt5\,\pi\,U_q(k_*)}
{h^2\,12^{s_*}\Gamma(1-s_*)}
m^{-s_*}4096^{-m}\\
&\times\left[\log m+\log12-\psi(1-s_*)
+O_{M,q}(m^{-1/h}\log m)\right].
\end{aligned}
\tag{R6}
$$

首项系数非零。因此在 $\xi_q=0$ 的假设下，$b_m(q)\ne0$ 对所有充分大 $m$ 成立。该论证不要求 $m$ 为素数。

<a id="rational-certificate"></a>
## 4. 显式有理误差证书

仅有渐近式不足以定义每阶的算术检验量。对正有理数 $s$，定义

$$
\begin{aligned}
S_n(s)&=\sum_{j=0}^n2^{j-n}|p_j(s)|,&
T_n^*(s)&=\sum_{j=0}^n2^{j-n}|p'_j(s)|,\\
\mathcal B_{n,L}(s)&=\frac{n!}{\prod_{j=0}^n(L+s+j)},&
H_{n,L}(s)&=\sum_{j=0}^n\frac1{L+s+j},\\
D_{n,L}(s)&=\mathcal B_{n,L}(s)
\bigl(S_n(s)H_{n,L}(s)+T_n^*(s)\bigr).
\end{aligned}
\tag{R7}
$$

在 (R3) 中对参数作负导数，经 Rodrigues 分部积分后，使用 $u/(1+u)\le1/2$、$1/(1+u)\le1$ 及 Beta 积分，得到 $|T_{n,L}(s)|\le D_{n,L}(s)$。全部量由有理运算计算，也覆盖 $p_j(s)=0$ 的情形。

固定主线使用的证书为

$$
\Delta_{M,m}=\frac{M}{4h^2A_m}
\sum_{\substack{r<k\le r+h\\h\nmid k}}D_{3m,m}(k/h)
\in\mathbb Q_{>0}.
\tag{R8}
$$

引理 2 的 $|\sigma U_q(k)|\le M\|q\|_1/4$ 与 (R1)、(R7) 共同给出

$$
|\sigma b_m(q)-\xi_\sigma(q)|\le\|q\|_1\Delta_{M,m}.
\tag{R9}
$$

由 (R7) 中的几何卷积、Gamma 比值渐近及 (R5)，

$$
\Delta_{M,m}=O_M\!\left(m^{-(r+1)/h}\log m\,4096^{-m}\right).
$$

这是同一个完整余项的有理上界。完整范数判据使用 (R8) 的实际值。

## 5. 每阶辅助系统正规性

若同时使用原 Type-I 辅助表示，取 $R_{n,L}=(-1)^LK_{n,L}$。其第 $v$ 个低阶矩为 $(-1)^L(-V'_{n,L}(v/h))/h^2$。由 $0<v/h\le1/2$，(R2) 给出 $V>0$ 且

$$
\frac{V'_{n,L}(s)}{V_{n,L}(s)}
=-\sum_{j=1}^n\frac1{j-s}-\sum_{j=0}^n\frac1{L+s+j}<0.
$$

故这些矩非零。圆分矩阵 $S_M=(u_{av})$ 非奇异：写 $t_a=\zeta^a+\zeta^{-a}$，则 $u_{av}=u_aQ_{v-1}(t_a)$，其中 $Q_{v-1}$ 是首一的 $v-1$ 次多项式；各 $u_a\ne0$、$t_a$ 互异，行列式为非零 Vandermonde 乘积。低阶矩的对角矩阵乘 $S_M$ 因而可逆。

这说明有符号构造仍每阶正规。主线的范数反证实际使用 (R6)、(R8)、(R9)，不以正规性替代无限阶分母估计。

## 6. 独立审定与证书正首项补充

2026-09-30 的[独立解析报告](../../../experiments/results/2026-09-30-analytic-certificate/REPORT_ZH.md)审定上述完整恒等式、参数微分、非零首项与有理证书，并补充任意阶有理余项区间。[引理 6](06-sharp-rodrigues-certificate.md)进一步证明原固定 $\Delta_{M,m}$ 的正首项等价式，使完整分母理想的对数预算成为准确充要条件。这里没有替换本页 (R8) 的证书，也没有证明尚缺的算术估计。
