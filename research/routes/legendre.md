# Legendre 正核与求和后约消

角色：保存旧核的算术路线及其精确停止位置；当前主线使用另一个固定构造，见 [MAIN](../../proof/MAIN.md)。本页记号限定于 Legendre 族。

## 核、误差和每阶分母

沿用偶分母的 $h,r,U_q,s_j$，令 $\rho=3+2\sqrt2$，取

$$
R_n^L(u)=\frac{1+P_n(1-2u)}2,\quad
A_n^L=\frac{1+P_n(3)}2,\quad
w_{0,n}^L=1,\quad w_{j,n}^L=\frac12\binom nj\binom{n+j}j\quad(j\ge1).
$$

权重是非负整数，$0\le R_n^L\le1$。因此每阶辅助系统正规。写 $B_n(q)=\sum_{j=0}^nw_{j,n}^Ls_j(q)$、$\beta_n(q)=B_n(q)/A_n^L$。其有理误差证书为 $M^2J_n^L(r+1)/(16A_n^L)$，其中

$$
J_n^L(v)=\sum_{j=0}^n\frac{(-1)^jw_{j,n}^L}{(hj+v)^2}>0.
$$

$A_n^L\asymp\rho^n/\sqrt n$，故误差上界的量级为 $\sqrt n\,\rho^{-n}$。来源：[Legendre 报告 §3](../../history/submissions/2026-09-25/GENERAL_N_LEGENDRE_REPORT_ZH.md)。

令 $\mathscr L_n=\operatorname{lcm}(1,\ldots,hn+r)$、$D_n=A_n^L\mathscr L_n^2$、$X_n=D_n\beta_n$、$C_n=\log N(D_n,X_n)$。[Smith 公式](../../proof/lemmas/05-denominator-ideal.md)给出 $H_{\mathrm{fin}}(\beta_n)=r\log D_n-C_n$。

## 真实未证条件

在固定关系假设下，范数反证需要沿无限好素数子列证明

$$
p\log\rho-H_{\mathrm{fin}}(\beta_p)-\tfrac12\log p\to+\infty,
$$

等价于同一子列上的充分算术条件

$$
C_p-\bigl((r-1)\log A_p^L+2r\log\mathscr L_p\bigr)\to+\infty.
\tag{L1}
$$

这是指定方法的收尾条件，不是已证明的高度界。

[公因子续稿 §§2—4](../../history/submissions/2026-09-25/GENERAL_N_GCD_REPORT_ZH.md)令 $m(q)=\min\{k\ge1:U_q(k)\ne0\}$，证明 $1\le m(q)\le r\le h/2$。对先合并圆分坐标、删除零项后的固定双重和，逐项标量公因子 $G_{n,q}$ 满足

$$
\log G_{n,q}=\kappa_{h,m}n+o(n),\qquad
\kappa_{h,m}=2h(1-1/m)+\frac{m}{h-m},\qquad
\lambda_{h,m}=2h-\kappa_{h,m}\ge3.
$$

即使计入逐项代数公因子，所得 $C_n^{\mathrm{term}}=r\log G_{n,q}+O_{M,q}(1)$ 仍在 (L1) 前留下正线性成本。完整求和后的额外约消 $R_n=C_n-C_n^{\mathrm{term}}\ge0$ 则尚未被控制；真正需要

$$
R_p-\bigl((r-1)\log A_p^L+2r\log\mathscr L_p-C_p^{\mathrm{term}}\bigr)
\to+\infty.
\tag{L2}
$$

逐项成本不是对真实分母高度的下界。有限记录没有证明 (L2)，也没有证明 $R_n=o(n)$。

## $M=8$ 的必要条件

[局部报告](../../experiments/results/2026-09-26-m8-local/REPORT_ZH.md)对本页的旧权重写 $q=(q_1,q_3)$、$s=q_1+q_3$、$e=q_1-q_3$。周期分解与正性保证潜在非零关系必须有 $se\ne0$，因而 $m(q)=1$；对照方向 $(1,-1)$ 的较低逐项成本不能用于关系方向。

若 $X_n=sP_n+\sqrt2eQ_n$，$P_n,Q_n\in\mathbb Z$，且 $c_n=\gcd(D_n,P_n,Q_n)$，则

$$
H_{\mathrm{fin}}(\beta_n(q))-\log A_n^L
\ge\log(\mathscr L_n^2/c_n)-\log|se|.
$$

故该范数法成功的必要条件是 $c_n/\mathscr L_n^2\to\infty$。尚未由实关系推出它，也未证明它不可能。这个必要条件限于旧权重。历史正文见[旧主稿 §§3、6](../../archive/submissions/2026-09-26-main-proof-018.md)；解析成本另见 [holonomy](holonomy.md)。
