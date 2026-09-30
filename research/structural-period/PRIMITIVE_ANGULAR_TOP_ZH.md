# p-整 angular primitive 权重的完整双 p 首层

相关：[截断 log 整数格](PRIMITIVE_TRUNCATED_LOG_DENOMINATOR_ZH.md)/[审定](PRIMITIVE_TRUNCATED_LOG_REVIEW_ZH.md)、[angular primitive 首层](PRIMITIVE_ANGULAR_TOP_ZH.md)/[审定](PRIMITIVE_ANGULAR_TOP_REVIEW_ZH.md)、[t=0 条件性最终非零](PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md)/[审定](PRIMITIVE_CONDITIONAL_NONVANISHING_REVIEW_ZH.md)。

2026-09-30。独立补充，已通过独立审读，见 [PRIMITIVE_ANGULAR_TOP_REVIEW_ZH.md](PRIMITIVE_ANGULAR_TOP_REVIEW_ZH.md)。全局 Hermite 系数理想与已审几何 Cartier 机制在此对接；不把有限分母上界误作实际分母等号。一般猜想未证。

## 1. 固定对象与条件

设 $F\in\mathbb Q[x,y]$ 为偶数次数 $2m$ 的齐次多项式，且对 $y\mapsto-y$ 不变。其圆周值写为
\[
F(\cos\theta,\sin\theta)=1+\mathcal D(P)(2\cos\theta),
\quad\mathcal D(P)=XP-(4-X^2)P'.
\]
所以共同 period 系数为1，angular primitive 的奇多项式为 $P$。要求

1. $P(X_a)=0$，$X_a=\zeta_M^a+\zeta_M^{-a}$，对全部本原 $a$；因此整个显式 log 项在 $K$ 中消失
2. $F$ 在相关顶点的消失阶至少 $t$，使 $0\le t\le m$ 的高极点公式可用
3. $p$ 为奇素数，$p\nmid2M$，$p>t$，$p^2>2m+2$
4. $P\in\mathbb Z_{(p)}[X]$，是整个多项式的 $p$-整性

对本原 Hermite 权重，grid 分母定理使条件4对所有 $p\nmid2M,p>2n$ 成立；又 $t\le2n$，故条件3的 $p>t$ 自动满足。仍须另保留 $p^2>2m+2$。

## 2. 首一 Chebyshev 基消去频率的额外 p 分母

写
\[
F=\sum_{k+l=2m}\lambda_{kl}z^kw^l,\quad z=x+iy,w=x-iy.
\]
由已证 period–log 分解，
\[
P(X)=\sum_{k>l}\frac{\lambda_{kl}}{k-l}U_{k-l-1}(X/2).
\tag{2.1}
\]
此处 $k-l$ 为正偶数，而 $U_j(X/2)$ 是首一整系数多项式。按奇数次数排列后，这是一组首一整三角基。因此
\[
\boxed{P\in\mathbb Z_{(p)}[X]\ \Longrightarrow\
\lambda_{kl}/(k-l)\in\mathbb Z_{(p)}\quad(k>l).}
\tag{2.2}
\]
无需假设频率本身不是 $p$ 的倍数。$Q=1+\mathcal D(P)$ 也 $p$-整，且其齐次化在 $z,w$ 中不新增分母。

注意：一般分解里还有 $(2-H_m-\log(2-X_a))P(X_a)$。必须先用条件1把这一**完整项**精确置零，再作局部估值。不能将其中的 $H_m$ 分开保留而多收一个 $p$。

## 3. 完整和的双 p 层只来自径向部分

记标准单纯形矩
\[
\mu_j(X)=\int_\Delta(u^2+Xuv+v^2)^jdu\,dv,
\quad S_h(X)=\sum_{j=0}^{h-1}\mu_j(X),\quad S_0=0.
\]
简单极点的完整代数项分解为
\[
A_{0,a}=-\sum_{j=0}^{m-1}\mu_j(X_a)+N_a.
\tag{3.1}
\]
非径向完整项 $N_a$ 是 (2.2) 的 $p$-整系数乘一次弦多项式积分，次数至多 $2m-1$；$p^2>2m+2$ 保证所有 $\mathfrak p\mid p$ 上
\[
v_{\mathfrak p}(N_a)\ge-1.
\]

高极点 Euler 递推为
\[
A_{t,a}=(-1)^t\binom mt A_{0,a}+\sum_{k=1}^t\gamma_{t,k}B_{k,a}.
\]
$p>t$ 使 $\gamma_{t,k}$ 为 $p$-整。完整 $F$ 在弦端点先作 $v^k(1-v)^k$ 整除，因该除数首项为单位，不破坏局部整性；$\alpha_a=2-X_a$ 在 $p\nmid M$ 时为单位。每个 $B_{k,a}$ 也只有一次多项式积分，故 $v_{\mathfrak p}(B_{k,a})\ge-1$。

因此非径向项和边界项不能改变 $p^{-2}$ 首层。

## 4. 真实求和后的 Frobenius 首系数

已审 `GEOMETRIC_COMPLETE_SUM_ARITHMETIC_ZH.md` §§3—4 的单纯形 Cartier 恒等式是
\[
p^2\sum_{j=0}^{m-1}\mu_j(X)
\equiv(X^2-4)^{(p-1)/2}S_{\lfloor m/p\rfloor}(X^p)\pmod p.
\tag{4.1}
\]
它的证明只用实际 degree $m$，不要求 $m=Ln$。由 $p^2>2m+2$，右侧小和的分母为 $p$ 单位。

令
\[
\nu_a=\frac{\zeta_M^a-\zeta_M^{-a}}{\zeta_M-\zeta_M^{-1}},\qquad
B_h(q)=\sum_{a\in I_M}q_a\nu_aS_h(X_a),
\]
\[
a_t(q)=-\sum_aq_a\nu_aA_{t,a},\quad h=\lfloor m/p\rfloor.
\]
在 $p\nmid2M$ 时原域不分歧，且
\[
\nu_a(X_a^2-4)^{(p-1)/2}\equiv\nu_p\sigma_p(\nu_a)\pmod p.
\]
合并得到
\[
\boxed{p^2a_t(q)\equiv
(-1)^t\binom mt\nu_p\sigma_p(B_h(q))\pmod p.}
\tag{4.2}
\]
这是完整辅助数的求和等式，不是逐项上界。未知 period 关系没有被共轭。

写 $m=hp+u$，$0\le u<p$。当 $u\ge t$，Lucas 公式给 $\binom mt\not\equiv0\bmod p$。若 $B_h(q)\ne0$，对固定 $h$（或固定有限 $h$ 集合）排除其分母/范数坏素数后，(4.2) 给每个 $\mathfrak p\mid p$ 的实际赋值恰为 $-2$。若 $u<t$，右边自动为零；若 $B_h(q)=0$，这一双层在该完整方向中确实消去。两种情形都还需分析单 $p$ 层，不能从零首层推出整性。

## 5. 降低 degree 会同时减少可见 conductor 层

本原 Hermite 构造只保证
\[
d=2m\le R(2n+1)+2n.
\]
因为 $d$ 为偶数，若 $R=2s$ 则 $m\le(2s+1)n+s$；若 $R=2s-1$ 则 $m\le2sn+s-1$。对 $p>2n$，有 $p\ge2n+1$，从而
\[
\boxed{h=\lfloor m/p\rfloor\le\lfloor R/2\rfloor.}
\tag{5.1}
\]
在 Hermite 族中 (5.1) 使 $h$ 始终属于一个固定有限集合，故第4节的坏素数排除确实可统一固定。

所以不能把原正幂族 $m=Ln$ 的阈值 $\lceil L/2\rceil-1$ 原样搬来。

已审导子 kernel 的代数映射 $B_h$ 本身不变：其共同 kernel 由满足 $d_\chi>H$ 的 odd 字符组成，$d_\chi=M/(f_\chi R_{f_\chi})$。但能实际探测的最大 $H$ 现在由 (5.1) 限制，可能留下更多方向。降低 degree 可以降低积分分母范围，同时也减少这套移动双层能看见的方向，必须一起记录。

## 6. 本补充完成什么

它证明 primitive 权重在好移动素数处不会凭空产生额外非径向双 $p$，也不会凭系数局部整性消掉由径向 degree 决定的真实双 $p$ 首层。新权重实际改变的是 degree、固定坏素数成本和单层剩余结构；对同一方向是否有新的完整 gcd 收益，仍须进一步算实际单层及全部有限处净量。

(2.1)—(4.2) 已与原 Cartier 推导作者独立交叉核对；本稿不使用有限 prime 扫描作无限结论。
