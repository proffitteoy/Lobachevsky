# 引理 5：真实分母理想的每阶精确公式

来源：[一般分母 Legendre 报告 §6](../../history/submissions/2026-09-25/GENERAL_N_LEGENDRE_REPORT_ZH.md)及 [Rodrigues 报告式 (22)](../../experiments/results/2026-09-26-rodrigues/REPORT_ZH.md)。本引理是数域中的一般事实，适用于 [MAIN](../MAIN.md) 的完整代数数 $b_m(q)$。

## Smith 公式

设 $[K:\mathbb Q]=r$、$0\ne b=v/D$，其中 $v\in\mathcal O_K$、$D\in\mathbb Z_{>0}$，不要求 $D$ 最简。选择 $\mathcal O_K$ 的整基，记乘以 $v$ 的整数矩阵为 $M_v$，其 Smith 不变量为 $s_1,\ldots,s_r$。则

$$
N\mathfrak d(b)=\prod_{i=1}^r\frac{D}{\gcd(D,s_i)}.
\tag{D1}
$$

**证明。** 考察加法群同态

$$
\mathcal O_K\longrightarrow\mathcal O_K/D\mathcal O_K,
\qquad x\longmapsto vx\pmod{D\mathcal O_K}.
$$

其核恰为 $\mathfrak d(b)$，所以分母理想的指数等于该映射的像大小。Smith 变换左右两侧的整数可逆矩阵模 $D$ 后仍可逆；对角元 $s_i$ 的像大小为 $D/\gcd(D,s_i)$。相乘即得 (D1)。

若 $\mathfrak g=(D,v)$，也可写成

$$
H_{\mathrm{fin}}(b):=\log N\mathfrak d(b)
=r\log D-\log N\mathfrak g.
\tag{D2}
$$

因为 $\mathcal O_K/(D,v)$ 是 $[D I_r\ M_v]$ 的余核，$N\mathfrak g=\prod_i\gcd(D,s_i)$。

## 接到固定的 Rodrigues 族

在[引理 2](02-algebraic-approximation.md)中，可取

$$
D_m=A_m\operatorname{lcm}(1,\ldots,4hm+r)^2,
\qquad v_m=D_mb_m(q)\in\mathcal O_K.
$$

将完整求和后的 $v_m$ 放入 (D1)，得到精确的 $N\mathfrak d(b_m(q))$。该过程计入所有有限素理想分支的约消。只取各项的公因子或只检查一个素数，不能替代 (D1) 的完整对象。

(D1) 是每阶恒等式；它没有断言不变量随 $m$ 的有利增长。[BLOCKER](../BLOCKER.md)要求的无限子列上净量趋零，仍须另行证明。

## 原完整和的局部实现

2026-09-30 [算法整合稿 §6](../../experiments/results/2026-09-30-arithmetic-integration/REPORT_ZH.md)直接计算完整分子。固定素数 $p$，记 $T=4hm+r$、$e=\lfloor\log_pT\rfloor$、$a=v_pA_m$、$c=2e+a$。则 $B_{p,m}=p^{2e}A_mb_m$ 在 $p$ 处整，且 $b_m=B_{p,m}/(p^cu)$，其中 $u=A_m/p^a$ 为 $p$ 单位。

在真正整基中，若乘以 $B_{p,m}$ 的局部 Smith 赋值为 $\nu_1,\ldots,\nu_r$，由 (D1) 得

$$
v_pN\mathfrak d(b_m)=\sum_{i=1}^r\max(0,c-\nu_i)
=\sum_{i=1}^r\bigl(c-\min(c,\nu_i)\bigr).
$$

这只需模 $p^c$ 的乘法矩阵，$c=0$ 时成本为零。完整分子的尾权重公式及多层消元见[算术路线](../../research/routes/rodrigues-arithmetic.md)。实现同时计入归一化素因子，包括大于 $T$ 的素数；按所有 $p\le T$ 及所有 $p\mid A_m$ 复原全局范数。此局部恢复公式是 (D1) 的具体计算形式，最后的无限阶估计仍未建立。

## 指定素数幂轨道的精确局部指数

[素数幂续稿 §§3—5](../../experiments/results/2026-09-30-prime-power-lift/prime_power_lift/REPORT_ZH.md)固定 $k$ 与奇素数 $p>4hk+r$，对 $m=kp^s$ 给出扭转完整整分子的稳定模幂展开。其首层为截断没有 $+r$ 的有限代数数 $C_k^{(0)}(q)$，该族的每个基阶有理矩阵非退化。若该首层在所有 $p$ 分支为单位，(D1) 精确给

$$
v_pN\mathfrak d(b_{kp^s})=r(2s+v_pA_{kp^s}).
$$

当 $k=1$ 时，除一个明确的有限坏素数集外，所有 $s\ge1$ 有 $v_pN\mathfrak d(b_{p^s})=2rs$。量词、坏集及稳定公式见[算术正文](../../research/routes/rodrigues-arithmetic.md)。此等式只涉及一个素数；其对数级成本不能直接决定阶数级的完整净预算。
