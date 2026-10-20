# 线路⑥研究——直接周期源、整数 monodromy 与全局积分桥梁

> 阅读维护：2026-10-20。来源：[逐字节原件](../A_relation_sensitive_integral_and_monodromy.md)。本页保留完整正文，仅规范数学分隔符和迁移链接；证明与历史复核的归属不变。缺附件的链接指向本路线的交付边界，不代表附件已经提供。


## A. 直接周期源、整数 monodromy 与全局积分桥梁

日期：2026-10-18。本文是对直接圆分二重对数源及其一次积分扩张的独立全参数推导，供线路⑥主研究整合。它没有替代仓库原高三矩 Source 系统，也没有证明 Milnor 猜想 B。§8 构造一个真实感知原关系的对数分支源，完成其整数路径与共同叶存在性，并逐项核验相同费用的无条件基线。

已读项目输入：`README.md`、`docs/problem.md`、`research/status.md`、`proof/MAIN.md`、`proof/BLOCKER.md`、原 source 的 B 配对与原点修复阅读稿。文献基础为 NIST DLMF 的二重对数、Dirichlet 特征与 L 函数章节，以及 CDT 原文的亚纯延拓条件。各定理的推导在下文展开；没有以数值迹象代替证明。

### 1. 固定对象、系数域与目标值

固定整数 $N\ge3$，令 $G=(\mathbb Z/N\mathbb Z)^\times$、$I_N=\{1\le a<N/2:(a,N)=1\}$，取 $q=(q_a)_{a\in I_N}\in\mathbb Q^{I_N}\setminus\{0\}$。记 $B=I_N\cup(-I_N)$，其中 $b$ 使用区间 $(-N/2,N/2)$ 内的有符号代表，$c_a=q_a$、$c_{-a}=-q_a$，且 $\alpha_b=e^{2\pi i b/N}$。

在 $|z|<1$ 定义

$$
\begin{aligned}
F_q(z)&=\sum_{b\in B}c_b\operatorname{Li}_2(\alpha_bz)
=\sum_{n\ge1}\frac{s_n(q)}{n^2}z^n,\\
s_n(q)&=\sum_{b\in B}c_b\alpha_b^n,
\qquad K=\mathbb Q(\zeta_N).
\end{aligned}
$$


于是 $F_q\in K[[z]]$，且 $s_n$ 是周期 $N$、均值为零的非零周期序列。均值为零来自每个 $\alpha_b\ne1$；序列非零来自有限 Fourier 变换的单射性。将固定 $q$ 乘以一个整数后可令全部 $c_b\in\mathbb Z$；此时 $s_n\in\mathcal O_K$，$d_n^2$ 清除 $F_q$ 前 $n$ 项系数的分母，其中 $d_n=\operatorname{lcm}(1,\ldots,n)$。这里只声明共同分母上界，不声明它是真实最小分母。

在从单位圆盘接至 $z=1$ 的原支上，绝对收敛的二重对数级数给出

$$
F_q(1)=4i\sum_{a\in I_N}q_a\Lambda(\pi a/N).
\tag{1}
$$


所以目标关系恰为 $F_q(1)=0$。因为所有 $\alpha_b\ne1$，$z=1$ 本来就是 $F_q$ 的普通解析点。

### 2. 全部活跃根的局部分支：端点关系不改变它们

写 $\theta=z\,d/dz$。逐项求导并解析延拓得

$$
\begin{aligned}
\theta F_q(z)&=-\sum_{b\in B}c_b\log(1-\alpha_bz),\\
\theta^2F_q(z)&=R_q(z):=\sum_{b\in B}c_b\frac{\alpha_bz}{1-\alpha_bz}\in K(z).
\end{aligned}
\tag{2}
$$


称 $c_b\ne0$ 的 $b$ 为活跃指标，并令 $a_b=\alpha_b^{-1}$。各 $a_b$ 互异；$R_q$ 在 $a_b$ 的留数为 $-c_ba_b\ne0$，故 $R_q\ne0$。

在 $a_b$ 附近设 $t=1-\alpha_bz$。由 $d\operatorname{Li}_2(1-t)/dt=\log t/(1-t)$ 积分，得到

$$
F_q(z)=A_b(t)+c_b\bigl(t+O(t^2)\bigr)\log t,
\qquad A_b\in\mathcal O_0.
\tag{3}
$$


这里其他二重对数项均在该点全纯。对 $t=0$ 的一次正向局部绕行，

$$
(M_b-I)F_q=-2\pi i\,c_b\log(\alpha_bz),
\tag{4}
$$


右边使用在 $z=a_b$ 取值为零的局部对数。其右边是非零解析芽；局部 monodromy 因而非平凡且为无限阶。

**定理 1。** 任意非零 $q$ 的直接源 $F_q$ 有如下性质。

1. 每个活跃 $a_b$ 都是真正的对数分支点。
2. 原点 Taylor 级数的收敛半径恰为 $1$。
3. 任何有限代数覆盖都不能消除这些分支点。
4. 乘以非零有理函数、再加上单值亚纯函数，也不能消除活跃点的对数分支。

**证明。** 第一项由 (3) 或 (4) 得到。圆盘 $|z|<1$ 内全纯，且单位圆上至少有一个活跃分支点，因此半径恰为 $1$。有限覆盖在对应点具有有限局部次数 $e\ge1$，可取局部参数使 $t=u^ev(u)$、$v(0)\ne0$。式 (3) 中的对数项变为非零解析因子乘 $u^e e\log u$，仍然不是亚纯芽。非零有理函数在该点只有有限零阶或极阶；相乘仅改变 $u$ 的有限幂，不会使 $\log u$ 消失。单值亚纯加项没有局部变差，无法抵消 (4)。证毕。

所有结论均由 $q\ne0$ 独立推出。即使附加目标关系 $F_q(1)=0$，这些局部结论也保持。因此不能将“原值关系”直接替换成“自然二重对数源没有全局分支”。这项结论只约束本文固定的直接源及写明的操作，不排除新的积分核、Hadamard 变换或高维 Source。

### 3. $F_q/(1-z)$ 确实得到局部收益，但亚纯延拓叶不变

定义

$$
H_q(z)=\frac{F_q(z)}{1-z}=\sum_{n\ge0}h_nz^n,
\qquad h_n=\sum_{k=1}^{n}\frac{s_k(q)}{k^2}.
\tag{5}
$$


#### 3.1 原关系精确移除一个普通点上的简单极点

$H_q$ 在 $z=1$ 至多有简单极点，且该极点可去当且仅当 $F_q(1)=0$。这里的关系专属局部收益真实存在。

直接从 $0<a<N/2$ 的主值对数公式计算

$$
\begin{aligned}
F_q'(1)&=i\pi r_q,
\qquad r_q=\sum_{a\in I_N}q_a\left(1-\frac{2a}{N}\right)\in\mathbb Q,\\
F_q(1)=0&\Longrightarrow H_q(1)=-i\pi r_q.
\end{aligned}
\tag{6}
$$


证明使用 $1-e^{i\vartheta}=2\sin(\vartheta/2)e^{i(\vartheta/2-\pi/2)}$，因而
$\log(1-e^{i\vartheta})-\log(1-e^{-i\vartheta})=i(\vartheta-\pi)$，再代入 (2)。

若另有 $r_q=0$，则 $F_q$ 在 $1$ 至少二阶消失，$F_q/(1-z)^2$ 也全纯，且其值为 $R_q(1)/2\in K$。$r_q=0$ 是一个额外的有理线性条件，不能由目标关系自动推得。§7.1 进一步证明，对非零有理 $q$，$R_q(1)$ 恒不为零，因此这个二阶消失其实恰好为二阶。即使这两个条件同时成立，定理 1 的全部活跃分支仍然存在。

#### 3.2 系数收益是多项式阶，指数收敛率保持

对每个单位根 $\alpha\ne1$，利用有限周期分组，或者对 $\sum_{k>n}\alpha^k/k^2$ 作两次离散分部求和，有

$$
\sum_{k>n}\frac{\alpha^k}{k^2}
=\frac{\alpha^{n+1}}{(1-\alpha)n^2}+O_\alpha(n^{-3}).
\tag{7}
$$


因此对全部 $q$，

$$
h_n=F_q(1)+\frac{C_n(q)}{n^2}+O_{N,q}(n^{-3}),
\qquad C_n(q)=-\sum_{b\in B}\frac{c_b\alpha_b^{n+1}}{1-\alpha_b}.
\tag{8}
$$


$C_n$ 是非零周期序列：其 Fourier 系数 $-c_b\alpha_b/(1-\alpha_b)$ 至少一个非零。若假设 $F_q(1)=0$，便得到 $h_n=O(n^{-2})$，而且至少一条固定剩余类子列满足 $h_n=C_rn^{-2}+O(n^{-3})$、$C_r\ne0$。从而

$$
F_q(1)=0\Longrightarrow\limsup_{n\to\infty}|h_n|^{1/n}=1.
\tag{9}
$$


这与定理 1 的分支点计算一致：除以 $1-z$ 在所有 $a_b$ 都乘以非零解析因子，因此 $H_q$ 的 Taylor 收敛半径仍恰为 $1$。关系将系数从趋于常数改为多项式衰减，但没有提高该原点的指数收敛半径。

式 (7) 也可由 Hurwitz zeta 的周期分组严格取得。若 $\alpha^N=1$，则
$\sum_{k>n}\alpha^k/k^2=N^{-2}\sum_{j=1}^N\alpha^{n+j}\zeta(2,(n+j)/N)$；展开 $\zeta(2,x)=x^{-1}+(2x^2)^{-1}+O(x^{-3})$，并使用 $\sum_{j=1}^N\alpha^j=0$ 即得首项。进一步一阶展开给出所写余项。

#### 3.3 对 CDT 的准确含义

CDT 基础定理要求同一个解析映射下的芽延拓为单位圆盘上的**亚纯**函数。原来的简单极点已经属于允许的亚纯行为。乘以非零有理函数在亚纯函数范畴可逆，因此对任何非恒定解析映射 $\varphi$，在固定继续规范下

$$
F_q\circ\varphi\in\mathcal M(\mathbb D)
\quad\Longleftrightarrow\quad
H_q\circ\varphi\in\mathcal M(\mathbb D).
\tag{10}
$$


等式 (10) 只使用 $H_q=F_q/(1-z)$，不需要目标关系。即使 $\varphi$ 击中 $1$，两侧关系仍在亚纯函数域中成立。

所以此商确实提供局部全纯收益，却没有扩大 CDT 所需的亚纯延拓叶；不能只因普通点的极点可去而提高 CDT 的共同映射半径。这个结论也不排除某个另行构造的核对局部消失阶作有效使用；这样的构造还须独立证明其定量收益和算术费用。

### 4. 完整整数绕行群：端点返回与芽返回的严格区别

基点取 $z=1$，令

$$
x=\frac{\log z}{2\pi i},
\qquad y_b=\frac{\operatorname{Li}_2(\alpha_bz)}{(2\pi i)^2},
\qquad f_q=\sum_bc_by_b.
$$


基点的原支满足 $x(1)=0$。取绕原点的正向 meridian $M_0$，以及沿不绕原点的标准 stem 接至 $a_b$ 的正向 meridian $M_b$。由 (4)，它们在上述芽上的精确作用为

$$
\begin{array}{lll}
M_0x=x+1,& M_0y_b=y_b,\\
M_bx=x,& M_by_b=y_b-x-b/N,&M_by_d=y_d\ (d\ne b).
\end{array}
\tag{11}
$$


采用算子复合从右至左的约定，令 $C_b=M_0M_bM_0^{-1}M_b^{-1}$。直接代入 (11) 得 $C_by_b=y_b-1$，$C_b$ 固定其余 $y_d$ 和 $x$。所有 $C_b$ 均为中心平移，不同 $M_b$ 互相交换。

**定理 2。** 任意实际整数 continuation word 在此系统上都具有如下形式，且每组整数参数均能由实际字词实现：

$$
\begin{aligned}
x&\longmapsto x+k,\\
y_b&\longmapsto y_b-n_bx-\frac{b}{N}n_b-m_b,
\qquad k,n_b,m_b\in\mathbb Z.
\end{aligned}
\tag{12}
$$


**证明。** 式 (11) 的生成元在复合下仅产生 (12)；复合时产生的交叉项 $kn_b$ 仍为整数，可吸收到 $m_b$。反过来，用 $M_0^k$、各 $M_b^{n_b}$ 和中心平移 $C_b$ 即能补齐任意 $m_b$。这是此单值化表示的像的分类，不声称 punctured sphere 的基本群本身只有这些关系。证毕。

由此任意字词 $w$ 的标量变差为

$$
f_q^w-f_q=-A_w(q)x-B_w(q),
\quad A_w(q)=\sum_bc_bn_b,
\quad B_w(q)=\sum_bc_b\left(\frac{b}{N}n_b+m_b\right).
\tag{13}
$$


固定有理 $q$ 后，这些参数属于明确的有理格。实际路径只能产生整数绕行参数；将 $n_b$ 设成任意复数所得的矩阵幂属于群的复代数包络，并没有自动对应实际闭路。

式 (13) 给出两个不同的充要条件：

- 在基点返回同一个**数值**：$f_q^w(1)=f_q(1)$，当且仅当 $B_w(q)=0$。
- 返回同一个**函数芽**：$f_q^w=f_q$，当且仅当 $A_w(q)=B_w(q)=0$。

两种条件都不使用目标值 $F_q(1)$。特别地，对任意活跃 $b$，合法整数词

$$
w_b=M_b^NC_b^{-b}
\quad\Longrightarrow\quad
F_q^{w_b}-F_q=-2\pi i\,Nc_b\log z.
\tag{14}
$$


这个词在 $z=1$ 总是返回原数值，却从不返回原芽；返回差甚至在 $z=0$ 有对数障碍。它是“端点回来不等于可用全局叶”的全参数具体实例，无需假设任何未知周期关系。

### 5. 有理微分单值化的完整分类

**定理 3。** 固定非零 $q$，令 $P\in\mathbb C(z)[\partial_z]$ 为任意有限阶有理系数微分算子。若 $PF_q$ 在任意一个活跃分支点具有平凡局部单值化，则

$$
P1=P\log z=0,
\qquad P=Q\theta^2,\quad Q\in\mathbb C(z)[\partial_z],
\qquad PF_q=QR_q\in\mathbb C(z).
\tag{15}
$$


若 $P$ 的系数属于 $K(z)$，则可以取 $Q\in K(z)[\partial_z]$，且输出属于 $K(z)$。

**证明。** 有理微分算子与解析继续交换。由一个活跃点的 (4)，$P(\log z+\kappa)=0$，其中 $\kappa$ 是固定复常数。写 $P=\sum_{j=0}^ra_j(z)\partial_z^j$，则

$$
P(\log z+\kappa)=a_0(z)(\log z+\kappa)
+\sum_{j=1}^ra_j(z)(-1)^{j-1}(j-1)!z^{-j}.
\tag{16}
$$


因为 $\log z$ 不属于 $\mathbb C(z)$，等式 (16) 恒零迫使 $a_0=0$，以及余下有理函数恒零。因此 $P1=P\log z=0$。

在微分算子 Ore 环中，对首一算子 $L=\partial_z^2+z^{-1}\partial_z$ 作右除法，写 $P=Q_0L+u(z)\partial_z+v(z)$。余项同样杀死 $1$ 和 $\log z$：先代入 $1$ 得 $v=0$，再代入 $\log z$ 得 $u/z=0$。所以余项为零。由于 $\theta^2=z^2L$，重写右因子得到 $P=Q\theta^2$。代入 (2) 即得有理输出。所有除法都保持原系数域。证毕。

这一定理同时覆盖先乘、除有理函数后再作有理微分的操作，因为它们的复合仍属于同一个有理系数微分算子环。其含义是：在这个固定直接源上，将任意活跃分支彻底微分单值化，得到的是已经消去两次积分齐次部分的有理函数。

输出仍可能保留 $q$ 的信息，例如 $R_q$ 的留数决定所有 $c_b$；因此不能说它丢失了方向 $q$。准确的限制在于，$PF_q$ 对 $F_q\mapsto F_q+A\log z+B$ 不变，单值化性质无法识别端点常数 $F_q(1)$。利用输出再做规范积分是另一项工作，会重新引入相应周期。

#### 5.1 最小阶数始终为三

由 (2) 给出显式三阶算子

$$
\mathcal L_q=\left(\theta-\frac{\theta R_q}{R_q}\right)\theta^2,
\qquad \mathcal L_qF_q=0.
\tag{17}
$$


另一方面，活跃点的局部变差给出 $\log z+\kappa$，与绕原点的继续做交换子又给出非零常数。因此 $F_q$ 的单值化轨道的复线性张成恰为

$$
\operatorname{span}_{\mathbb C}\{F_q,\log z,1\}.
\tag{18}
$$


这三个函数复线性无关：$F_q$ 有活跃点的非平凡分支，而 $1$、$\log z$ 在该点均单值，剩下 $1$ 与 $\log z$ 独立。任何有理系数标量 ODE 的全部继续均仍为它的解，故其阶数至少为 $3$。结合 (17)，$F_q$ 的最小标量 ODE 阶数恰为 $3$。

这项秩结论同样不随 $F_q(1)=0$ 改变。它只针对一个固定 $q$ 的直接源；把全部数域共轭加入同一个算术函数包后，所需秩应重新计算。

### 6. 全奇 regulator 的谱：非本原特征的 Euler 因子

下面严格计算“一个关系可运输至所有圆分嵌入”的强度。令
$D_N(a)=\operatorname{Im}\operatorname{Li}_2(\zeta_N^a)=2\Lambda(\pi a/N)$；它是 $G$ 上的奇实函数。

对任意模 $N$ 的奇 Dirichlet 特征 $\chi$，记其本原诱导特征为 $\chi^*$、导子为 $f\mid N$。定义

$$
S_N(\chi)=\sum_{a\in G}\overline{\chi(a)}D_N(a).
$$


**定理 4。** 对所有这样的 $\chi$，

$$
S_N(\chi)
=-i\,\frac fN\,\tau(\overline{\chi^*})L(2,\chi^*)
\prod_{\substack{p\mid N\\p\nmid f}}
\bigl(1-p\overline{\chi^*}(p)\bigr)
\ne0.
\tag{19}
$$


这里 $\tau(\overline{\chi^*})=\sum_{a\bmod f}\overline{\chi^*}(a)e^{2\pi ia/f}$；只对**不整除导子**的素数出现额外 Euler 因子，$N/f$ 中与 $f$ 共用的素因子只体现在前面的 $f/N$。

**证明。** 先令
$T_N(\chi)=\sum_{a\in G}\overline{\chi(a)}\operatorname{Li}_2(\zeta_N^a)$。由于 $\chi(-1)=-1$，将 $a$ 换成 $-a$ 得
$S_N(\chi)=T_N(\chi)/i=-iT_N(\chi)$。这里不能把 $\operatorname{Im}$ 穿过复特征系数；使用奇性才是合法计算。

令 $P_0=\prod_{p\mid N,\,p\nmid f}p$。对这些额外素数作容斥：

$$
T_N(\chi)=\sum_{d\mid P_0}\mu(d)\overline{\chi^*}(d)
\sum_{b\bmod N/d}\overline{\chi^*}(b)
\operatorname{Li}_2(\zeta_{N/d}^b).
\tag{20}
$$


设 $k=N/(df)$，将内层按 $b=r+ft$ 分组，$r\bmod f$、$0\le t<k$。绝对收敛的级数给出分布公式

$$
\sum_{t=0}^{k-1}\operatorname{Li}_2\bigl(e^{2\pi i(r+ft)/(fk)}\bigr)
=\frac1k\operatorname{Li}_2(e^{2\pi ir/f}).
\tag{21}
$$


所以内层等于 $(df/N)T_f(\chi^*)$。代回容斥得

$$
T_N(\chi)=\frac fN T_f(\chi^*)
\prod_{p\mid N,\,p\nmid f}(1-p\overline{\chi^*}(p)).
\tag{22}
$$


本原 Gauss 求和身份和绝对收敛再给出
$T_f(\chi^*)=\tau(\overline{\chi^*})\sum_{n\ge1}\chi^*(n)/n^2$，即所需 L 值。其非零性分别来自 $|\tau(\overline{\chi^*})|=\sqrt f$、$\operatorname{Re}(2)>1$ 上的非零绝对收敛 Euler 乘积，以及 $|p\overline{\chi^*}(p)|=p>1$。证毕。

符号与因子校对实例：$N=12$ 的 $\chi_{-3}$ 给 $S_{12}=3\sqrt3L(2,\chi_{-3})/4$；$\chi_{-4}$ 给 $S_{12}=8L(2,\chi_{-4})/3$。$N=8$ 的诱导 $\chi_{-4}$ 则给 $S_8=L(2,\chi_{-4})$，没有把重复的素数 $2$ 错计入额外 Euler 因子。

### 7. Galois 稳定性桥梁与目标完全等价

令 $V^-_{\mathbb Q}$ 为 $G$ 上所有奇有理函数组成的向量空间，定义

$$
E(c)=\sum_{a\in G}c(a)D_N(a),
\qquad \mathcal R_N=\ker(E:V^-_{\mathbb Q}\to\mathbb R).
\tag{23}
$$


用 $(\rho_gc)(a)=c(g^{-1}a)$ 表示 $G$ 的自然置换作用；在 $I_N$ 坐标中这就是带符号的有理置换。

**定理 5。** 对每个固定 $N$，以下三项等价。

1. Milnor 猜想 B 在该 $N$ 成立，即 $\mathcal R_N=0$。
2. $\mathcal R_N$ 对全部 $\rho_g$ 稳定。
3. 每个原有理关系都能运输为全部关系 $\sum_ac(a)D_N(ga)=0$，$g\in G$。

**证明。** 第一项显然蕴含第二项和第三项，第二项与第三项由定义等价。证明第三项蕴含第一项即可。

考虑 $V^-_{\mathbb C}$ 上的卷积算子

$$
(\mathcal C_Nu)(g)=\sum_{a\in G}u(a)D_N(ga^{-1}).
\tag{24}
$$


各奇特征构成 $V^-_{\mathbb C}$ 的基，且
$\mathcal C_N\chi=S_N(\chi)\chi$。由定理 4，每个特征值非零，故 $\mathcal C_N$ 可逆。若定义 $Ju(a)=u(a^{-1})$，则
$\mathcal C_NJc(g)=\sum_ac(a)D_N(ga)$。第三项使该函数恒零；$J$ 与 $\mathcal C_N$ 都可逆，因此 $c=0$。证毕。

这个证明使用复 Fourier 对角化以验证一个完整实矩阵的可逆性。它没有把代数系数换基错误当作有理数值无关性：真正加入的假设是全部关系都存在，即第三项。

对原点幂级数的代数系数可以作 $\sigma_g$：

$$
\sigma_g(F_q)(z)=\sum_bc_b\operatorname{Li}_2(\zeta_N^{gb}z)
$$


是逐系数定义的另一解析函数。然而从指定嵌入的 $F_q(1)=0$ 不能推出这一个新函数在 $1$ 也为零。端点评价包含无限极限；代数域上的 $\sigma_g$ 没有被证明与此超越数值的评价交换。定理 5 表明，普遍建立这种运输性质本身就完成了猜想，因而它是实质性研究目标，不能作为免费规则使用。

#### 7.1 代数余切的运输可以合法完成：普通点零阶至多为二

定义代数函数值

$$
k_N(a)=\frac{1+\zeta_N^a}{1-\zeta_N^a}=i\cot(\pi a/N)\in K.
\tag{25}
$$


**定理 6。** 对每个 $N\ge3$ 和每个非零有理 $q$，

$$
R_q(1)=i\sum_{a\in I_N}q_a\cot(\pi a/N)\ne0.
\tag{26}
$$


**证明。** 对每个模 $N$ 的奇特征，余切部分分式展开按 $a$ 与 $N-a$ 配对给出

$$
\sum_{a\in G}\overline{\chi(a)}k_N(a)
=\frac{2Ni}{\pi}L(1,\overline\chi)\ne0.
\tag{27}
$$


具体地，$\sum_{m\ge0}[(Nm+a)^{-1}-(Nm+N-a)^{-1}]=(\pi/N)\cot(\pi a/N)$，乘以奇特征并对半部求和即为 (27)。这些配对后的级数绝对收敛。最后的非零性是 Dirichlet 的 $L(1,\chi)\ne0$ 定理，适用于全部非主特征；奇特征必非主特征。DLMF 25.15.9 明确记录了该结论。

式 (27) 中 $\overline\chi$ 始终是**模 $N$ 的完整诱导特征**。若改写成本原导子 $f$ 的函数，则 DLMF 25.15.4 给出

$$
L(1,\overline\chi)=L(1,\overline{\chi^*})
\prod_{p\mid N,\,p\nmid f}\left(1-\frac{\overline{\chi^*}(p)}p\right).
\tag{27a}
$$


这些因子均非零。它们与二重对数谱 (19) 中的 $1-p\overline{\chi^*}(p)$ 属于不同公式，不能混用。

因此与 (24) 相同、以 $k_N$ 为核的卷积在奇子空间可逆。若 $\sum_{a\in I_N}q_ak_N(a)=0$，这次等式完全位于代数数域 $K$，所以可以合法应用每个 $\sigma_g$，得到 $\sum_aq_ak_N(ga)=0$。扩成奇向量后，由刚证明的卷积可逆性得 $q=0$，矛盾。证毕。

这一证明同时清楚展示两种运输的差别：余切值在固定代数域内，故数值等式可以作全部 Galois 共轭；二重对数值的对应操作正是 §7 未解决的桥梁。

**推论 6.1。** 假设原关系 $F_q(1)=0$。由 (6)、(26) 及 $\theta^2F=z^2F''+zF'$，

$$
\operatorname{ord}_{z=1}F_q=
\begin{cases}
1,&r_q\ne0,\\
2,&r_q=0.
\end{cases}
\tag{28}
$$


所以对这个直接源，利用原关系在普通点 $1$ 做有理除法，最多移除二阶零；$F_q/(1-z)^3$ 对每个非零有理关系方向都仍有极点。

**推论 6.2。** 对全部非零有理 $q$，沿完整周期截断 $n=Nm$ 有更精确的非零首项

$$
h_{Nm}=F_q(1)-\frac{R_q(1)}{(Nm)^2}+O_{N,q}(m^{-4}),
\qquad R_q(1)\ne0.
\tag{29}
$$


证明是在 (7) 再展开一阶。单根尾和的 $n^{-3}$ 项为
$-2\alpha^{n+1}/[(1-\alpha)^2n^3]$。当 $n\equiv0\pmod N$ 时，$\alpha/(1-\alpha)^2$ 对 $\alpha\leftrightarrow\alpha^{-1}$ 不变，与奇系数 $c_{-b}=-c_b$ 配对后精确相消。$n^{-2}$ 项为 $R_q(1)$，再使用定理 6。

在关系假设下，(29) 说明完整周期部分和最终非零，并有精确的 $m^{-2}$ 首项；它没有提供足以支付共同分母的指数小量。

### 8. 一次积分构成真实关系源，并完成全盘路径判据

直接商 §3 的局限并不排除再作一次积分。定义

$$
G_q(z)=\int_0^z\frac{F_q(t)}{1-t}\,dt
=\sum_{n\ge1}g_nz^n,
\qquad g_n=\frac1n\sum_{k=1}^{n-1}\frac{s_k(q)}{k^2}.
\tag{30}
$$


$G_q\in K[[z]]$，原点常数为零。对已经清成整数的固定 $q$，精确有
$n d_{n-1}^2g_n\in\mathcal O_K$；较粗地，$d_n^3$ 清除前 $n$ 项。额外一次积分的费用必须保留。

#### 8.1 原关系消去真实对数分支

将 $F_q(z)=F_q(1)+(z-1)A(z)$ 代入积分，在原支的 $1$ 邻域得到

$$
G_q(z)=-F_q(1)\log(1-z)+B(z),
\qquad B\in\mathcal O_1.
\tag{31}
$$


因此 $G_q$ 在该支的 $1$ 全纯，当且仅当目标关系 $F_q(1)=0$。这里消掉的是一个真实对数分支；(31) 提供了直接商所没有的、关系专属的解析延拓收益。

令 $C_q=\theta F_q$。函数包 $\{1,C_q,F_q,G_q\}$ 在 $K(z)$ 上线性无关，且对微分封闭，秩恰为四。前三项的独立性来自 §5 的三阶最小方程。若 $G_q=AF_q+BC_q+D$，其中 $A,B,D\in K(z)$，微分后比较独立的 $F_q$ 项得 $A'=1/(1-z)$。有理函数的导数在每个有限点的留数均为零，与右端在 $1$ 的非零留数矛盾。由 $C_q'=R_q/z$、$F_q'=C_q/z$、$G_q'=F_q/(1-z)$ 又知该包微分封闭。

#### 8.2 一个一般映射何时真的使 $G_q$ 在全盘可用

固定非恒定全纯映射 $\varphi:\mathbb D\to\mathbb C$，满足 $\varphi(0)=0$、$\varphi'(0)\ne0$，且避开全部活跃 $a_b=\alpha_b^{-1}$。因为 $1-\alpha_b\varphi$ 在圆盘上无零点，对每个活跃 $b$ 存在唯一全纯对数

$$
L_b(u)=\log(1-\alpha_b\varphi(u)),
\qquad L_b(0)=0,
\qquad \widetilde C(u)=-\sum_bc_bL_b(u).
\tag{32}
$$


对每个 $p\in\varphi^{-1}(0)$，令

$$
k_b(p)=\frac{L_b(p)}{2\pi i}\in\mathbb Z,
\qquad A_p(q)=\sum_bc_bk_b(p).
\tag{33}
$$


这些是实际绕行整数；全局对数的原点规范消除了 stem 选择歧义。

**定理 7（全盘亚纯延拓的充要条件）。** 在上述固定映射下，原 $G_q$ 芽拉回到 $\mathbb D$ 后可延拓为单值亚纯函数，当且仅当以下两步条件成立。

1. 对全部 $p\in\varphi^{-1}(0)$，$A_p(q)=0$。
2. 此时规范积分

$$
   \widetilde F(u)=\int_0^u\widetilde C(v)\frac{\varphi'(v)}{\varphi(v)}\,dv
   \tag{34}
$$


   在圆盘上全纯，并且对全部 $r\in\varphi^{-1}(1)$，$\widetilde F(r)=0$。

条件成立时，拉回的 $G_q$ 实际全纯，并由唯一规范原语给出：

$$
\widetilde G(u)=\int_0^u
\widetilde F(v)\frac{\varphi'(v)}{1-\varphi(v)}\,dv.
\tag{35}
$$


**证明。** 在 $\varphi(p)=0$ 处设局部次数为 $e_p\ge1$。式 (34) 被积函数的留数为
$e_p\widetilde C(p)=-2\pi i e_pA_p(q)$。若 $A_p\ne0$，原 $F_q$ 拉回芽在此出现非零 $\log(u-p)$ 项；再积分以构造 $G_q$ 时，该项成为非零解析因子乘 $(u-p)^{e_p}\log(u-p)$，仍不是亚纯芽。因此第一步必要。

若 $A_p=0$，局部 $L_b$ 等于 $2\pi i k_b(p)$ 加上原支的 $\log(1-\alpha_b\varphi)$；加权整数常数相消后 $\widetilde C$ 可被 $\varphi$ 整除，所以 (34) 的被积函数在该点全纯。对所有零点成立后，这个一形式在整个圆盘全纯，故单连通性给出唯一全纯原语 $\widetilde F$，与原 $F_q\circ\varphi$ 的芽一致。

接着，在 $\varphi(r)=1$、局部次数 $e_r$ 处，(35) 被积函数的留数为 $-e_r\widetilde F(r)$。若它非零，$G_q$ 拉回有非零对数项，所以第二步必要。若 $\widetilde F(r)=0$，则这个局部 $F_q$ 分支在 $z=1$ 解析且为零，从而 $\widetilde F$ 在 $r$ 可被 $1-\varphi$ 整除；被积函数在此全纯。所有点都检查后，(35) 成为圆盘上的全纯一形式，其规范原语给出充分性。

这也排除了“只剩亚纯极点”的额外情况：本构造在有限点潜在的障碍均为所写对数项，条件消掉后留下的都是全纯芽。零点与 $1$ 的原像在盘内离散，每个紧子集上有限；逐点可去已使两条被积函数在全盘全纯，无需处理可数孔的额外基本群问题。证毕。

在假设 $F_q(1)=0$ 下，§4 的整数 monodromy 正规形将第二步改写为

$$
\widetilde F(r)=4\pi^2B_r(q),
\qquad B_r(q)=\sum_bc_b\left(\frac bN n_b+m_b\right),
\qquad n_b,m_b\in\mathbb Z.
\tag{36}
$$


路径从原点规范出发，经 $\varphi$ 的像到达所选 $1$ 叶，与原支路径比较即可得到这些整数；第一步成立后 $\widetilde F$ 全盘单值，$B_r(q)$ 的结果不依赖圆盘内的访问路径。于是精确标准为：所有 $0$ 原像付清 $A_p=0$，所有 $1$ 原像付清 $B_r=0$。

#### 8.3 合法的中心交换子确实提供额外原点叶

取任意活跃 $b$。将 §4 的标准 loops 搬到基点 $\rho\in(0,1)$，保持路径避开 $0,1,a_d$。中心交换子 $C_b=[M_0,M_b]$ 是实际整数 continuation word，且

$$
F_q^{C_b}-F_q=4\pi^2c_b,
\qquad
G_q^{C_b}-G_q=-4\pi^2c_b\log(1-z)+\gamma_{b,q},
\tag{37}
$$


其中 $\gamma_{b,q}\in\mathbb C$ 是由同一路径确定的积分常数。第二式直接从第一式微分并积分得到，不需要将 $\gamma_{b,q}$ 假定为代数数。

由 (37)，这个返回 $G_q$ 芽在 $z=0$ 全纯，且其 $F$ 值为 $4\pi^2c_b\ne0$。因此 $G_q$ 的解析继续曲面上有两个不同的普通原点叶：原叶和中心交换子后的叶。它们有 $A=0$，后者的 $B=c_b\ne0$。两芽确实不同，因为其 $G'$ 在原点相差 $4\pi^2c_b$。

若再假设目标关系，原支的 $z=1$ 叶由 (31) 也是普通点。可在该解析继续曲面上选取连接这三个点的有限嵌入树，路径避开其他 $0$、$1$ 原像与全部活跃根；去掉曲面上的离散点不会阻断路径的存在。取足够小的单连通树形邻域 $U$，即可使其恰包含两个 $0$ 原像和一个原支 $1$ 原像。该相对紧的圆盘型邻域可共形参数化为 $\mathbb D$。投影回 $z$ 平面便得到一个实际全纯 $\varphi$，满足 $\varphi(0)=0$、$\varphi'(0)\ne0$，且拉回 $G_q$ 在全盘全纯。将参数圆盘略缩小，同时保留这三个指定原像，便可使映射在闭圆盘的邻域全纯；边界能量因而具有所需的正则性。

所以新源的整数词与至少一种共同好叶的存在性已经完成。这个论证没有估计该映射的 $|\varphi'(0)|$、边界能量或全部数域嵌入的联合代价。

#### 8.4 同费用无条件基线：四维函数包仍不能闭合 CDT

为每个活跃 $b$ 定义另一个原点算术芽

$$
J_b(z)=\int_0^z\frac{F_q(t)}{1-\alpha_bt}\,dt,
\qquad
[z^n]J_b=\frac1n\sum_{k=1}^{n-1}\frac{s_k(q)\alpha_b^{n-1-k}}{k^2}.
\tag{38}
$$


因此 $n d_{n-1}^2[z^n]J_b\in\mathcal O_K$，与 $G_q$ 具有相同的明确分母 profile。$\{1,C_q,F_q,J_b\}$ 也有秩四：若有有理关系，将迫使一个有理函数的导数等于 $1/(1-\alpha_bz)$，与其非零留数矛盾。

对任意定理 7 中 $G_q$ 合法的映射，$\widetilde F$ 已全盘全纯，且 $1-\alpha_b\varphi$ 无零点，所以

$$
J_b\circ\varphi=
\int_0^u\widetilde F(v)\frac{\varphi'(v)}{1-\alpha_b\varphi(v)}\,dv
\tag{39}
$$


自动给出全盘全纯延拓。这个结论不使用 $F_q(1)=0$。因此任何只使用四维包 $\{1,C_q,F_q,G_q\}$ 的共同映射、秩与上述共同分母 profile 的 CDT 负预算，也会错误地否定已经无条件存在的四维包 $\{1,C_q,F_q,J_b\}$。在相同费用表的范围内，前一包不能独自给出矛盾。

这是经独立逐项复核的限制。它适用于额外原点叶的映射，故 §8.3 的中心交换子不能凭自身越过这项基线。它不否定对新的真实分母抵扣或更大的函数包继续核算。

#### 8.5 全部活跃根的扩张包具有可证明的秩

记活跃指标数为 $t\ge2$。完整包

$$
\{1,C_q,F_q\}\cup\{J_b:c_b\ne0\}\cup\{G_q\}
\tag{40}
$$


在 $K(z)$ 上线性无关，秩为 $t+4$；删去 $G_q$ 的包无条件有秩 $t+3$。它们各自微分封闭。

**证明。** 对相应原语统一写 $Y_j'=r_j(z)F_q$，其中 $r_j$ 是 $1/(1-z)$ 或各 $1/(1-\alpha_bz)$。假设在模掉 $\operatorname{span}_{K(z)}\{1,C_q,F_q\}$ 后存在有理关系，选取原语项数最少的一条，并将某个原语系数除成 $1$。求导使这一项消失；由项数最少性，其他原语系数的导数必须全部为零，因此它们都是常数。再比较独立的 $F_q$ 项，得到某个有理函数的导数等于这些 $r_j$ 的常系数线性组合。它们的简单极点两两不同，逐点比较留数迫使全部常数系数为零，矛盾。证毕。

§8.4 只排除写明的四维预算，不自动排除这个扩张包。要使用 (40)，必须对同一包完成真正的全处预算；本稿没有证明该预算为负。

### 9. 对线路⑥的实际结论

本文完成了直接源的以下全参数计算：

- 精确的局部分支、有限覆盖障碍，以及半径恒为 $1$；
- 普通点除法带来的可去极点和 $n^{-2}$ 系数收益，同时证明亚纯延拓叶不变；
- 实际整数路径群的完整像、端点返回与芽返回的两个条件；
- 有理微分单值化只能产生有理函数的分类，以及最小微分阶数恒为 $3$；
- 包括非本原特征在内的完整奇谱；
- 原关系空间的 Galois 稳定性与固定分母猜想的等价。
- 代数余切给出的全方向非零二阶导数、普通点零阶至多为二，以及完整周期部分和的非零 $m^{-2}$ 首项。
- 一次积分源 $G_q$ 的真实关系敏感对数分支；任意全盘映射的整数原像充要条件；一个合法中心交换子及共同好叶的存在性；同费用四维无条件基线和完整扩张包的秩。

这些结果没有判定仓库原高维 Source 的实际 B 配对、整数词或 CDT 净预算。对本文新构造的直接周期源，关系敏感奇点、明确整数词和某种共同好叶已经得到证明；负预算仍未完成。四维包在写明的费用表下由无条件 $J_b$ 包严格阻止；扩张包需要新的实际算术或解析控制。

若新的系统只把关系放进一个普通点的常数项，再除以一个有理因子，§3 已说明为什么它不能单独产生 CDT 的亚纯延拓优势。若计划用群作用把一个数值关系传播至全部嵌入，§7 给出了需要独立证明的精确命题。

### 文献与核验范围

1. NIST DLMF，§25.12，二重对数级数与解析性质：<https://dlmf.nist.gov/25.12>。
2. NIST DLMF，§27.8、§27.10，特征正交与 Gauss 求和：<https://dlmf.nist.gov/27.8>、<https://dlmf.nist.gov/27.10>。
3. NIST DLMF，§25.15，Dirichlet L 函数及 Euler 乘积：<https://dlmf.nist.gov/25.15>。
4. F. Calegari、V. Dimitrov、Y. Tang，*The linear independence of 1, ζ(2), and L(2, χ−3)*，所读作者 PDF 的 §2.5、§2.7、§2.9；本文仅引用其亚纯 pullback 与共同映射条件：<https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf>。

各一般 $N$ 结论由正文证明承担。公式检查使用普通浮点数核对 39 组谱归一化，并使用有理数精确运算核对 126 组整数词。完整核验范围汇总于正文 F；这些检查不承担未知周期的非零性或有理线性无关性证明。


