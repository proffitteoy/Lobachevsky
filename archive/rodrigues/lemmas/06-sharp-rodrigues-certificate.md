# 引理 6：原固定 Rodrigues 证书的正首项与准确预算

日期：2026-09-30。本引理不改变 [引理 2](02-algebraic-approximation.md) 的完整代数数 $b_m(q)$，也不改变 [引理 3](03-rodrigues-family.md#rational-certificate) 的有理证书 $\Delta_{M,m}$。新增的是该证书的精确渐近等价式，从而把 [BLOCKER](../BLOCKER.md) 的充分预算升级为准确等价预算。完整独立解析审定、任意阶有理余项区间与下一阶展开见[研究报告](../../../experiments/results/2026-09-30-analytic-certificate/REPORT_ZH.md)。

**这不是完整分母理想的上界；主猜想仍未证明。**

## 1. 几何卷积的正首项

沿用引理 3 的记号。对固定正非整数 $s$，令

$$
p_n(s)=\frac{\Gamma(n+1-s)}{\Gamma(1-s)\Gamma(n+1)},\qquad
S_n(s)=\sum_{j=0}^n2^{j-n}|p_j(s)|,\qquad
T_n^*(s)=\sum_{j=0}^n2^{j-n}|p_j'(s)|.
$$

Gamma 比值及其参数导数给出

$$
|p_n(s)|\asymp_s n^{-s},\qquad
|p_n'(s)|\sim |p_n(s)|\log n.
$$

对固定 $k$，有 $|p_{n-k}|/|p_n|\to1$、$|p_{n-k}'|/(|p_n|\log n)\to1$。将卷积分为 $k\le n/2$ 和 $k>n/2$：前半段的 Gamma 比值有固定常数控制；后半段至多是多项式倍 $2^{-n/2}$。因此可支配收敛给出

$$
S_n(s)\sim2|p_n(s)|,\qquad
T_n^*(s)\sim2|p_n(s)|\log n.
\tag{S1}
$$

此处 $s$ 固定且非整数；没有对随 $n$ 增长的参数声称一致性。

原证书的单项为

$$
D_{n,L}(s)=\mathcal B_{n,L}(s)
\left(S_n(s)H_{n,L}(s)+T_n^*(s)\right),
$$

其中 $\mathcal B_{n,L}(s)=n!/\prod_{j=0}^n(L+s+j)$、$H_{n,L}(s)=\sum_{j=0}^n(L+s+j)^{-1}$。因为

$$
\mathcal B_{n,L}(s)|p_n(s)|=|V_{n,L}(s)|,
\qquad H_{3m,m}(s)\longrightarrow\log4,
$$

式 (S1) 蕴含

$$
\boxed{D_{3m,m}(s)\sim2|V_{3m,m}(s)|\log m.}
\tag{S2}
$$

## 2. 原 $\Delta$ 的精确等价式

固定偶数 $M\ge4$，$h=M/2$、$r=\varphi(M)/2$，定义

$$
k_{\rm cert}=\min\{k:r<k\le r+h,\ h\nmid k\},\qquad
s_{\rm cert}=k_{\rm cert}/h.
$$

这是证书中第一个未剔除的指标，不是依赖 $q$ 的 $U_q$ 首个非零指标。$M=4$ 时 $s_{\rm cert}=3/2$；所有偶数 $M\ge6$ 都有 $s_{\rm cert}=(r+1)/h<1$。

由引理 3 已证的 $V/A_m$ 渐近式，

$$
\frac{|V_{3m,m}(s)|}{A_m}
\sim\frac{\sqrt5\,\pi}{12^s|\Gamma(1-s)|}
 m^{-s}4096^{-m}.
$$

原证书中的有限和全部为非负项，$s_{\rm cert}$ 是其中唯一最小参数。因此由 (S2)，

$$
\boxed{\Delta_{M,m}\sim c_Mm^{-s_{\rm cert}}\log m\,4096^{-m}},
\qquad
c_M=\frac{M\sqrt5\,\pi}
{2h^2\,12^{s_{\rm cert}}|\Gamma(1-s_{\rm cert})|}>0.
\tag{S3}
$$

原 $O_M(m^{-(r+1)/h}\log m\,4096^{-m})$ 上界保持正确；$M=4$ 时它不是最紧的幂次。

## 3. 固定完整范数量的准确预算

令 $H_{\mathrm{fin},m}(q)=\log N\mathfrak d(b_m(q))$、$Q=\|q\|_1$。对固定 $M,q$，由 (S3)，

$$
\begin{aligned}
\log\mathcal N_m(q)
={}&H_{\mathrm{fin},m}(q)-m\log4096-s_{\rm cert}\log m+\log\log m\\
&+\log c_M+r\log Q+(r-1)\log(M/2)+o(1).
\end{aligned}
\tag{S4}
$$

因此在任何同一趋于无穷的子列上，$\mathcal N_m(q)\to0$ 当且仅当

$$
H_{\mathrm{fin},m}(q)-m\log4096-s_{\rm cert}\log m+\log\log m
\longrightarrow-\infty.
\tag{S5}
$$

这里的“当且仅当”依赖正首项 (S3)，不能仅从原来的单边 $O$ 上界推出。式 (S5) 仍没有估计 $H_{\mathrm{fin},m}(q)$，所以 [BLOCKER](../BLOCKER.md) 的无限阶算术命题依旧未证。

## 4. 任意阶有理余项接口

对任意 $J\ge0$，有限几何恒等式给出

$$
T_{n,L}(s)=\sum_{j=0}^{J-1}(-1)^j[-V'_{n,L}(s+j)]
+(-1)^JT_{n,L}(s+J).
$$

最后一项的绝对值不超过原有理量 $D_{n,L}(s+J)$。对正有理 $s$，这给出完全有理的中心与半径；对固定非整数 $s,J$、$n=3m,L=m$，半径为

$$
O_{s,J}(|V_{3m,m}(s)|m^{-J}\log m).
$$

这是同一固定余项的任意固定多项式阶精度，未提升其 $4096^{-m}$ 指数。
