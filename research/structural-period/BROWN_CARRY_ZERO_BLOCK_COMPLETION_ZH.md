# 零块方法在整个 t<p 窗口的完整积分

2026-10-01。独立短补稿，已通过独立审读，见 [BROWN_CARRY_ZERO_BLOCK_COMPLETION_REVIEW_ZH.md](BROWN_CARRY_ZERO_BLOCK_COMPLETION_REVIEW_ZH.md)；不改已冻结或在审源。沿用 CARRY_ZERO_BLOCK_SMITH 的同一矩阵、同一 Γ、同一 highest-layer rank 论证。没有增加有限域非消去假设。

## 1. 更大的合法窗口

设 L≥5，a=L−2≥3，D≥1、J≥0，N=(D+1)²。取 good p∤2M，满足

\[
2aJ+(a+1)D<p\le2aJ+2(a+1)D.
\tag{1.1}
\]

下端与 t_max=4J+4D 的差是

\[
(2a-4)J+(a-3)D\ge0.
\]

故整个窗口仍满足 p>t_max，所有 Euler boundary 仍只单层。为使有限 D 的所有层数界完全明确，同时要求 p≥5 及 p²>2m_max+2，其中 m_max=L(2J+2D)+2D。这两个附加条件在固定 L、J/D→κ、D 充分大时对整个窗口自动成立；有限初始 D 不用于后面的渐近结论。

令 c=p−2aJ，w=i+aj，w_max=(a+1)D。与前稿完全相同，p²A 的 w+w'<c 部分为零。故

\[
r_2\le\min\{A_D(p),2H_D(p),N\},
\]

其中 A_D=#{w≥c−w_max}、H_D=#{2w≥c}。旧 carry-row 在此窗口仍准确支付 N+A_D：p≤2m_* 对所有行成立，与前稿上端相同。因此新的额外节省为 A_D−min(A_D,2H_D,N)，没有重复扣除前一 row carry。

## 2. 完整的连续计数

记 W=U_1+aU_2，其中 U_1、U_2 独立均匀分布于[0,1]，m=a+1。写其 tail 函数 F_a(s)=P(W≥s)。在 (1.1) 中 c/D 遍历 (m,2m)，所以每个 prime 的额外节省除以 D² 趋于

\[
F_a(x-m)-2F_a(x/2),\quad m\le x\le2m.
\tag{2.1}
\]

该量非负，且 2F_a(x/2)≤1。可直接由

\[
F_a(s)=\begin{cases}
1-s^2/(2a),&0\le s\le1,\\
1+1/(2a)-s/a,&1\le s\le a,\\
(m-s)^2/(2a),&a\le s\le m
\end{cases}
\]

逐段验证；格点误差统一为 O(D)。

整个积分无需分很多窗口：

\[
\begin{aligned}
\int_m^{2m}F_a(x-m)\,dx&=E[W]=m/2,\\
\int_m^{2m}2F_a(x/2)\,dx&=4E[(W-m/2)_+].
\end{aligned}
\]

令 X=U_1−1/2、Y=a(U_2−1/2)。给定 X=x，因 |x|≤1/2≤a/2，直接积分得到 E|Y+x|=a/4+x²/a。因此

\[
E|X+Y|=a/4+1/(12a),\quad
4E[(W-m/2)_+]=a/2+1/(6a).
\]

所以

\[
\boxed{\int_m^{2m}[F_a(x-m)-2F_a(x/2)]dx
=\frac12-\frac1{6a}.}
\tag{2.2}
\]

PNT 的同一分部求和证明于是把前稿 L≥5 的 1/(2a) 改进为 1/2−1/(6a)。这两个数不能相加：前稿上部 2D 窗口包含于当前扩大窗口，必须以新常数替换旧常数。

## 3. 同一 Γ 的最终显示式

L=4 时 t<p 的下端截断使前稿 r/4 保持不变。L≥5 时用 (2.2)。定义

\[
s_L=\begin{cases}
1/4,&L=4,\\
1/2-1/[6(L-2)],&L\ge5.
\end{cases}
\]

则对于 L≥4，J/D→κ，得到

\[
\limsup\frac{\log\Delta_D}{DN}
\le C_{\rm row}(M,\kappa)-r(4\kappa+3)-r s_L.
\]

该上界仍未使已审 rectangle/原点 polydisc 的粗证书变负。rank 上界一般仍为 Θ(D²)=Θ(p²)，而非 O(p)。更内侧 t≥p 的完整 boundary 层及下一 Smith 层仍未控制。
