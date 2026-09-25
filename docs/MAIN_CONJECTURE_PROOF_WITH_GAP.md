# Milnor 猜想 B：一般分母的连续证明链与待证引理

更新：2026-09-25。本文的目标是**对每个 $N\ge3$** 证明 Milnor 猜想 B，而非只处理一个特殊分母。现有提交稿给出有理约化、每阶正规的正滤波构造、可认证误差、满维整数形式判据及有限阶代数非退化。下面按证明所需的依赖顺序把它们接起来，并明确停在尚未证明的无限阶算术引理。**目前不能称为主猜想的无条件证明。**“提交稿定理”表示原报告给出了全阶推导；本页未把有限证书或引用文献当作独立审稿。

## 1. 固定命题和系数域

令

$$
\Lambda(t)=-\int_0^t\log|2\sin u|\,du,\qquad
I_N=\{a:0<a<N/2,\ (a,N)=1\},\qquad
\theta_N=(\Lambda(\pi a/N))_{a\in I_N}.
$$

写 $r=|I_N|=\varphi(N)/2$。要证明的是 $\dim_{\mathbb Q}\langle\theta_N\rangle=r$，其中没有额外加入常数 $1$。$r=1$ 的 $N=3,4,6$ 由相应角度上 $\Lambda>0$ 直接完成；以下固定 $r\ge2$。对一般 $N$，论证必须排除**一个指定实嵌入**中的每个非零整数关系。全部 Galois 共轭评价组成的矩阵可逆，只说明合在一起不退化，不能代替这一步。

## 2. 先以有理变换统一到偶分母

若 $N$ 为奇数，二倍分布关系给出一个显式 $T_N\in GL_r(\mathbb Q)$，满足 $\theta_N=T_N\theta_{2N}$。令 $M=N$（偶数情形）或 $M=2N$（奇数情形），并把偶数情形的 $T_N$ 取为单位矩阵。该约化确实保持有理线性关系，因为变换矩阵在 $\mathbb Q$ 上可逆。提交稿还给出 $\|T_N\|_\infty\le2$、$\|T_N^{-1}\|_\infty\le3/2$；具体带符号置换和几何级数证明见[一般分母正滤波报告 §1](../history/submissions/2026-09-24/GLOBAL_FILTER_RESULTS_ZH.md)。

对偶数 $M$ 取共同的非零实数缩放

$$
\xi_{M,a}=\frac{2\Lambda(\pi a/M)}{\sin(2\pi/M)}
\qquad(a\in I_M).
\tag{1}
$$

全部坐标同乘一个因子不改变有理关系。再令 $\xi_N=T_N\xi_M$，问题等价于对 $\xi_N$ 排除非零整数关系。这里没有对各坐标分别乘代数系数。

## 3. 每阶都存在的代数逼近

固定偶数 $M\ge4$，记 $h=M/2$、$r=\varphi(M)/2$、$\zeta=e^{2\pi i/M}$、$K=\mathbb Q(\zeta+\zeta^{-1})$，并令

$$
u_k=\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}}\in K.
\tag{2}
$$

对任意在 $[0,1]$ 上非负且不恒零、满足 $A=R(-1)>0$ 的有理多项式 $R$，提交稿的 Type-I 辅助系统在**每一阶**可逆。关键不是数值秩：消去低阶系数后，其矩阵精确分解为

$$
\mathcal A_R=\operatorname{diag}(J_R(1),\ldots,J_R(r))S_M,\quad
J_R(v)=\int_0^1t^{v-1}(-\log t)R(t^h)\,dt>0,\quad
(S_M)_{v,a}=u_{av}.
\tag{3}
$$

$S_M$ 的行列式是非零 Vandermonde 乘积，故每个预设整数目标都有唯一辅助提升。这只证明有限代数系统正规，尚未证明实周期独立。[原报告 §2](../history/submissions/2026-09-24/GLOBAL_FILTER_RESULTS_ZH.md)给出了消元及行列式证明。

取 Chebyshev 正核 $R_d(t)=(1+T_d(1-2t))/2$，令 $A_d=R_d(-1)$。由原报告 §3 的有限和公式可算出 $b_{M,d}\in K^r$，不必求辅助矩阵的逆。尾项有严格的正积分上界

$$
\|\xi_M-b_{M,d}\|_\infty\le\delta_{M,d},
\qquad \delta_{M,d}\asymp_M(3+2\sqrt2)^{-d}.
\tag{4}
$$

奇分母再经 $T_N$ 传递。以有理根隔离把代数向量包成 $c_{N,d}\in\mathbb Q^r$、$\varepsilon_{N,d}\in\mathbb Q_{>0}$，仍有 $\|\xi_N-c_{N,d}\|_\infty\le\varepsilon_{N,d}=O_N((3+2\sqrt2)^{-d})$。这些数只由有限代数运算选出；未使用未知实周期来挑选近似。核次数是 $d$，而辅助多项式总次数约为 $hd$，后续整性预算必须计入后者。

## 4. 从逼近到真正足够的整数判据

对满秩整数矩阵 $Q$ 的各行 $q_i$，记 $C_{r-2}(Q)$ 为最大 $(r-2)$ 阶子式绝对值（$C_0=1$），$\Delta_{r-1}(Q)$ 为全部 $(r-1)$ 阶子式的正 gcd。用严格误差包络定义

$$
E_d(q)=|q\cdot c_{N,d}|+\varepsilon_{N,d}\|q\|_1,
\qquad
\Xi_d(Q)=\frac{C_{r-2}(Q)}{\Delta_{r-1}(Q)}
\max_i E_d(q_i).
\tag{5}
$$

**完成判据。** 若对这个固定 $N$，沿同一无限递增阶数构造满秩 $Q_d\in M_r(\mathbb Z)$，使 $\Xi_d(Q_d)\to0$，则 $\xi_N$ 的坐标在 $\mathbb Q$ 上线性无关。证明见[一般圆分报告 §4](../history/submissions/2026-09-24/GLOBAL_CYCLOTOMIC_RESULTS_ZH.md)和[整数行平衡报告 §1](../history/submissions/2026-09-25/RESULTS_ZH.md)：假定固定整数关系 $z\cdot\xi_N=0$，用 $z$ 替换 $Q_d$ 的合适一行；替换后的非零整数行列式至少为 $\Delta_{r-1}(Q_d)$，而沿 $Q_d\xi_N$ 一列展开后由 $(r-2)$ 阶子式和 (5) 控制，迫使 $\xi_N=0$，与其正坐标矛盾。这里要求误差在**同一个**满秩矩阵的所有行上共同趋零。

[整数行平衡报告 §2](../history/submissions/2026-09-25/RESULTS_ZH.md)进一步给出一个精确算法。设

$$
\mathcal G_d=I_r+\varepsilon_{N,d}^{-2}c_{N,d}c_{N,d}^{T},
\qquad
m_d=\min_{0\ne q\in\mathbb Z^r}q^T\mathcal G_dq.
\tag{6}
$$

有理 Gram LLL 与二的幂行缩放构造满秩 $Q_d$，并证明

$$
\Xi_d(Q_d)\le K_r
\frac{\sqrt{\varepsilon_{N,d}^2+\|c_{N,d}\|_2^2}}{\sqrt{m_d}},
\qquad K_r=2^{r+r(r-1)/4}\sqrt{r+1}.
\tag{7}
$$

因此，一条独立证明的 $m_d\to\infty$ 就会经 (7)、(5) 完成这个固定 $N$；对每个 $N$ 都证明后才得到主猜想 B。

## 5. 唯一不能用等价式偷换的步骤

对 (6) 的**指定**序列有

$$
m_d\longrightarrow\infty
\quad\Longleftrightarrow\quad
q\cdot\xi_N\ne0\quad
\text{对每个 }0\ne q\in\mathbb Z^r.
\tag{8}
$$

一个方向：若存在固定关系 $q\cdot\xi_N=0$，由误差包络可知 $q^T\mathcal G_dq$ 一致有界。反方向：若 $m_d$ 在无穷子列有界，由 $\mathcal G_d\succeq I_r$，最短向量只能来自一个有限整数集；取固定重复向量，令 $d\to\infty$ 即得到关系。所以 (8) 是**精确定位缺口**，不能作为逃逸证明。

目前主线需要的新引理是：对每个固定 $N$，利用其特有的算术结构，在不预设 $\mathbb Q$ 线性无关的前提下证明 (6) 的 $m_d\to\infty$；或者直接给出满足 (5) 的无限矩阵族。素数阶代数逼近构成基、局部赋值、连续实斜率、有限高度排除，都尚未给出这一步。旧固定余量局部因子加逐点取模证书对 $N\ge7$ 还受[误差斜率报告](../history/submissions/2026-09-24/ERROR_SLOPE_RESULTS_ZH.md)的全阶禁阻，不能拿它宣称判据已经趋零。

## 6. 可替代的全处算术收尾

[整数行平衡报告 §3](../history/submissions/2026-09-25/RESULTS_ZH.md)给出半周期有限代数和的有理基、充分大好素数阶的 Frobenius 同余，并对每个固定非零整数方向证明相应局部赋值。它们保证有限代数逼近不会在这些阶上退化，但一个非零代数数仍可在指定实嵌入指数趋零。

若反设某个固定 $q\cdot\xi_N=0$，令 $\beta_p=q\cdot T_N b_{M,p}$（偶分母时 $T_N=I$），需同时控制所有有限处。以分母理想 $\mathfrak d(\beta_p)$ 定义 $H_{\mathrm{fin}}(\beta_p)=\log N\mathfrak d(\beta_p)$。在当前实嵌入有 $|\beta_p|=O_q(\rho^{-p})$、其他共轭有界的条件下，非零主分式理想的范数给出

$$
1\le N\mathfrak d(\beta_p)\,|N_{K/\mathbb Q}(\beta_p)|
\le C_{N,q}\exp(H_{\mathrm{fin}}(\beta_p)-p\log\rho),
\qquad \rho=3+2\sqrt2.
\tag{9}
$$

故沿无限好素数子列证明 $p\log\rho-H_{\mathrm{fin}}(\beta_p)\to+\infty$ 是另一条充分收尾。一个素数处的赋值只控制高度的一部分；它不等于 (9) 的全处分母预算。[审计原稿](<../history/submissions/2026-09-25/RESEARCH_NOTE_ZH(1).md>)讨论了这一差别；其二次数域精确公式只适用于相应特例，不能未经证明直接移植到所有 $K$。

## 7. 调节子路线与新提交包在主证明中的位置

[角色调节子报告](../history/submissions/2026-09-24/CHARACTER_REGULATOR_RESULTS_ZH.md)的全部嵌入 regulator 非退化与模 $p$ 幂类满维，仍未给出固定实评价单射。要接上主猜想，须独立证明一个指定实周期关系迫使标准根单位首项在无限好素数上的固定幂下降。[审计](<../history/submissions/2026-09-25/RESEARCH_NOTE_ZH(1).md>)及[修复](../history/submissions/2026-09-25/REPORT_ZH.md)检验了若干直接接法，未给出这条桥梁。其固定阶修正、模 $p$ 共振与全阶发散是方法范围内的结论，不能写成主猜想的否定。

[2026-09-25 新提交报告](../history/submissions/2026-09-25/LOBACHEVSKY_ATTEMPT_REPORT_ZH.md)主要以一个特殊分母的两个周期为对象。它的分模逼近、二次数域分母公式、Catalan 正滤波下界和 Pochhammer germ 检验，可用于测试一般方法的成本及错误推理；报告没有给出对每个 $N$ 的 (5)、(8) 或 (9) 所需新引理。报告中的通用形式母函数恒等式也尚未附带可用于主猜想的全嵌入 holonomy 不等式。因此这包材料作为**特例方法审查**留在历史与实验区，不改变一般 $N$ 主线的完成状态。外部文献条目按[文献目录](../literature/README.md)的核验范围使用。

## 8. 证明停点

式 (1)—(7) 组成了可连续阅读的条件性证明：若对每个 $N$ 完成第 5 节的无限阶算术引理，主猜想 B 即成立；第 6、7 节给出不同但同样未证的收尾接口。**当前尚缺一条不循环的、对指定实评价有效的无限阶定理。** 历史提交稿和有限证书的位置见[历史索引](../history/README.md)与[实验索引](../experiments/README.md)。特殊分母的独立论证保留在[专题稿](N12_PROOF_WITH_GAP.md)，不再充当主猜想的默认入口。