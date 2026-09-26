# Milnor 猜想 B：一般分母的连续证明链与待证引理

更新：2026-09-26。本文的目标是**对每个 $N\ge3$** 证明 Milnor 猜想 B，而非只处理一个特殊分母。现有提交稿给出有理约化、每阶正规的正滤波与有符号完整和构造、可认证误差、满维整数形式判据及有限阶代数非退化。下面按证明所需的依赖顺序把它们接起来，并明确停在尚未证明的无限阶算术引理。**目前不能称为主猜想的无条件证明。**“提交稿定理”表示原报告给出了全阶推导；本页未把有限证书或引用文献当作独立审稿。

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

### 同一主线中的 Legendre 替换

[一般分母 Legendre 报告 §3](../history/submissions/2026-09-25/GENERAL_N_LEGENDRE_REPORT_ZH.md)在不改动目标周期和有理系数域的前提下，另取

$$
R_d^L(u)=\frac{1+P_d(1-2u)}2,\qquad
A_d^L=\frac{1+P_d(3)}2,\qquad
w^L_{0,d}=1,\quad
w^L_{j,d}=\frac12\binom dj\binom{d+j}j\ (j\ge1).
\tag{5}
$$

这里 $P_d$ 是 Legendre 多项式。中央二项式的偶性证明所有 $w^L_{j,d}$ 为非负整数，且 $0\le R_d^L\le1$。令 $s_{a,j}=\sum_{k=1}^{hj+r}u_{ak}/k^2$，取 $b^L_{a,d}=(A_d^L)^{-1}\sum_{j=0}^dw^L_{j,d}s_{a,j}$。因此 (3) 的每阶正规性同样适用，端点仍是原来指定的整数目标。报告从尾积分给出完全有理的误差证书

$$
|\xi_{M,a}-b^L_{a,d}|
\le\frac{M^2}{16A_d^L}J_d^L(r+1),\qquad
J_d^L(v)=\sum_{j=0}^d\frac{(-1)^jw^L_{j,d}}{(hj+v)^2}>0.
\tag{6}
$$

$A_d^L\asymp\rho^d/\sqrt d$，故这一证书的量级为 $\sqrt d\,\rho^{-d}$。它保留了指数率，却比前述 Chebyshev 证书多出 $\sqrt d$，后文的范数预算必须保留这个因子。报告 §3.3 还证明充分大好素数阶的同型 Frobenius 同余和固定整数方向的局部赋值 $-2$；它们保证有限代数近似非退化，不保证真实实周期没有关系。
## 4. 从逼近到真正足够的整数判据

对满秩整数矩阵 $Q$ 的各行 $q_i$，记 $C_{r-2}(Q)$ 为最大 $(r-2)$ 阶子式绝对值（$C_0=1$），$\Delta_{r-1}(Q)$ 为全部 $(r-1)$ 阶子式的正 gcd。用严格误差包络定义

$$
E_d(q)=|q\cdot c_{N,d}|+\varepsilon_{N,d}\|q\|_1,
\qquad
\Xi_d(Q)=\frac{C_{r-2}(Q)}{\Delta_{r-1}(Q)}
\max_i E_d(q_i).
\tag{7}
$$

**完成判据。** 若对这个固定 $N$，沿同一无限递增阶数构造满秩 $Q_d\in M_r(\mathbb Z)$，使 $\Xi_d(Q_d)\to0$，则 $\xi_N$ 的坐标在 $\mathbb Q$ 上线性无关。证明见[一般圆分报告 §4](../history/submissions/2026-09-24/GLOBAL_CYCLOTOMIC_RESULTS_ZH.md)和[整数行平衡报告 §1](../history/submissions/2026-09-25/RESULTS_ZH.md)：假定固定整数关系 $z\cdot\xi_N=0$，用 $z$ 替换 $Q_d$ 的合适一行；替换后的非零整数行列式至少为 $\Delta_{r-1}(Q_d)$，而沿 $Q_d\xi_N$ 一列展开后由 $(r-2)$ 阶子式和 (7) 控制，迫使 $\xi_N=0$，与其正坐标矛盾。这里要求误差在**同一个**满秩矩阵的所有行上共同趋零。

[整数行平衡报告 §2](../history/submissions/2026-09-25/RESULTS_ZH.md)进一步给出一个精确算法。设

$$
\mathcal G_d=I_r+\varepsilon_{N,d}^{-2}c_{N,d}c_{N,d}^{T},
\qquad
m_d=\min_{0\ne q\in\mathbb Z^r}q^T\mathcal G_dq.
\tag{8}
$$

有理 Gram LLL 与二的幂行缩放构造满秩 $Q_d$，并证明

$$
\Xi_d(Q_d)\le K_r
\frac{\sqrt{\varepsilon_{N,d}^2+\|c_{N,d}\|_2^2}}{\sqrt{m_d}},
\qquad K_r=2^{r+r(r-1)/4}\sqrt{r+1}.
\tag{9}
$$

因此，一条独立证明的 $m_d\to\infty$ 就会经 (9)、(7) 完成这个固定 $N$；对每个 $N$ 都证明后才得到主猜想 B。

## 5. 唯一不能用等价式偷换的步骤

对 (8) 的**指定**序列有

$$
m_d\longrightarrow\infty
\quad\Longleftrightarrow\quad
q\cdot\xi_N\ne0\quad
\text{对每个 }0\ne q\in\mathbb Z^r.
\tag{10}
$$

一个方向：若存在固定关系 $q\cdot\xi_N=0$，由误差包络可知 $q^T\mathcal G_dq$ 一致有界。反方向：若 $m_d$ 在无穷子列有界，由 $\mathcal G_d\succeq I_r$，最短向量只能来自一个有限整数集；取固定重复向量，令 $d\to\infty$ 即得到关系。所以 (10) 是**精确定位缺口**，不能作为逃逸证明。

目前主线需要的新引理是：对每个固定 $N$，利用其特有的算术结构，在不预设 $\mathbb Q$ 线性无关的前提下证明 (8) 的 $m_d\to\infty$；或者直接给出满足 (7) 的无限矩阵族。素数阶代数逼近构成基、局部赋值、连续实斜率、有限高度排除，都尚未给出这一步。旧固定余量局部因子加逐点取模证书对 $N\ge7$ 还受[误差斜率报告](../history/submissions/2026-09-24/ERROR_SLOPE_RESULTS_ZH.md)的全阶禁阻，不能拿它宣称判据已经趋零。

## 6. 可替代的全处算术收尾

[整数行平衡报告 §3](../history/submissions/2026-09-25/RESULTS_ZH.md)给出半周期有限代数和的有理基、充分大好素数阶的 Frobenius 同余，并对每个固定非零整数方向证明相应局部赋值。它们保证有限代数逼近不会在这些阶上退化，但非零代数数仍可在指定实嵌入指数趋零。

先对前述 Chebyshev 族说明范数法。若反设固定 $q\cdot\xi_N=0$，令 $\beta_p=q\cdot T_Nb_{M,p}$（偶分母时 $T_N=I$）。以分母理想 $\mathfrak d(\beta_p)$ 定义 $H_{\mathrm{fin}}(\beta_p)=\log N\mathfrak d(\beta_p)$。在指定嵌入有 $|\beta_p|=O_q(\rho^{-p})$，其余嵌入有界；充分大好素数阶有 $\beta_p\ne0$。因此

$$
1\le N\mathfrak d(\beta_p)|N_{K/\mathbb Q}(\beta_p)|
\le C_{N,q}\exp(H_{\mathrm{fin}}(\beta_p)-p\log\rho).
\tag{11}
$$

沿无限好素数子列证明 $p\log\rho-H_{\mathrm{fin}}(\beta_p)\to+\infty$，才足以得到矛盾。这是充分完成方式，不是已经证明的高度界。[先前审计](<../history/submissions/2026-09-25/RESEARCH_NOTE_ZH(1).md>)已指出一个素数处的赋值只控制高度的一部分。

### 实际分母理想如何精确计算

[Legendre 报告 §6](../history/submissions/2026-09-25/GENERAL_N_LEGENDRE_REPORT_ZH.md)把原来的二次域公式推广到任意次数数域。若 $K$ 次数为 $r$，$\beta=v/D\ne0$，$v\in\mathcal O_K$、$D>0$，乘以 $v$ 的整基矩阵有 Smith 不变量 $s_1,\ldots,s_r$，则

$$
N\mathfrak d(\beta)
=\prod_{i=1}^r\frac{D}{\gcd(D,s_i)},\qquad
H_{\mathrm{fin}}(\beta)
=\sum_{i=1}^r\log\frac{D}{\gcd(D,s_i)}.
\tag{12}
$$

证明只需考察映射 $\mathcal O_K\to\mathcal O_K/D\mathcal O_K,\ x\mapsto vx$：其核为分母理想，Smith 变换在模 $D$ 后仍可逆。式 (12) 不要求 $D$ 最简，也不以粗共同分母冒充真实分母。它是每阶精确公式，**不自动给出随阶数增长的有利上界**。

### Legendre 族的明确成本和未证增益

对固定偶分母 $M$ 与固定非零整数方向 $q$，令 $T_n=hn+r$、$\mathscr L_n=\operatorname{lcm}(1,\ldots,T_n)$，并记

$$
B_n(q)=\sum_{j=0}^nw^L_{j,n}
 \sum_{k=1}^{hj+r}\frac{U_q(k)}{k^2},\quad
U_q(k)=\sum_{a\in I_M}q_au_{ak},\quad
\beta_n(q)=\frac{B_n(q)}{A_n^L},\quad
D_n=A_n^L\mathscr L_n^2.
\tag{13}
$$

奇分母先做固定的有理变换，再清除其固定分母。设 $X_n=D_n\beta_n\in\mathcal O_K$、$\mathfrak g_n=(D_n,X_n)$、$C_n=\log N\mathfrak g_n$。式 (12) 化为精确恒等式

$$
H_{\mathrm{fin}}(\beta_n)=r\log D_n-C_n.
\tag{14}
$$

由于 Legendre 误差有 $\sqrt p$ 因子，假定关系下的范数反证要求沿无限好素数子列证明

$$
p\log\rho-H_{\mathrm{fin}}(\beta_p)-\tfrac12\log p\longrightarrow+\infty.
\tag{15}
$$

由 $\log A_p^L=p\log\rho-\tfrac12\log p+O(1)$，这等价于同一子列上的**充分算术条件**

$$
C_p-\bigl((r-1)\log A_p^L+2r\log\mathscr L_p\bigr)
\longrightarrow+\infty.
\tag{16}
$$

它不是主猜想的必要条件，也未由本轮证明。

[后续公因子报告 §§2–4](../history/submissions/2026-09-25/GENERAL_N_GCD_REPORT_ZH.md)先对固定方向精确处理可见的逐项公因子。令 $m(q)=\min\{k\ge1:U_q(k)\ne0\}$。Vandermonde 行列式保证 $1\le m(q)\le r\le h/2$。先合并圆分坐标、删掉 $U_q(k)=0$ 的项，再对仍保留的双重和逐项取标量 gcd $G_{n,q}$。提交稿证明

$$
\log G_{n,q}=\kappa_{h,m}n+o_{M,q}(n),\qquad
\kappa_{h,m}=2h(1-1/m)+\frac{m}{h-m}.
\tag{17}
$$

它还允许逐项代数公因子，记所得理想范数对数为 $C_n^{\mathrm{term}}$，并证明 $C_n^{\mathrm{term}}=r\log G_{n,q}+O_{M,q}(1)$。这里计入了方向自身的初始 Fourier 消去。由素数定理，逐项证书在 (16) 的目标前仍留下正线性成本

$$
\bigl((r-1)\log\rho+r\lambda_{h,m}\bigr)n+o(n),
\qquad
\lambda_{h,m}=2h-\kappa_{h,m}
=\frac{2h}{m}-\frac{m}{h-m}\ge3.
\tag{18}
$$

这是**当前固定双重和表示及逐项抽因子证书的限制**，不是对真实 $H_{\mathrm{fin}}$ 的下界。完整求和还能出现额外约消 $R_n=C_n-C_n^{\mathrm{term}}\ge0$；真实分母的收尾条件正是

$$
R_p-\bigl((r-1)\log A_p^L
+2r\log\mathscr L_p-C_p^{\mathrm{term}}\bigr)
\longrightarrow+\infty.
\tag{19}
$$

第二轮没有证明 (19)，也没有证明 $R_p=o(p)$。[该报告 §6](../history/submissions/2026-09-25/GENERAL_N_GCD_REPORT_ZH.md)把求和后的约消写成尾权重和，并给出大素数模平方及全部有限素数层的 Smith 局部公式。它们使每个固定阶的 $R_n$ 可以精确检验，仍不能把 93 份有限记录外推为 (19)。

### $M=8$ 对旧 Legendre 范数路线的约束

[2026-09-26 局部报告](../experiments/results/2026-09-26-m8-local/REPORT_ZH.md)只检查本节 (13)—(19) 的旧 Legendre 权重。令 $q=(q_1,q_3)$、$s=q_1+q_3$、$e=q_1-q_3$。在 $K=\mathbb Q(\sqrt2)$ 中，$q\cdot\xi_8=sL(2,\chi_{-8})+\sqrt2 eG_{\rm Cat}/4$，两个级数均为正。因此，任何假定的非零关系必须满足 $se\ne0$，特别是 $U_q(1)=s\ne0$，在 (17) 应取 $m(q)=1$。已知非关系的对照方向 $(1,-1)$ 有 $m=2$；不能把它较低的逐项门槛用于潜在关系方向。

设 $P_n,Q_n\in\mathbb Z$ 是 $X_n(q)=\mathscr L_n^2B_n(q)=sP_n+\sqrt2 eQ_n$ 的两个坐标，$D_n=A_n^L\mathscr L_n^2$，并置与方向无关的 $c_n=\gcd(D_n,P_n,Q_n)$。二次整数格的精确分母公式给出，对固定 $se\ne0$，

$$
H_{\rm fin}(\beta_n(q))-\log A_n^L
\ge \log\frac{\mathscr L_n^2}{c_n}-\log|se|.
\tag{20}
$$

所以，若旧族的范数判据在该方向沿同一无限子列成功，即左侧趋于 $-\infty$，则**必要**有 $c_n/\mathscr L_n^2\to\infty$。报告也把公共约消与已知非关系方向 $(1,0)$ 的约消量相连，并将 $\mathscr L_n$ 层与 $A_n^L$ 层分开计费。这没有证明“实关系蕴含公共因子增长”，也没有证明增长不可能；该必要条件属于指定旧族，不能移给下一节的新核。

## 7. 完整和的 Rodrigues 替换与真实分母缺口

[2026-09-26 Rodrigues 报告](../experiments/results/2026-09-26-rodrigues/REPORT_ZH.md)保持第 1—2 节的原目标。固定偶数 $M$，沿用 $h=M/2$、$r=\varphi(M)/2$、$U_q(k)$，记 $\xi_q=q\cdot\xi_M$、$s_j(q)=\sum_{k\le hj+r}U_q(k)/k^2$。反周期性给出**整个**尾项

$$
\xi_q-s_j(q)=(-1)^j\int_0^1
\frac{C_q(t)t^{hj}(-\log t)}{1+t^h}\,dt,\qquad
C_q(t)=\sum_{v=1}^hU_q(r+v)t^{r+v-1}.
\tag{21}
$$

对整数 $n,L\ge0$ 取有符号 Rodrigues 多项式及其正整数权重：

$$
K_{n,L}(u)=\frac1{n!}\frac{d^n}{du^n}
\bigl(u^{n+L}(1-u)^n\bigr)
=\sum_{j=0}^n(-1)^j a_{j;n,L}u^{L+j},
\quad a_{j;n,L}=\binom nj\binom{n+L+j}{n},
\quad A_{n,L}=\sum_ja_{j;n,L},
\quad b_{n,L}(q)=\frac{\sum_ja_{j;n,L}s_{L+j}(q)}{A_{n,L}}.
\tag{22}
$$

将 (21) **先完整求和**再估计，得到

$$
A_{n,L}(\xi_q-b_{n,L}(q))=(-1)^L\int_0^1
\frac{C_q(t)(-\log t)}{1+t^h}K_{n,L}(t^h)\,dt.
\tag{23}
$$

新核 $(-1)^LK_{n,L}$ 有符号，却仍每阶正规。其低阶 Mellin 矩来自有理函数

$$
V_{n,L}(s)=\int_0^1u^{s-1}K_{n,L}(u)\,du
=\frac{\prod_{j=1}^n(j-s)}{\prod_{j=0}^n(L+s+j)}.
\tag{24}
$$

在 $s=v/h\in(0,1)$、$1\le v\le r$ 时，$V_{n,L}>0$ 且 $V'_{n,L}<0$。故低阶矩 $(-1)^L(-V'_{n,L}(v/h))/h^2$ 非零；与 (3) 的非奇异圆分矩阵相乘，得到每阶辅助正规性。这里用的是矩的非零性，不要求核非负。

取 $n=3m,L=m$，核次数 $d=4m$，记 $A_m=A_{3m,m}$、$b_m=b_{3m,m}$。报告证明 $A_m\sim\sqrt{3/(10\pi m)}\,432^m$。若 $k_*=\min\{r<k\le r+h:U_q(k)\ne0\}$、$s_*=k_*/h$，完整余项有非零首项

$$
\xi_q-b_m(q)=c_{M,q}(-1)^m m^{-s_*}4096^{-m}
\bigl(\log m+O_{M,q}(1)\bigr),\qquad c_{M,q}\ne0.
\tag{25}
$$

原报告式 (16) 给出 $c_{M,q}$ 的显式值及带 digamma 函数的更精细余项。与旧 Legendre 族按**同一核次数** $d=4m$ 和同一最高截断指标 $hd+r$ 比较，新指数为 $8^{-d}$，旧指数为 $\rho^{-d}$。报告还构造完全有理的显式误差证书 $\Delta_{M,m}=O_M(m^{-(r+1)/h}\log m\,8^{-d})$。若反设 $\xi_q=0$，(25) 保证 $b_m(q)\ne0$ 对所有充分大的 $m$ 成立，不必挑选好素数。

令 $\mathfrak d(b_m(q))$ 为**完整代数和**的真实分母理想，$Q=\|q\|_1$。在假定 $\xi_q=0$ 下，指定嵌入由误差证书控制，其余嵌入由周期级数绝对上界控制，故

$$
1\le N\mathfrak d(b_m(q))\,|N_{K/\mathbb Q}b_m(q)|
\le\mathcal N_m(q):=
N\mathfrak d(b_m(q))Q^r\Delta_{M,m}
\bigl(M/2+\Delta_{M,m}\bigr)^{r-1}.
\tag{26}
$$

每一阶的 $N\mathfrak d$ 可由 (12) 的 Smith 不变量精确计算；共同整数分母 $A_m\operatorname{lcm}(1,\ldots,hd+r)^2$ 只是粗上界。**新族的未证收尾**是：在某固定非零整数关系假设下，独立证明同一无限子列上 $\mathcal N_m(q)\to0$。有限阶的真实分母计算不能推出这个极限；(19) 属于旧权重，也不能移植成新核的现成引理。奇分母由第 2 节的有理约化接入。

## 8. Legendre 解析分支与 holonomy 的成本边界

[Legendre 报告 §4](../history/submissions/2026-09-25/GENERAL_N_LEGENDRE_REPORT_ZH.md)把未归一化的母函数写成 $\mathcal B_q^L(z)=\xi_q\mathcal A_L(z)-\mathcal E_q^L(z)$，其中

$$
\mathcal A_L(z)=\frac1{2(1-z)}
+\frac1{2\sqrt{1-6z+z^2}},\qquad
\alpha=3-2\sqrt2=\rho^{-1},
\tag{27}
$$

且 $\mathcal E_q^L$ 在单位圆盘全纯。因此，在指定延拓分支上，$\xi_q=0$ 当且仅当 $\mathcal B_q^L$ 在 $z=\alpha$ 全纯；非零时平方根分支真正存在。报告还给出至多 $2h$ 维的显式有理微分闭包和全部实嵌入的解析覆盖。这把一个真实关系翻译成可核对的分支消失条件，但“若关系则消失”仍不是“关系不可能”的证明。

[同报告 §5](../history/submissions/2026-09-25/GENERAL_N_LEGENDRE_REPORT_ZH.md)对现有覆盖算出解析预算 $C_r=\log4-\frac{r-1}{2r}\log\rho$。按当前 $(h,h)$ 型最小公倍数标准证书给目标函数计费时，即使其他辅助函数的分母成本全设为零，费用下界仍为 $\tau_{\mathrm{std}}\ge7/4>\log4\ge C_r$。所以**这一指定 holonomy 证书**无法给出正余量。该不等式没有证明真实最小分母也如此昂贵；式 (12) 与求和后约消正是可能降低实际费用的入口。
## 9. Rodrigues 完整和的两条进一步路线及其停止位置

[2026-09-26 两路线续稿](../history/submissions/2026-09-26/RODRIGUES_TWO_ROUTES_READABLE.md)接着第 7 节的**同一个完整和**研究算术与解析。先分清三个对象：第 7 节的有理 Mellin 矩 $V_{n,L}(s)$，含完整分母 $1/(1+u)$ 的积分 $J_{n,L}(s)$，以及其参数导数 $T_{n,L}(s)=-\partial_sJ_{n,L}(s)$。真正的 Rodrigues 残差是

$$
A_{3m,m}\xi_q-B_{3m,m}(q)
=\frac{(-1)^m}{h^2}\sum_{v=1}^hU_q(r+v)
T_{3m,m}((r+v)/h).
\tag{28}
$$

确有 $J(s)+J(s+1)=V(s)$、$T(s)+T(s+1)=-V'(s)$，但这只是移位关系。第 7 节用到的 $T(s)\sim -V'(s)$ 是渐近式；它**不能**转移有理分母、整数性或 CDT 微分基。以下核固定为 $n=3m,L=m$，奇分母仍先按第 2 节有理约化。

### 9.1 最简分母算清了什么

对既约 $s=a/h\in(0,1)$，续稿由大素数赋值阶梯函数、固定模数素数定理和小素数界证明

$$
\log\operatorname{den}V_{3m,m}(s)=d_hm+o(m),\qquad
\log\operatorname{den}V'_{3m,m}(s)=\widehat d_hm+o(m).
\tag{29}
$$

$d_h,\widehat d_h$ 的显式积分和分段有理公式在原报告 §2.1；它们是**单个有理数**的实际最简分母指数，不是完整残差的高度，更不是 CDT 的加权 denominator-type 矩阵。报告还把 $m\le N$、所有自然参数 $s=a/h$ 的分母同时取最小公倍数，证明其对数分别为 $4hN+o(N)$ 和 $8hN+o(N)$。完整残差的非整数参数在平移后覆盖同一组非零分数部分，故也没有从这一自然全参数族得到统一指数节省。固定单参数的前缀公倍数又是另一量；不能把 (29) 的单项斜率拿来代替它。

这说明先前“只要 $V$ 的分母指数够小就可接上 holonomy”的判断过强。续稿的结果不排除另外构造更便宜的有理微分基，但尚未建立一个包含完整 $\mathcal B_q$ 且满足 CDT 全部条件的基。

### 9.2 新解析域与旧二次覆盖的适用边界

续稿对 $J$ 及 $T$ 的**完整积分**建立正测度表示，其核变量 $W$ 满足 $0\le W\le27/256$。因此完整残差的母函数在每个实嵌入上都延拓到割线域

$$
\Omega=\mathbb C\setminus(-\infty,-256/27].
\tag{30}
$$

另一方面，新归一化系数的母函数 $\mathcal A(z)=\sum_mA_{3m,m}z^m$ 是 $u^3-z(1+u)^4(2+u)^3=0$ 的三个小根的留数和。报告通过七根的单值化群及 35 个三元子集的分歧计算，得到 $\mathcal A$ 的代数次数 **35**、函数域亏格 **6**。正实临界值为 $1/432$；沿它继续后的分支在 $z=0$ 还可有 12 阶分歧。因此第 8 节针对**旧 Legendre 二次根式**的双覆盖和解析预算 $C_r$，不能直接搬到这个新母函数。

完整关系仍有 $\mathcal B_q=\xi_q\mathcal A-\mathcal E_q$。若指定实嵌入中 $\xi_q=0$，则 $\mathcal B_q=-\mathcal E_q$ 在 (30) 全纯；但其余嵌入及新代数覆盖的亚纯拉回、独立微分函数、阶梯分母矩阵和正分母条件尚未同时建立。**这里没有可直接调用 CDT 完成猜想的 holonomy 输入。**

### 9.3 合法的超几何变换及仍须支付的成本

第二条路线先把完整积分而非任意在 $-1$ 处的超几何级数提升到参数 $1$ 处。对 $A,B,C>0$ 设 $I(A,B,C)=\int_0^1u^{A-1}(1-u)^{B-1}(1+u)^{-C}\,du$。续稿的 Beta 积分恒等式把它精确写成 Gamma 倍率乘参数 $1$ 处的超几何值，且

$$
J_{n,L}(s)=\sum_{k=0}^n
\frac{(1-s)_{n-k}}{(n-k)!}\,
I(L+s+k,n+1,k+1),\qquad T_{n,L}(s)=-\partial_sJ_{n,L}(s).
\tag{31}
$$

这才使经典 120 阶 Thomae 群合法作用于完整残差。报告枚举群轨道：在保持参数函数属于 $\mathbb Q(s)$ 的规范下，有 40 个元素、四种不同的有理 Gamma 倍率。它们的导数也须按乘积法则搬运；若 $H(c(s))=R(s)H(gc(s))$，则

$$
\binom{H(c)}{-\partial_sH(c)}
=
\begin{pmatrix}R&0\\-R'&R\end{pmatrix}
\binom{H(gc)}{-\partial_sH(gc)}.
\tag{32}
$$

省略 $R'$ 或 (31) 的 Pochhammer 权重导数会改变原来的周期形式。对**完整四种倍率及其一阶导数族**，续稿证明到 $m\le N$ 的最小共同分母对数仍为 $8hN+o(N)$；端点 $k=n$ 的四个倍率均为 1，不能单靠这些倍率取得逐项共同素因子。这是所选有理变换的成本，不是所有变换选择或完整求和的普遍下界。

**两条路线共同的证明停点。** 实际代数近似仍是第 7 节的 $b_m(q)$，其完成判据仍是 (26) 的真实分母理想净量趋零，或另行验证 CDT 的全部独立性、分母矩阵及解析条件。单矩分母节省、35 次分支计算和合法的 120 阶恒等式都没有证明其中任一收尾。提交稿给出全阶证明；本机复算只检查有限实现及指定数值输入。

## 10. 调节子路线与此前特例包在主证明中的位置

[角色调节子报告](../history/submissions/2026-09-24/CHARACTER_REGULATOR_RESULTS_ZH.md)的全部嵌入 regulator 非退化与模 $p$ 幂类满维，仍未给出固定实评价单射。要接上主猜想，须独立证明一个指定实周期关系迫使标准根单位首项在无限好素数上的固定幂下降。[审计](<../history/submissions/2026-09-25/RESEARCH_NOTE_ZH(1).md>)及[修复](../history/submissions/2026-09-25/REPORT_ZH.md)检验了若干直接接法，未给出这条桥梁。其固定阶修正、模 $p$ 共振与全阶发散是方法范围内的结论，不能写成主猜想的否定。

[2026-09-25 新提交报告](../history/submissions/2026-09-25/LOBACHEVSKY_ATTEMPT_REPORT_ZH.md)主要以一个特殊分母的两个周期为对象。它的分模逼近、二次数域分母公式、Catalan 正滤波下界和 Pochhammer germ 检验，可用于测试一般方法的成本及错误推理；报告没有给出对每个 $N$ 的整数判据、最小值逃逸或全处高度所需新引理。报告中的通用形式母函数恒等式也尚未附带可用于主猜想的全嵌入 holonomy 不等式。因此这包材料作为**特例方法审查**留在历史与实验区，不改变一般 $N$ 主线的完成状态。外部文献条目按[文献目录](../literature/README.md)的核验范围使用。

## 11. 证明停点

式 (1)—(10) 给出一般 $N$ 的条件性满维整数证明：对每个 $N$ 独立证明指定整数第一最小值逃逸，或直接使 (7) 的满秩判据沿同一无限子列趋零，才可得主猜想 B。旧 Legendre 族的范数路线须证明 (15)，等价于其尚未建立的求和后额外约消 (19)；$M=8$ 的 (20) 还指出该路线必需与方向无关的公共因子。新 Rodrigues 族有每阶正规性和更强解析误差，但须在关系假设下证明 (26) 的真实分母理想净量趋零。第 8 节的标准 holonomy 分母预算只针对旧 Legendre 二次根式；第 9 节的新 Rodrigues 母函数需重建完整代数覆盖和低成本微分基。120 阶变换尚未提供使 (26) 趋零的新增整性。调节子法仍缺单个实关系到固定幂下降的桥梁。

**目前没有上述任何一条不循环的无限阶收尾定理。** 新旧报告给出的全阶推导仍是提交稿；清单、有限精确验证和文献定位不等于独立审完整个证明。原稿、脚本与历史边界见[历史索引](../history/README.md)、[实验索引](../experiments/README.md)和[文献目录](../literature/README.md)。特殊分母的[独立专题稿](N12_PROOF_WITH_GAP.md)不替代对所有 $N$ 的证明。