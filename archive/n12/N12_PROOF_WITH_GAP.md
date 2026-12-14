# 十二分角算术证明稿（2026-09-25）

> 2026-12-14 归档。以下保留原稿的时间和判断。现行主线见[圆分路径条件证明](../../proof/MAIN.md)。

更新：2026-09-25。本文是 $N=12$ 的**单篇论证入口**。它把从原猜想到整数形式的构造、Route 2 的条件性收尾，以及新正滤波路线接入同一个目标。结论必须如实表述：**Milnor 猜想 B 的 $N=12$ 情形仍未证明**。最后缺的是一条不以目标无理性为前提的无限阶整数分离定理。文中的“报告引理”表示所引提交稿给出了全阶证明；本仓库复核了有限证书，尚未对每份全阶推导逐式独立审稿。

本文只用一个目标：

$$
\Lambda(\pi/12),\ \Lambda(5\pi/12)
\quad\text{在 }\mathbb Q\text{ 上线性无关},
\qquad
\Lambda(\theta)=-\int_0^\theta\log|2\sin u|\,du.
\tag{A}
$$

下文先把 (A) 精确化为两个指定特殊值的无理比，再构造能够证明它的整数形式。第 5 节给出“若最后引理成立，则 (A) 成立”的完整收尾。第 6—9 节检验新代数结果与调节子构造能否补上最后一步。

## 一、把原命题化为同一对特殊值

设 $G=L(2,\chi_{-4})$、$K=L(2,\chi_{-3})>0$。精确 Fourier 公式为

$$
\Lambda(\pi/12)=\frac G3+\frac{3\sqrt3K}{32},
\qquad
\Lambda(5\pi/12)=\frac G3-\frac{3\sqrt3K}{32}.
\tag{1}
$$

相对于 $(G,\sqrt3K)$，这个变换的矩阵属于 $GL_2(\mathbb Q)$，行列式为 $-1/16$。因此 (A) 等价于 $G/(\sqrt3K)\notin\mathbb Q$；这里没有借用代数系数变换来传递有理线性无关性。

[Sun–Zhou 的两个级数](N12_REDUCTION.md)定义的值记为 $S_1,S_2$，其精确求值是

$$
S_1=\frac56(9\sqrt3K-16G),
\qquad
S_2=135\left(G-\frac{11}{16}\sqrt3K\right).
\tag{2}
$$

从 $(G,\sqrt3K)$ 到 $(S_1,S_2)$ 的有理矩阵行列式为 $225$。此外 $S_2<0$：在原级数中 $x_2\in(-1,0)$，每项去掉交错符号后为正且绝对值严格递减，首项为负；相邻项比的具体有理估计见[精确约化第 2 节](N12_REDUCTION.md)。于是两个坐标均可作为非零分母使用，得到

$$
\boxed{\text{(A)}\quad\Longleftrightarrow\quad
S_1/S_2\notin\mathbb Q
\quad\Longleftrightarrow\quad
aS_1+bS_2\ne0\ \text{对每个 }(a,b)\in\mathbb Z^2\setminus\{0\}.}
\tag{3}
$$

这是整个项目中必须保护的系数域与目标对象。后面出现的半周期**有限代数和**也会记作 $S_{12,a}^{\rm alg}$，与这里的无限特殊值 $S_1,S_2$ 严格区分。

## 二、构造只取 $aS_1+bS_2$ 的整数形式

令

$$
a_k=\frac{1}{k^3\binom{2k}{k}^2\binom{3k}{k}},
\quad F(x)=\sum_{k\ge1}a_kx^k,
\quad \tau=2-\sqrt3,\quad \sigma=\tau^{-1}=2+\sqrt3,
\quad \mu(t)=1-4t+t^2.
$$

取 $X_1(t)=12(t^3-t)$、$X_2(t)=27t^3(t^2+2t-1)$、$\delta(t)=(t^{-1}-t)/2$，并令 $\theta_x=x\,d/dx$。两个有理 Taylor 系数函数为

$$
H_1(t)=\bigl[(7+3\delta)\theta_x-(2+\delta)\bigr]F(X_1(t)),
\qquad
H_2(t)=\bigl[(81+51\delta)\theta_x-(27+16\delta)\bigr]F(X_2(t)).
\tag{4}
$$

算子先作用于 $F$，再代入 $X_i(t)$；形式上的 $t^{-1}$ 与 $F(X_i(t))$ 的零点相消。因为 $\delta(\tau)=\sqrt3$，式 (2) 中的值恰为 $S_i=H_i(\tau)$。这一步是 Sun–Zhou 公式与 Type-I 构造之间的桥梁。

固定整数目标 $q=(a,b)^T$ 和阶数 $d\ge2$，寻找次数不超过 $d-2$ 的有理多项式 $U_0,U_1,U_2$，使

$$
P_0=\mu U_0,\quad P_1=a+\mu U_1,\quad P_2=b+\mu U_2,
\qquad
W=P_0+P_1H_1+P_2H_2=O(t^d).
\tag{5}
$$

由于 $\mu(\tau)=0$，任何满足 (5) 的形式都严格给出

$$
W(\tau)=aS_1+bS_2.
\tag{6}
$$

所以目标整数对从一开始就被固定，辅助系数不能悄悄改变它。矩阵算术报告还证明：对每个 $d\ge3$，整数核向 $\mathbb Z^2$ 的目标投影满射；$d=2$ 是指数 $59$ 的例外。其证明用两个初始提升及递推 $P_{j,d+2}=4tP_{j,d+1}-t^2P_{j,d}$，因为 $4t-t^2\equiv1\pmod\mu$。这保证后续研究的任一整数目标确实可提升，但不保证该目标的真实值非零。

## 三、Route 2：从形式条件得到可认证的实数上界

记 $f_{i,n}=[t^n](H_i/\mu)$、$f_n=(f_{1,n},f_{2,n})^T$，令 $\mathsf F_d$ 以 $f_0^T,\ldots,f_{d-1}^T$ 为行。取固定正定目标权重

$$
D=\operatorname{diag}(41^2,15417^2).
$$

[Route 2 结构稿](../../history/submissions/2026-09-24/N12_ROUTE2_STRUCTURAL_RESULTS_2026-09-24_READABLE.md)以 Toeplitz 卷积矩阵写出原加权最优辅助成本的商度量

$$
G_d=D+\mathsf F_d^TB_d^{-1}\mathsf F_d,
\qquad
\delta_0I\preceq B_d\preceq I/12,
\qquad
\delta_0=\frac{3481}{8975304}.
\tag{7}
$$

这里的除以 $\mu$ 只是在有理截断幂级数中的可逆行变换，并非宣称整数矩阵幺模。为看清 (7) 的来源，消失方程除以 $\mu$ 后成为 $U_0+H_1U_1+H_2U_2+(aH_1+bH_2)/\mu=0\pmod{t^d}$。辅助矩阵是三个截断 Toeplitz 卷积矩阵各删最后一列；删除的列只产生最后坐标的秩一项，故约束二次最小化给出 (7) 的商矩阵。上界由单位圆上的 $|H_1|\le41$、$|H_2|\le15417$ 及权重 $(6,246,92502)$ 得到。下界的关键是一个与 $d$ 无关的右逆：给定末系数 $y_{d-1}$，用 $H_1'(0)=-59/12$ 的 $t^{d-2}$ 项消去它，其余 $d-1$ 个系数由 $U_0$ 逐项消去；该右逆加权平方成本至多 $(8975304/3481)\|y\|_2^2$。取最小成本即得 $B_d\succeq\delta_0 I$。完整矩阵记号及常数算式见所引结构稿第 2 节。

[无逆矩阵递推稿](../../history/submissions/2026-09-24/N12_INVERSE_FREE_RECURRENCE_2026-09-24_READABLE.md)据 (7) 引入更便于使用的单调有理度量

$$
A_d=D+12\mathsf F_d^T\mathsf F_d
=D+12\sum_{n<d}f_nf_n^T,
\qquad
A_d\preceq G_d\preceq\kappa A_d,\quad
\kappa=(12\delta_0)^{-1}<215.
\tag{8}
$$

于是 $A_{d+1}-A_d=12f_df_d^T\succeq0$。原 $G_d$ 的逐阶增量未必正定；使用 $A_d$ 避免了把不成立的单调性强加给原度量。

更重要的是，(8) 有实际的 Type-I 提升。令 $y_n=q^Tf_n$、$T(t)=\sum_{n=0}^{d-2}y_nt^n$、$z=(12/59)y_{d-1}$，取

$$
U_0=-T+zt^{d-2},\qquad U_1=zt^{d-2},\qquad U_2=0.
\tag{9}
$$

由 $H_1(0)=-1$、$H_1'(0)=-59/12$，式 (5) 的前 $d-1$ 个系数由 $T$ 消去，最后一个由 $z(1+H_1)$ 消去，因此 $W=O(t^d)$。报告证明此提升的加权成本不超过 $\kappa q^TA_dq$。先清辅助系数分母再除去共同目标因子，原 Hardy 估计遂给出对每个本原整数 $q$ 的严格上界

$$
|aS_1+bS_2|
\le C_H\sqrt\kappa\,\tau^d\sqrt{q^TA_dq},
\qquad
C_H=\sqrt{\frac5{1-\tau^2}}.
\tag{10}
$$

式 (10) 控制的是目标形式的**绝对值**。如果 $aS_1+bS_2=0$，它也成立；不能从这个上界单独推出非零性。

## 四、解析渐近给出面积，却不决定整数最短方向

两个 $H_i/\mu$ 在 $t=\tau$ 有简单极点。剥离该极点并在半径 $21/20$ 的圆上控制正则余项，报告得到

$$
f_n=\frac{\sigma^{n+1}}{2\sqrt3}s+e_n,
\qquad
s=(S_1,S_2)^T,\qquad
\|e_n\|=O((21/20)^{-n}).
\tag{11}
$$

所以 $A_d$ 的主项沿 $s$ 方向增长，而横向误差平方可求和。完成平方后得到正定矩阵 $R_\infty$，满足

$$
\tau^{2d}A_d\longrightarrow\frac{ss^T}{1-\tau^2},
\qquad
\tau^{2d}\det A_d
\longrightarrow
\frac{s^T\operatorname{adj}(R_\infty)s}{1-\tau^2}>0.
\tag{12}
$$

式 (12) 可直接从 (11) 检查：写 $\mathsf F_d=r_ds^T+\mathsf E_d$，其中 $r_d$ 的第 $n$ 项为 $\sigma^{n+1}/(2\sqrt3)$，$\mathsf E_d$ 的各行是 $e_n^T$。令 $c_d=12r_d^Tr_d=(\sigma^{2d}-1)/(1-\tau^2)$、$b_d=12\mathsf E_d^Tr_d$，完成平方得到

$$
A_d=c_d(s+b_d/c_d)(s+b_d/c_d)^T+
\left(D+12\mathsf E_d^T\mathsf E_d-b_db_d^T/c_d\right).
$$

括号中的最后一项是从误差 Gram 中减去沿 $r_d$ 的正交投影，所以余矩阵仍 $\succeq D$。几何级数给 $b_d=O((\sigma/(21/20))^d)$、$b_d/c_d\to0$，余矩阵收敛到 $R_\infty=D+12\sum_{n\ge0}e_ne_n^T$。再用二维秩一行列式公式，便得 (12)。

特别地，$\sqrt{\det A_d}\asymp\sigma^d$。这只给二维格的面积：若有固定非零整数 $q$ 满足 $s^Tq=0$，(11) 反而说明 $q^TA_dq$ 始终有界，另一个方向可以独自承担全部面积增长。因此秩一极限、体积增长和 $d\ge40$ 的固定双方向上界 $<7/10000$ 都不证明 (3)。

原母函数另有有理微分方程

$$
(108-x)\theta_x^3F-162\theta_x^2F+78\theta_xF-12F=x.
\tag{13}
$$

据此报告构造了 $40$ 维有理系数状态及至多 $823$ 维的 Gram 线性递推。它们使任意**有限阶**的 $A_d$ 可精确生成；递推的存在本身不判定主方向 $s$ 的斜率是否有理。

## 五、条件性完成定理：缺口 G 恰在何处

定义整数第一最小值

$$
m_d=\min_{0\ne q\in\mathbb Z^2}q^TA_dq
=\min_{(a,b)\ne(0,0)}
\left(41^2a^2+15417^2b^2+
12\sum_{n<d}(af_{1,n}+bf_{2,n})^2\right).
\tag{14}
$$

**固定向量判别。** 若 $s^Tq=0$，(11) 中的增长主项消失，$\sum_n(q^Te_n)^2<\infty$，所以 $q^TA_dq$ 有界。若 $s^Tq\ne0$，主项以 $\sigma^n$ 增长，故该能量趋于无穷。由于 $A_d\succeq D\succ0$，任何有界能量水平内只有有限个整数向量。逐个固定向量并用这个有限性，即得

$$
\boxed{m_d\longrightarrow\infty
\quad\Longleftrightarrow\quad
s^Tq\ne0\ \text{对所有 }0\ne q\in\mathbb Z^2
\quad\Longleftrightarrow\quad\text{(A)}.}
\tag{15}
$$

这里的等价性不是对 $m_d\to\infty$ 的证明。直接引用 (15) 的右端来断言左端，就是循环论证。

**若缺口 G 被独立证明，如何收尾？** 假定有一个不预设 (A) 的定理证明 $m_d\to\infty$。取 $A_d$ 的整数 Gauss 约化基 $q_{1,d},q_{2,d}$。第一基向量的能量为 $m_d$；约化角度界和 (12) 给出第二基向量的能量 $O(\sigma^{2d}/m_d)$。另一方面二维格面积界给 $m_d=O(\sigma^d)$。将两者分别代入 (10)，两个独立目标的认证上界都是 $O(m_d^{-1/2})\to0$。若反设 $S_1/S_2=P/Q\in\mathbb Q$，其中 $Q>0$，任何非零整数形式的绝对值至少为 $|S_2|/Q$；两个独立目标不可能同时为零，与两上界共同趋零矛盾。这完成了条件性证明。

**缺口 G：** 对式 (14) 的**指定** $H_1,H_2$，须仅凭其特殊算术或解析结构独立证明 $m_d\to\infty$；也可绕过它，直接在同一无限子列给出两个独立整数形式的上界共同趋零，或一个实际非零且上界趋零的整数形式。目前没有这些定理。固定的 $7/10000$ 上界、有限高度排除和有限阶证书都不能替代“趋零”的无限量词。

## 六、正滤波路线把另一个问题压到同一类缺口

这一节不是把另一包结果附在文末，而是说明它是否能补上第 5 节。对 $N=12$ 取 $M=12$、$h=6$、$r=2$、$\zeta=e^{2\pi i/12}$，并设

$$
u_k=\frac{\zeta^k-\zeta^{-k}}{\zeta-\zeta^{-1}},
\qquad
\xi_a=\frac{2\Lambda(\pi a/12)}{\sin(\pi/6)}
\quad(a=1,5).
\tag{16}
$$

共同归一化因子为非零有理数；故 $\xi=(\xi_1,\xi_5)$ 的 $\mathbb Q$-线性无关性仍等价于 (A)。[正滤波构造](../../history/submissions/2026-09-24/GLOBAL_FILTER_RESULTS_ZH.md)以 Chebyshev 正核

$$
R_d(v)=\frac{1+T_d(1-2v)}2,\quad
A_d^{\rm filt}=R_d(-1),\quad
\gamma_{j,d}=(-1)^{d-j}[v^{d-j}]R_d(v)
$$

给出有限代数近似

$$
b_{a,d}=\frac1{A_d^{\rm filt}}
\sum_{j=0}^d\gamma_{j,d}
\sum_{k=1}^{6d+2-6j}\frac{u_{ak}}{k^2},
\qquad
|\xi_a-b_{a,d}|\le\delta_d=O(\rho^{-d}),
\quad \rho=3+2\sqrt2.
\tag{17}
$$

此处 $d$ 是核次数；辅助多项式总次数约为 $6d$，不能把 $\rho^{-d}$ 的衰减当成免费整性收益。对代数数 $b_{a,d}$ 作严格有理根隔离，可构造 $c_d\in\mathbb Q^2$、$\varepsilon_d>0$，使 $\|\xi-c_d\|_\infty\le\varepsilon_d=O(\rho^{-d})$。这些量不依赖未知的 $\xi$ 数值来选择。

[2026-09-25 主报告](../../history/submissions/2026-09-25/RESULTS_ZH.md)对任意这样的有理包围定义

$$
\mathcal G_d=I_2+\varepsilon_d^{-2}c_dc_d^T,\qquad
m_d^{\rm filt}=\min_{0\ne q\in\mathbb Z^2}q^T\mathcal G_dq.
\tag{18}
$$

它用精确 LLL 基与二的幂行平衡构造整数满秩矩阵 $Q_d$。若 $\Delta_1(Q_d)$ 是所有矩阵元素的正 gcd、$E_d(q)=|q\cdot c_d|+\varepsilon_d\|q\|_1$，则

$$
\Xi_d(Q_d)=\frac{\max_iE_d(q_{i,d})}{\Delta_1(Q_d)}
\le K_2\frac{\sqrt{\varepsilon_d^2+\|c_d\|_2^2}}
{\sqrt{m_d^{\rm filt}}}.
\tag{19}
$$

不等式的算术内容是：对角行缩放保留了精确 gcd，LLL 的 Gram–Schmidt 长度乘积受 $\sqrt{\det\mathcal G_d}$ 控制，且每行 $E_d(q)$ 受其 Gram 长度控制。因此外幂、行长与 gcd 不再需要分别猜测渐近。对 $r=2$，除去公共元素 gcd 后的两行仍是独立整数行；如果 $\Xi_d\to0$，两组真实形式就同时趋零，按第 5 节的反证结束。

然而这里又出现一个精确等价。若存在固定关系 $q\cdot\xi=0$，则 $|q\cdot c_d|\le\varepsilon_d\|q\|_1$，所以 $m_d^{\rm filt}$ 有界。反过来，若它在无穷子列有界，$\mathcal G_d\succeq I_2$ 使最短整数向量只能在有限集内取值；固定其中一个向量后令 $d\to\infty$，便得到 $q\cdot\xi=0$。故

$$
m_d^{\rm filt}\to\infty
\quad\Longleftrightarrow\quad q\cdot\xi\ne0\ \text{对所有 }0\ne q\in\mathbb Z^2
\quad\Longleftrightarrow\quad\text{(A)}.
\tag{20}
$$

(18) 的 $m_d^{\rm filt}$ 与 (14) 的 $m_d$ 是**不同度量**的最小值。前者的整数行平衡解决了条件性收尾中的矩阵成本，却没有给出任一最小值的独立逃逸定理。它是推广到一般 $N$ 的明确接口，不是第 5 节缺口 G 的证明。

## 七、素数阶代数非退化为何仍不能证明实值非零

正滤波路线还提供一个确实跨越所有充分大素数次数的代数结论。设

$$
S_{12,a}^{\rm alg}=\sum_{k=1}^{6}\frac{u_{ak}}{k^2}
\quad(a=1,5).
$$

在基 $(1,\sqrt3)$ 下，直接精确求和给出

$$
S_{12,1}^{\rm alg}=\frac{284}{225}+\frac5{16}\sqrt3,\qquad
S_{12,5}^{\rm alg}=\frac{284}{225}-\frac5{16}\sqrt3,
\qquad
\det=-\frac{71}{90}\ne0.
\tag{21}
$$

一般偶分母的相应基结论在新报告中由奇角色分解、导子公式、统一尾界和四个例外的精确求和证明；这里 (21) 已足够处理 $N=12$。对充分大的好素数 $p$，同一报告利用 $T_p(X)\equiv X^p\pmod p$ 和有限和的分母结构证明

$$
2p^2 b_{a,p}\equiv
u_p\,\sigma_p(S_{12,a}^{\rm alg})\pmod{p}.
\tag{22}
$$

排除固定的坏素数后，右侧的两个坐标构成模 $p$ 基，故 $b_{1,p},b_{5,p}$ 在 $\mathbb Q(\sqrt3)$ 中构成 $\mathbb Q$-基。对每个**固定**非零整数 $q$，再排除依赖 $q$ 的有限坏素数，可得每个 $p$ 上方素理想处的精确赋值

$$
v_{\mathfrak p}(q\cdot b_p)=-2.
\tag{23}
$$

(21)—(23) 证明的是有限代数近似的非零和局部阶。如果反设 $q\cdot\xi=0$，误差界却只推出

$$
0<|q\cdot b_p|\le C_q\rho^{-p}.
\tag{24}
$$

非零代数数完全可能指数趋于零，因此 (23) 与 (24) 并不矛盾。[续审可阅读版](../../history/submissions/2026-09-25/FOLLOWUP_BLOCKER_AUDIT_ZH_READABLE.md)还给出一个具有同型 Frobenius 同余、有限代数满维、全部实嵌入有界及指数逼近的精确对照，而其实极限有整数关系。这个对照不属于当前 Chebyshev 族；它严格否定“仅凭这些共有性质即可收尾”的推理。

## 八、把范数收尾写成真正需要的全处预算

设固定非零整数方向 $q$ 满足反设 $q\cdot\xi=0$，记 $\beta_p=q\cdot b_p\in K=\mathbb Q(\sqrt3)$。第七节已保证充分大好素数阶的 $\beta_p\ne0$，且在指定实嵌入有 $|\beta_p|\le C_q\rho^{-p}$；其余实嵌入有界。原来的共同整数分母方案要求选 $D_p(q)>0$ 使 $D_p(q)\beta_p$ 成为代数整数，并证明

$$
D_p(q)^2\rho^{-p}\longrightarrow0.
\tag{25}
$$

[新审计稿](../../history/submissions/2026-09-25/RESEARCH_NOTE_ZH%281%29.md)把这里的损失精确到分母理想。令

$$
\mathfrak d(\beta)=
\prod_{\mathfrak l}\mathfrak l^{\max(0,-v_{\mathfrak l}(\beta))},
\qquad
H_{\mathrm{fin}}(\beta)=\log N\mathfrak d(\beta).
\tag{26}
$$

将主分式理想写成 $(\beta_p)=\mathfrak a_p/\mathfrak d(\beta_p)$，其中 $\mathfrak a_p$ 为非零整理想，故 $N\mathfrak a_p\ge1$。范数在指定嵌入指数小、另一嵌入有界，于是

$$
1\le N\mathfrak d(\beta_p)\,|N_{K/\mathbb Q}(\beta_p)|
\le C_q\exp\!\left(H_{\mathrm{fin}}(\beta_p)-p\log\rho\right).
\tag{27}
$$

因此，一个足以完成反证的**独立新引理**是：若 $q\cdot\xi=0$，则沿无限好素数子列有 $p\log\rho-H_{\mathrm{fin}}(\beta_p)\to+\infty$。式 (25) 蕴含它，但可能过于粗糙。第七节的 $p$ 处赋值 $-2$ 只给 $H_{\mathrm{fin}}$ 中 $2[K:\mathbb Q]\log p=4\log p$ 的一部分；其余有限处仍无足够估计。新审计还指出，仅写“比临界斜率少 $o(p)$”并不保证差值趋于无穷，必须把正余量写清。

这个理想预算与 Route 2 的 $m_d\to\infty$ 是**不同的充分完成方式**，都必须在不借用 (A) 的前提下证明。两轮新稿没有证明 (25) 或上述理想预算。

## 九、调节子接法为什么尚未跨过实数处

第三种可能的收尾是：从假设某个真实周期关系 $L_{12}(q)=q_1\Lambda(\pi/12)+q_5\Lambda(5\pi/12)=0$，导出该类的模 $p$ 调节子消失，再与已知的模幂单射性矛盾。由第一节的有理变换，这与排除 $S_1/S_2$ 的有理关系是同一目标。[文献审计稿](../../history/submissions/2026-09-25/RESEARCH_NOTE_ZH%281%29.md)区分了全部嵌入的 regulator 非退化与**固定一个**实嵌入的单射性：前者不能自动给后者。它报告 Neumann–Yang §4 与 Calegari–Garoufalidis–Zagier Theorem 1.2 的具体接点；Ramakrishnan 1989 §7.1.2 和 Milnor 1983 的全文仍未在本仓库独立取得并核对。

[修复报告](../../history/submissions/2026-09-25/REPORT_ZH.md)尝试把周期放进根单位乘积。令 $x_a=\zeta_{12}^{\,a}$、$Q=e^{-t}$，取

$$
Z_q(Q)=\prod_{a\in\{1,5\}}
\left(\frac{(x_aQ;Q)_\infty}{(x_a^{-1}Q;Q)_\infty}\right)^{q_a},
\qquad
(z;Q)_\infty=\prod_{j\ge0}(1-zQ^j).
$$

对任意固定截断阶，Euler–Maclaurin 给出

$$
\log Z_q(e^{-t})
=-\frac{4i}{t}L_{12}(q)+\kappa_q
-\frac{it}{12}C_{12}(q)+O_q(t^3),
\qquad
C_{12}(q)=q_1\cot(\pi/12)+q_5\cot(5\pi/12).
\tag{28}
$$

这里 $\cot(\pi/12)=2+\sqrt3$、$\cot(5\pi/12)=2-\sqrt3$，两者在 $\mathbb Q$ 上线性无关，所以非零整数 $q$ 的 $C_{12}(q)\ne0$。即使反设 $L_{12}(q)=0$，该直接乘积在尖点仍有非零线性 $t$ 项；若它是所需的权零、尖点亚纯模函数，尖点展开只允许指数小的修正，与这个线性项不符。**这是直接乘积的模性禁阻，不是 $L_{12}(q)\ne0$ 的证明。**

修复报告构造多项式 $P_{q,M}(Q)$，对任意**预先固定**的 $M$ 消掉前 $M$ 阶正规项，而周期主项保持不变。其 $N=12$、$q=(1,-1)$ 的六阶例子已经精确复核。但 $O_{q,M}(t^{M+1})$ 的常数依赖 $M$，不能令 $M$ 随 $p$ 增长而仍沿用固定阶界。该报告进一步求出规范全阶反修正的 Borel 最近极点：若 $a_*=\min\{a\in\{1,5\}:q_a\ne0\}$，其距离是 $4\pi^2a_*/12$，系数有阶乘增长。因此把所有有限阶多项式直接取极限，不能得到 $Q=1$ 附近的普通解析修正因子。它没有排除带额外结构的非解析补全或其他模对象。

在根单位尖点，报告算出规范首项的 $p$ 次幂属于根单位调节子类。固定阶多项式乘子在充分大 $p$ 时不改变这个 Kummer 类；若反设 $L_{12}(q)=0$，该首项成为真实径向极限，但它生成一个 $p$ 次扩张本身没有矛盾。另一种本原整指数滤波虽可消掉越来越多的正规项，当它消去 $t^{p-2}$ 项时，Fermat 同余 $m^{p-2}\equiv m^{-1}\pmod p$ 同时把模幂类指数消成零。这是修正算子的模 $p$ 共振，**不能倒推原调节子类为零**；归一化 Kubert 分配修正也在同一临界阶遇到 $p$ 分母。

最后，审计稿对仓库的标准单位代表证明了 $h(V_p(q))\ge c_{12}p\|q\|_2$（充分大允许素数），理由是完整共轭评价矩阵非奇异，即使指定的一个实评价为零，其他共轭仍产生大高度。所以“假设实关系，标准单位高度便很小”也不能作为现成桥梁。这里 $V_p(q)$ 与第八节固定次数域中的 $\beta_p$ 是不同对象，不能把两种高度预算混用。

综上，调节子方向若要成为本篇证明的最后一步，还需**额外的独立定理**：从一个指定实周期的消失，推出标准根单位首项在无限好素数上的固定幂代数下降，进而使模幂调节子类消失。现有文献的成功案例还使用了特定 Nahm 和的模性比较；上述直接乘积及其已检查的修正均未提供该结构。这个待证下降与 (A) 的难度相当，不能当作已完成引理。

## 十、证明现在精确停在哪里

第一至五节证明了：若能对 Route 2 的**指定**有理 Gram 矩阵独立证明 (14) 的 $m_d\to\infty$，便能构造同一无限子列上的两组独立整数形式，且可认证上界共同趋零，从而证明 (A)。第六至八节给出另一条完成接口：若能对当前 Chebyshev 逼近族证明 (20) 的整数最小值逃逸，或在假设关系下证明 (27) 右端趋零，也会证明 (A)。第九节说明现有调节子构造尚不能提供所需的固定幂下降。

**缺口 G 仍是指定实 Lobachevsky 值的无限阶整数分离。** 新两轮把范数预算精确到分母理想，并证明若干直接调节子接法无法免费闭合；它们没有提供上述任一种最后引理。因此本文是保留清楚缺口的条件性证明稿，不能称为 $N=12$ 的无条件证明。各报告的全阶推导仍属提交稿，本仓库的 ZIP 完整性与有限验证只支持各自声明的有限范围。

原始推导和本轮证据可从[精确约化](N12_REDUCTION.md)、[Route 2 结构稿](../../history/submissions/2026-09-24/N12_ROUTE2_STRUCTURAL_RESULTS_2026-09-24_READABLE.md)、[递推稿](../../history/submissions/2026-09-24/N12_INVERSE_FREE_RECURRENCE_2026-09-24_READABLE.md)、[正滤波构造](../../history/submissions/2026-09-24/GLOBAL_FILTER_RESULTS_ZH.md)、[有限代数攻坚报告](../../history/submissions/2026-09-25/RESULTS_ZH.md)、[调节子审计](../../history/submissions/2026-09-25/RESEARCH_NOTE_ZH%281%29.md)与[修复报告](../../history/submissions/2026-09-25/REPORT_ZH.md)逐项追溯；有限证书的边界见[实验索引](../../experiments/README.md)。
