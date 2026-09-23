# Milnor 猜想 B 的 $N=12$ 精确约化

**状态（2026-09-23）：** 这是当前唯一主攻分母的工作底稿，不是 $N=12$ 已获证明的声明。原始问题和归一化见 [problem.md](problem.md)；用户提出的完整路线按原字节保存为 [原方案](../notes/n12-mainline-proposal-2026-09-23.txt)。文献公式来自 Sun–Zhou 2025，arXiv:2506.01865v3，Theorem 1.2(b)、(1.17)–(1.18)，[本地 PDF](../literature/sources/sun-zhou-2025-v3.pdf) 第 3–4 页；以下等价变换与非零性论证是本仓库推导。

## 1. 从两个 Lobachevsky 值到周期比

记 $G=L(2,\chi_{-4})$（Catalan 常数），$K=L(2,\chi_{-3})>0$。已有 [精确 Fourier 推导](../research_derivations_zh.md) 给出

$$
\Lambda(\pi/12)=\frac G3+\frac{3\sqrt3}{32}K,\qquad
\Lambda(5\pi/12)=\frac G3-\frac{3\sqrt3}{32}K.
$$

系数矩阵在 $\mathbb Q$ 上可逆，因此猜想 B 的 $N=12$ 情形等价于 $G$ 与 $\sqrt3K$ 在 $\mathbb Q$ 上线性无关。因 $K>0$，令 $r=G/(\sqrt3K)$，目标就是 $r\notin\mathbb Q$。这里没有把代数系数变换误用作一般有理线性无关性传递：所用矩阵的系数是有理数。

## 2. Sun–Zhou 的两个级数与第二个分母非零

置

$$
a_k=\frac1{k^3\binom{2k}{k}^2\binom{3k}{k}},\quad
x_1=24(12-7\sqrt3),\quad x_2=54(265-153\sqrt3),
$$

$$
S_1=\sum_{k\ge1}[(3\sqrt3+7)k-(\sqrt3+2)]a_kx_1^k,
$$

$$
S_2=\sum_{k\ge1}[3(17\sqrt3+27)k-(16\sqrt3+27)]a_kx_2^k.
$$

Sun–Zhou Theorem 1.2(b) 证明

$$
S_1=\frac56(9\sqrt3K-16G),\qquad
S_2=135\left(G-\frac{11}{16}\sqrt3K\right).
$$

为使比值定义严格，先证 $S_2<0$。有 $x_2=-108/(265+153\sqrt3)\in(-1,0)$。令 $A=3(17\sqrt3+27)$、$B=16\sqrt3+27$，则 $A>3B>0$，故 $Ak-B>0$。直接约分得到

$$
\frac{a_{k+1}}{a_k}=
\frac{k^3}{6(2k+1)(3k+1)(3k+2)}<\frac1{108}.
$$

又 $(A(k+1)-B)/(Ak-B)=1+A/(Ak-B)<5/2$（$k\ge1$）。所以 $S_2$ 的相邻项绝对值之比小于 $5|x_2|/216<1$。交错级数从负项开始，项绝对值严格递减，故 $S_2<0$。

于是 $t=S_1/S_2$ 有定义。代入上式并消去非零的 $\sqrt3K$ 得

$$
t=\frac{8(9-16r)}{81(16r-11)},\qquad
r=\frac{72+891t}{128+1296t}.
$$

第一式分母由 $S_2\ne0$ 保证不为零；第二式分母若为零将推出 $72+891t=0$，但 $-128/1296\ne-72/891$，故也不为零。因此

$$
\boxed{\text{Milnor B 的 }N=12\text{ 情形}\iff r\notin\mathbb Q\iff t\notin\mathbb Q.}
$$

## 3. 共同母函数与微分方程

定义

$$
F(x)=\sum_{k\ge1}a_kx^k
=\frac{x}{12}\,{}_4F_3\!\left(\begin{matrix}1,1,1,1\\3/2,4/3,5/3\end{matrix};\frac{x}{108}\right),
\qquad \theta_x=x\frac{d}{dx}.
$$

则 $S_1=[(3\sqrt3+7)\theta_x-(\sqrt3+2)]F(x_1)$，$S_2=[3(17\sqrt3+27)\theta_x-(16\sqrt3+27)]F(x_2)$。令 $Y(z)={}_4F_3(1,1,1,1;3/2,4/3,5/3;z)$，$\theta_z=z\,d/dz$，它满足

$$
\left[\theta_z(\theta_z+\tfrac12)(\theta_z+\tfrac13)(\theta_z+\tfrac23)-z(\theta_z+1)^4\right]Y=0.
$$

因 $F(x)=xY(x/108)/12$，**$F$ 的算子须移位**：

$$
\left[(\theta_x-1)(\theta_x-\tfrac12)(\theta_x-\tfrac13)(\theta_x-\tfrac23)-\frac{x}{108}\theta_x^4\right]F=0.
$$

微分方程的奇点为 $0,108,\infty$；幂级数 $F$ 的收敛半径是 $108$。实际 $x_1,x_2\in(-108,0)$。共轭变换 $\sqrt3\mapsto-\sqrt3$ 将它们送到 $x'_1=24(12+7\sqrt3)>108$、$x'_2=54(265+153\sqrt3)>108$。**共轭后的原幂级数在这两个点不收敛**；只有有限截断能直接逐项共轭。若要讨论共轭点的 $F$ 值，必须指定解析延拓路径与分支。不能未经额外代数结构对真实周期值直接施加 Galois 作用。

## 4. 可判定的证明目标与证据边界

若能构造 $P_n,Q_n\in\mathbb Z$，并严格证明 $0<|Q_nS_1-P_nS_2|\to0$，则 $S_1/S_2$ 无理：若 $t=a/b\in\mathbb Q$（$b>0$），每个非零形式的绝对值至少为 $|S_2|/b$。非零性、整数性及衰减三项必须分别证明；仅有候选递推或高精度数值不足够。

**2026-09-23 新成果更新：** [完整报告](../N12_RESEARCH_2026-09-23.md)在明确分母定义下复现了旧方案“150 项附近约 5.5”的有限观察，并指出旧长度比例约 $0.301$、范数预算 $0.955$ 漏算第二个真实截断误差；指定朴素模型的更正预算约 $0.198273$。[接收记录](research-intake-n12-2026-09-23.md)按报告 §10 整理四个未完成突破点：[A 整数线性形式与范数](N12_BREAKTHROUGH_A_INTEGER_FORM.md)、[B 全阶分母约消](N12_BREAKTHROUGH_B_DENOMINATOR_CANCELLATION.md)、[C 全阶非零性](N12_BREAKTHROUGH_C_NONVANISHING.md)、[D 连接矩阵与 holonomy](N12_BREAKTHROUGH_D_HOLONOMY.md)。三阶结构、分母计算和显式同时逼近是已有输入，均未使 $N=12$ 闭合。