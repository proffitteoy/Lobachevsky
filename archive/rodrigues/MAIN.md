# Rodrigues 完整和与整数范数判据

> 2026-12-14 归档。以下保留原稿的时间和判断。现行主线见[圆分路径条件证明](../../proof/MAIN.md)。

阅读导航整理：2026-10-07；数学主链更新：2026-09-30；主链数学材料基线：提交 `88538df`（#018），新增完整局部算法来自算法整合稿。**主猜想尚未证明。** 本文展开原算术路线的条件论证，依次讨论有理约化、Rodrigues 完整和、非零整数范数、最后的分母理想命题。读完本文即可知道已建立的逻辑链和准确停点；六份引理文件保存计算细节与来源；第六份补充同一误差证书的准确首项。

以下解析结论来自既有提交稿的全阶推导，本文重新组织其依赖，不将文档整理或有限计算视为独立审定全部证明。唯一保留的待证命题是 [B：完整分母理想的净量趋零](BLOCKER.md)。

其他方法的阅读层已同步至 2026-10-06（接入前项目基线 `45c04b0`，新增[五路线续推](../../research/routes/five-routes-20261005/REPORT_READABLE_ZH.md)、[双变量界与完整饱和商精算](../../research/routes/continuation-20261005/REPORT_READABLE_ZH.md)、[同商核心算术](../../research/routes/core-arithmetic-20261005/REPORT_READABLE_ZH.md)、[条带与 CRT 整数表示](../../research/routes/strip-reduction-20261005/REPORT_READABLE_ZH.md)及[核格与块递推](../../research/routes/kernel-lattice-20261005/REPORT_READABLE_ZH.md)），涵盖原对象的稀疏阶限制、原域 Mellin 商、全局 source transport、新 Schur／Jacobi 完整算术、规范 source 重构与扩大范围的完整局部耦合、N=12 平方约消质量门槛、饱和商直接解析界，以及共同周期、moving 辅助数及[饱和内部组合新商](../routes/mellin-constructions.md#saturated-interior)；其输入与开放接口见[当前证明地图](../routes/ACTIVE_PROOF_MAP_ZH.md)和[推进接口](../research-main-direction-action.md)。这些构造尚未接通完整整数矛盾，本篇的数学对象、条件链与未证命题保持原式。

全局 source 的[完整返回](../../research/routes/full-source-return-20261006/REPORT_READABLE_ZH.md)、[无损滤波及 B 配对公式](../../research/routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md)、[限定输入数值评价](../../research/routes/b-pairing-evaluation-20261006/REPORT_READABLE_ZH.md)和必要[前置证明](../../research/routes/source-global-connection-20261006/REPORT_READABLE_ZH.md)已接入，来源与复算见[三轮记录](../../history/docs/source-three-intake-2026-10-06.md)。完整有限部公式属于候选 transport 方法，未证明一般配对非零或 CDT 负预算；下文 Rodrigues 数学正文及 BLOCKER 保持。

候选方法的[新 N12 行列式](../../research/routes/catalan-determinant-20261007/REPORT_READABLE_ZH.md)与[一般体积／regulator](../routes/ACTIVE_PROOF_MAP_ZH.md#volume-regulator)已于2026-10-07接入，核验见[新三轮记录](../../history/docs/general-three-intake-2026-10-07.md)。新族无限子列非零仍缺完整净预算，完整谱仍缺指定坐标有理单射性；下文数学主链及 BLOCKER 保持。

## 1. 目标与有理约化

定义

$$
\Lambda(t)=-\int_0^t\log|2\sin u|\,du,\qquad
I_N=\{a\in\mathbb Z:0<a<N/2,\ (a,N)=1\}.
$$

Milnor 猜想 B 断言：对每个 $N\ge3$，数族 $(\Lambda(\pi a/N))_{a\in I_N}$ 在 $\mathbb Q$ 上线性无关。目标数族不加入常数 $1$。$N=3,4,6$ 的数族只有一个正数，结论成立。其余情形固定一个 $N$。

记 $\theta_N=(\Lambda(\pi a/N))_{a\in I_N}$。若 $N$ 为奇数，二倍分布关系及奇性、周期性给出

$$
\theta_N=T_N\theta_{2N},\qquad T_N\in GL_r(\mathbb Q),
\qquad r=\varphi(N)/2=\varphi(2N)/2.
$$

具体地，若 $P,J$ 是相应的带符号置换矩阵，则 $T_N=2(I-2P)^{-1}J$；有限阶的 $P$ 保证逆矩阵存在且为有理矩阵。偶数情形取 $M=N$，奇数情形取 $M=2N$。因此只须在每个偶分母 $M\ge4$ 排除有理关系，见[引理 1](lemmas/01-rational-reduction.md)。

对固定的偶数 $M$，设 $h=M/2$、$r=\varphi(M)/2$，共同归一化为

$$
\xi_a=\frac{2\Lambda(\pi a/M)}{\sin(2\pi/M)},\qquad a\in I_M.
$$

所有坐标同乘一个非零实数，故有理关系不变。接下来固定任意 $0\ne q\in\mathbb Z^r$，反设 $\xi_q:=\sum_aq_a\xi_a=0$。

## 2. 构造不含未知周期的代数逼近

令 $\zeta=e^{2\pi i/M}$、$K=\mathbb Q(\zeta+\zeta^{-1})$，在指定实嵌入中写

$$
u_k=\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}}\in\mathcal O_K,
\qquad U_q(k)=\sum_{a\in I_M}q_au_{ak},\qquad
s_j(q)=\sum_{k=1}^{hj+r}\frac{U_q(k)}{k^2}.
$$

Fourier 公式给出 $\xi_q=\sum_{k\ge1}U_q(k)/k^2$。对每个整数 $m\ge1$，定义

$$
a_{j,m}=\binom{3m}{j}\binom{4m+j}{3m},\qquad
A_m=\sum_{j=0}^{3m}a_{j,m},\qquad
b_m(q)=\frac1{A_m}\sum_{j=0}^{3m}a_{j,m}s_{m+j}(q)\in K.
$$

这是一个完全有限的代数和。$A_m$ 是正整数，最高截断指标是 $4hm+r$；计算 $b_m(q)$ 不需要知道 $\xi_q$。定义与整性细节见[引理 2](lemmas/02-algebraic-approximation.md)。

## 3. 完整余项同时给出衰减与非零性

取有符号核

$$
K_{n,L}(u)=\frac1{n!}\frac{d^n}{du^n}
\bigl(u^{n+L}(1-u)^n\bigr),\qquad
C_q(t)=\sum_{v=1}^hU_q(r+v)t^{r+v-1}.
$$

由 $U_q(k+h)=-U_q(k)$，先完整求和得到精确恒等式

$$
A_m\bigl(\xi_q-b_m(q)\bigr)
=(-1)^m\int_0^1\frac{C_q(t)(-\log t)}{1+t^h}
K_{3m,m}(t^h)\,dt.
$$

[引理 3](lemmas/03-rodrigues-family.md)给出显式有理数 $\Delta_{M,m}>0$。对每个实嵌入 $\sigma:K\hookrightarrow\mathbb R$，令

$$
\xi_\sigma(q)=\sum_{k\ge1}\frac{\sigma(U_q(k))}{k^2},\qquad Q=\|q\|_1.
$$

则

$$
|\sigma b_m(q)-\xi_\sigma(q)|\le Q\Delta_{M,m},\qquad
|\xi_\sigma(q)|\le MQ/2,
\qquad
\Delta_{M,m}=O_M\!\left(m^{-(r+1)/h}\log m\,4096^{-m}\right).
$$

这里 $\xi_\sigma(q)$ 是通过共轭代数系数定义的收敛级数。仅指定实嵌入中的 $\xi_q$ 被反设为零。

还须保证用于范数的代数数确实非零。令

$$
k_* =\min\{r<k\le r+h:U_q(k)\ne0\},\qquad s_*=k_*/h.
$$

$q\ne0$ 保证集合非空，且 $s_*$ 非整数。完整余项具有非零首项

$$
\xi_q-b_m(q)=c_{M,q}(-1)^m m^{-s_*}4096^{-m}
\bigl(\log m+O_{M,q}(1)\bigr),\qquad c_{M,q}\ne0.
$$

因此在固定关系 $\xi_q=0$ 的假设下，$b_m(q)\ne0$ 对所有充分大的 $m$ 成立。这一全阶非零性和有理误差证书都用于下一步。

## 4. 非零整数范数判据

对非零 $b\in K$，定义真实分母理想

$$
\mathfrak d(b)=\{x\in\mathcal O_K:xb\in\mathcal O_K\},
\qquad N\mathfrak d(b)=[\mathcal O_K:\mathfrak d(b)].
$$

$b\mathfrak d(b)$ 是非零整理想，所以

$$
N\mathfrak d(b)\,|N_{K/\mathbb Q}(b)|
=N\bigl(b\mathfrak d(b)\bigr)\in\mathbb Z_{\ge1}.
$$

在关系假设下，指定嵌入中的 $|b_m(q)|\le Q\Delta_{M,m}$，其余 $r-1$ 个嵌入中有 $|\sigma b_m(q)|\le Q(M/2+\Delta_{M,m})$。相乘得

$$
1\le N\mathfrak d(b_m(q))\,|N_{K/\mathbb Q}b_m(q)|
\le\mathcal N_m(q),
$$

$$
\mathcal N_m(q):=
N\mathfrak d(b_m(q))\,Q^r\Delta_{M,m}
\bigl(M/2+\Delta_{M,m}\bigr)^{r-1}.
$$

这就是本构造的整数判据，完整证明见[引理 4](lemmas/04-integer-criterion.md)。[引理 5](lemmas/05-denominator-ideal.md)给出每阶真实分母理想的 Smith 精确公式，以及新补齐的完整分子—归一化任意精度局部恢复算法；它们本身不提供随 $m$ 增长的上界。

## 5. 唯一缺口及条件性结论

**待证命题 B。** 对每个固定偶数 $M\ge4$、每个固定非零整数向量 $q$，若指定实嵌入中 $\xi_q=0$，则存在严格递增的整数序列 $m_j\to\infty$，使

$$
\boxed{\mathcal N_{m_j}(q)\longrightarrow0.}
$$

该命题的完整量词、固定对象和验收要求集中在 [BLOCKER.md](BLOCKER.md)。它须由独立的无限阶算术估计证明，不能先引用待证的线性无关性。

**若命题 B 成立**，则对任意假定关系，沿上述子列最终有 $b_{m_j}(q)\ne0$ 且 $\mathcal N_{m_j}(q)<1$，与第 4 节的整数下界矛盾。故每个偶分母的 $\xi_a$ 在 $\mathbb Q$ 上线性无关；经第 1 节的共同缩放和有理可逆约化，得到所有 $N\ge3$ 的 Milnor 猜想 B。

**证明在命题 B 处停止。** 当前材料没有证明这个无限阶估计。

[闭合核查](../../experiments/results/2026-09-30-closure-review/CLOSURE_REVIEW_ZH.md)进一步澄清：按以上主链引理，命题 B 成立可推出猜想；猜想若成立，命题 B 的关系前提则没有实例。因此该条件性命题在这一框架内与目标逻辑等价，“集中成一个缺口”不能度量证明距离。若对每个假定关系都能在已保证辅助数非零的某阶证明严格的 $\mathcal N_m(q)<1$，也足以反证该关系；目前没有覆盖全部固定对象的这种定理。

新素数幂续稿提供指定轨道的增长精度展开和局部分母等式，完整接法见[引理 5](lemmas/05-denominator-ideal.md)与[算术正文](../routes/rodrigues-arithmetic.md)。固定精度自动性、有限代数非退化及局部轨道等式均不替代本节的完整净量估计。主证明仍在原命题处停止。
