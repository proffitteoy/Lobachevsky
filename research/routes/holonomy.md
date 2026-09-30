# Holonomy：解析覆盖与分母成本

角色：探索日志和方法边界，不是 [MAIN](../../proof/MAIN.md) 的证明步骤。来源为 [Legendre 报告 §§4—6](../../history/submissions/2026-09-25/GENERAL_N_LEGENDRE_REPORT_ZH.md)及 [Rodrigues 两路线续稿 §§2—3](../../history/submissions/2026-09-26/RODRIGUES_TWO_ROUTES_READABLE.md)。对外部 CDT 定理的核验范围见[文献目录](../../literature/README.md)。

## 旧 Legendre 二次覆盖

旧族未归一化母函数满足 $\mathcal B_q^L=\xi_q\mathcal A_L-\mathcal E_q^L$，其中

$$
\mathcal A_L(z)=\frac1{2(1-z)}+\frac1{2\sqrt{1-6z+z^2}},\qquad
\alpha=3-2\sqrt2.
$$

$\mathcal E_q^L$ 在单位圆盘全纯。因此指定分支上，$\xi_q=0$ 等价于 $\mathcal B_q^L$ 在 $z=\alpha$ 全纯。报告还给出至多 $2h$ 维有理微分闭包与全部实嵌入的解析覆盖。

现用覆盖的解析预算为 $C_r=\log4-(r-1)\log(3+2\sqrt2)/(2r)$。按当前 $(h,h)$ 型最小公倍数标准证书计费，目标函数费用已经满足 $\tau_{\mathrm{std}}\ge7/4>\log4\ge C_r$，所以这一标准证书无正余量。它没有证明真实最小分母费用也如此大，更没有排除所有 holonomy 方法。

## Rodrigues：有理矩与完整残差必须分开

对 [Rodrigues 核](../../proof/lemmas/03-rodrigues-family.md)，定义 $V_{n,L}(s)=\int_0^1u^{s-1}K_{n,L}(u)\,du$，以及

$$
J_{n,L}(s)=\int_0^1\frac{u^{s-1}}{1+u}K_{n,L}(u)\,du,
\qquad T_{n,L}(s)=-\partial_sJ_{n,L}(s).
$$

有 $J(s)+J(s+1)=V(s)$、$T(s)+T(s+1)=-V'(s)$，但完整残差由 $T$ 构成。渐近 $T\sim-V'$ 不转移精确整数性或有理分母。

对既约 $s=a/h\in(0,1)$，续稿给出 $\log\operatorname{den}V_{3m,m}(s)=d_hm+o(m)$ 与 $\log\operatorname{den}V'_{3m,m}(s)=\widehat d_hm+o(m)$。单项最简分母指数不是完整周期的高度，也不是 CDT 的加权分母矩阵。对 $m\le N$ 的所有自然参数共同取分母，斜率分别仍为 $4hN+o(N)$ 和 $8hN+o(N)$；不能用单项节省替代全参数成本。

## 新解析域与待建输入

完整 $J,T$ 的正测度表示中，核变量满足 $0\le W\le27/256$，给出完整残差母函数在所有实嵌入上的解析域

$$
\Omega=\mathbb C\setminus(-\infty,-256/27].
$$

归一化母函数 $\mathcal A(z)=\sum_mA_{3m,m}z^m$ 来自 $u^3-z(1+u)^4(2+u)^3=0$ 的三个小根的留数和。续稿计算其代数次数为 **35**、函数域亏格为 **6**，正实临界值 $1/432$，延拓后的分支在 $z=0$ 还可能有 12 阶分歧。旧二次覆盖的预算不能搬到此对象。

虽然关系假设使 $\mathcal B_q=-\mathcal E_q$ 在 $\Omega$ 全纯，仍缺一个同时满足 CDT 所有条件的完整有理微分空间、独立性证明、分母矩阵、亚纯拉回及正预算。本页没有提供可调用的 CDT 收尾定理。此路线若取得结果，须明确说明怎样完成[主线缺口](../../proof/BLOCKER.md)或为什么足以正式替换当前证明链。旧版详细式号见[快照 §§8—9](../../archive/submissions/2026-09-26-main-proof-018.md)。

2026-09-28 的[五路线报告 §10](../../experiments/results/2026-09-28-all-routes/REPORT_ZH.md)还直接构造 $1,F_a,\vartheta F_a$ 的 $2r+1$ 维 $K(z)$ 微分闭包，并用不同极点的单值化增量说明函数域线性无关。但这些函数在 $z=1$ 全纯；指定实点值关系不自动消去奇点。报告没有补齐 CDT 的完整分母矩阵、关系依赖拉回和正预算，因此函数级结果不能提升为点值无关性。

2026-09-30 [闭合核查 §4](../../experiments/results/2026-09-30-closure-review/CLOSURE_REVIEW_ZH.md)记录提交者读取 CDT arXiv:2510.04156v1 HTML §2.1、Theorem 2.1 的范围：仍需有理系数独立 holonomic 函数、规定分母类型、共同亚纯拉回及严格正预算 $\log|\varphi'(0)|>\tau(b)$。固定精度自动性没有提供该不等式，本轮没有补齐定理输入。其文献读取是提交者记录，本地整合未重新审读全文。
