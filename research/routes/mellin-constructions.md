# 合流矩与二维 Mellin：构造、证书及剩余接口

更新：2026-09-30。目标始终是一般有理角的 Milnor 猜想 B。固定偶分母 $M=2h$ 和不随逼近阶数改变的非零有理方向 $q$；$n,m$ 是辅助构造的阶数。以下族各有自己的有限和、误差和分母，原 [Rodrigues 主证明](../../proof/MAIN.md)的收尾仍见 [BLOCKER](../../proof/BLOCKER.md)。

来源是[合流矩阅读版](../../history/submissions/2026-09-30/CONFLUENT_MELLIN_READABLE.md)、[无限阶续推原稿](../../experiments/results/2026-09-30-infinite-continuation/REPORT_ZH.md)及[二维 Mellin 原稿](../../experiments/results/2026-09-30-pascal-mellin/REPORT_ZH.md)。下述全阶结论属于提交稿推导；本机有限复算的范围单列于[实验索引](../../experiments/README.md)。

## 一维合流矩：显式整系数替代逐阶求逆

沿用 $R_q(j)=\sum_{v=1}^{h-1}U_q(v)/(v+hj)^2$ 与组合尾项密度 $w_q$。取 $D=2(h-1)n$，定义

$$
C_h(j,n)=\frac{(h(j+n))!j!}{(hj)!(j+n)!(n!)^{h-1}},\qquad
P_n(x)=\sum_{j=0}^{D}(-1)^j\binom Dj C_h(j,n)^2x^j.
$$

阶乘赋值的每层 Landau 函数非负，故所有 $C_h(j,n)$ 为整数。设 $g_n$ 是系数的正公因子，$\widetilde P_n=P_n/g_n$、$A_n=P_n(-1)>0$、$c_n=C_h(D,n)^2$、$\widetilde A_n=A_n/g_n$。精确 Mellin 恒等式的分子在每个 $v/h+k$（$1\le v<h,0\le k<n$）有二重零点，因此同时消去普通矩和对数矩。合流 Chebyshev 系统给全部 $D$ 个零点位于 $(0,1)$，保证边界归一化非零。

令此前乘积公式的 $\widehat A_{j,n}=\prod_{v=1}^{h-1}\prod_{k=0}^{n-1}(hj+v+hk)$，则

$$
C_h(j,n)=\frac{h^n\widehat A_{j,n}}{(n!)^{h-1}}.
$$

因此两组原始系数只相差共同正有理因子，本原化后的无移位多项式是同一族。此前允许移位选择非零辅助数，续推稿进一步给以下固定有限和在充分大阶对所有非零有理方向统一非零：

$$
T_n(x)=\frac{\widetilde A_n-\widetilde P_n(x)}{1+x}
=\sum_{j=0}^{D-1}t_{n,j}x^j\in\mathbb Z[x],\qquad
\beta_n(q)=\frac1{\widetilde A_n}\sum_{j=0}^{D-1}t_{n,j}R_q(j).
$$

群谱在这里仅用于代数逼近矩阵的最终可逆性；不把指定实周期关系传播到其他周期。对所有实嵌入，提交稿给出

$$
|\xi_\sigma(q)-\sigma\beta_n(q)|\le E_n(q),\qquad
E_n(q)=\frac{7h\|q\|_1}{2}\left(\frac3{17}\right)^n\frac{c_n}{A_n}.
$$

设 $L_n=\operatorname{lcm}(1,\ldots,hD)$，则 $\widetilde A_nL_n^2\beta_n\in\mathcal O_K$。这覆盖全部有限处，但真实分母理想仍可能比该上界小。成功需对同一 $\beta_n$ 证明

$$
N\mathfrak d(\beta_n)E_n(M\|q\|_1+E_n)^{r-1}\longrightarrow0
$$

沿每个固定可能关系方向的同一无限子列成立。

## 已关闭的证书接法与仍开放的算术问题

无限阶续推稿 §7 不只报告有限失败：它证明上式把真实分母替换为 $(\widetilde A_nL_n^2)^r$ 后，在任何无限子列上都指数发散。进一步，允许任意 $K$ 系数多项式、全部系数理想公因子及对 $1/(1+x)$ 的最优一致逼近，**仍沿用整段 LCM 分母与一致范数乘积的证书**满足

$$
\liminf_{D\to\infty}\frac1D\log\mathcal U_K
\ge r\bigl(2h-\log(12+8\sqrt2)\bigr)>0.
$$

所以仅换核、增加次数、本原化或改善区间上确界不能修复这一证书。未被该结果排除的是：完整求和后额外的真实理想约消、比一致范数界更强的积分余项，或另造辅助对象。它不构成真实分母的同样下界，也不涵盖原 Rodrigues 的特殊余项。

圆分组合矩提供一个尚开放的构造入口。令 $F(z)=\int_0^1x^{z-1}p(x)dx$；对每个 $k$，所有目标方向的对数组合矩消去等价于

$$
\Phi_M(X)\mid\sum_{v=1}^{h-1}F'(k+v/h)(X^v-X^{M-v}).
$$

每个 $k$ 只有 $r$ 个独立有理条件。直接解压缩矩阵已经有限尝试，尚无兼顾低高度、边界非零和正净预算的全阶显式族。该入口需要可控的整数结构，以及超越上述已失败证书的算术或余项机制。

## 二维族：把目标周期留在低秩边界块

令 $G_q(t)=P_q(t)/(1+t^h)$。选择固定的代数正则化多项式 $Z_q$，使 $Z_q(t^h)G_q(t)\ge0$；必要时取固定有限扩域 $L$，并清成 $\mathcal O_L$ 系数。令 $d_L=[L:\mathbb Q]$、$p_0(x)=x^2(1-x)^2(1-2x)^2$、$F_m=Z_qp_0^m$。

二维矩 $\int x^ay^bG_q(xy)dxdy$ 在同相位移位下，非对角项的全部新增对数周期严格抵消。对 $M$ 的整数倍移位并展开 $F_m$，得到

$$
\mathcal I_{A,B}^{(m)}=F_m(-1)\xi_q\,\delta_{A,B}+c_{A,B}^{(m)},\qquad
c_{A,B}^{(m)}\in L.
$$

用下标 $0\le i,j\le n$ 构造 $N=(n+1)^2$ 阶有限代数矩阵 $A^0=(c_{i+k,j+l}^{(m)})$，记 $\Gamma_{n,m}=\det A^0$。在指定关系假设下它是正定 Gram 矩阵，故主行列式非零；其他嵌入保留周期残差，其系数矩阵秩恰为 $2n+1$。

取 $X=x^M,Y=y^M$，整可逆基

$$
1,X,\ldots,X^n,Y,\ldots,Y^n;\qquad
(XY-1)X^iY^j\quad(0\le i,j<n)
$$

把全部周期集中在左上角 $2n+1$ 阶块。右下角 $n^2$ 阶周期无关块的行列式 $\Delta_{n,m}$ 在指定嵌入中无条件为正。因 $XY-1=(xy)^{2h}-1$，该块在积分前消去 $1+(xy)^h$，具有多项式权重及有限 Cauchy 张量和的精确表示。

Pascal 换基保持行列式及其真实分母不变。Borchardt 恒等式须对合法展开后的 primitive Cauchy 项逐项使用，不能直接用于混合平方倒数核。归一化 $\Gamma/\Delta$ 是另一个代数数，须重新计入 $\Delta$ 分子带来的全部新素因子。

## 二维族的可验收接口

原稿 §6 固定同一矩阵的有理上界 $\mathcal B_{n,m}$（关系嵌入）与 $\mathcal C_{n,m}$（保留周期的各嵌入）。归一化族的完整净证书为

$$
\mathcal Q_{n,m}=
\frac{N\mathfrak d_L(\Gamma_{n,m}/\Delta_{n,m})}{|N_{L/\mathbb Q}\Delta_{n,m}|}
\mathcal B_{n,m}\mathcal C_{n,m}^{d_L-1}.
$$

这是下一步真正需要趋零的对象。为吸收一维 Hankel 的共同成本教训，直接将该证书改写为

$$
W_{n,m}=\log\frac{N\mathfrak d_L(\Gamma/\Delta)}{|N\Delta|}
+d_L\log\mathcal C_{n,m},\qquad
G_{n,m}=\log\frac{\mathcal C_{n,m}}{\mathcal B_{n,m}},\qquad
\log\mathcal Q_{n,m}=W_{n,m}-G_{n,m}.
$$

当 $\Gamma\ne0$ 时，所有嵌入保留周期的上界与整数范数给 $W_{n,m}\ge0$。共同三次衰减不能作为无条件净收益。由原稿有理证书，差额精确为

$$
G_{n,m}=\log\sum_{j=0}^{2n+1}\binom{(n+1)^2}{j}
\bigl(3888^m a_n^4\bigr)^j,\qquad
a_0=1, a_1=3, a_{n+1}=6a_n-a_{n-1}.
$$

固定 $m=O(n)$ 时差额为 $O(n^2)$。后续必须在同一子列上控制**归一化完整成本减去这个差额**。现有有限归一化改善没有提供该无限阶估计；常规逐项 LCM 预算亦不足。周期无关块的可识别整因子、归一化新素数以及所有移动素数层是可直接接入的算术对象。

## 其他已审计的迁移接口

无限阶续推稿还证明：原始尾项递推在无限多个移动素数处有不可消去的极项，故不能用固定有限局部化中的有限种子 Laurent 表示覆盖整个序列；自然镜像对数伴随及指定周期加权指数级数也有显式坏系数和公分母增长下界。这些结论只限制报告定义的接法。它们没有证明个别子式、子列或不同递推无法额外约消，更没有给出原 BLOCKER 的分母下界。
