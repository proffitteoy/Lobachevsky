# 单位根二重对数的二维扩张与 Milnor 猜想

2026-12-14 · 本地条件证明稿，待审。记号与[问题定义](../../docs/problem.md)一致。[原稿](https://github.com/proffitteoy/Lobachevsky/blob/ae720bd493cd0abfb34e27bff0ad7251e3366e58/research/routes/cyclotomic-fixed-line.md)的切向端点论证在 §3.3 改为显式三字计算。§4 固定扩张两端的有理标记，比较路径调节子和 Bloch 调节子。文献版本和核读范围见[来源](#sources)。

**结论及依赖。** 采用 OpenAI《Monodromy and algebraic relations among periods》的推论 7.2，并采用其配套手稿《Algebraic independence of odd zeta values》引理 3.1 的实现兼容性，在下述经典结果下，对每个 $N\ge3$ 有

$$
\sum_{a\in I_N} q_a\Lambda(\pi a/N)=0,\quad q_a\in\mathbb Q
\quad\Longrightarrow\quad q=0,
\qquad
I_N=\{a\in\mathbb Z:0<a<N/2,\ (a,N)=1\}.
\tag{1}
$$

这是 Milnor 猜想 B。由[形式分布关系的有理约化](../../docs/problem.md)随即得到猜想 A。下文给出从外部输入到 (1) 的论证，未独立验证新预印本的整套证明。本文用一个固定嵌入上的周期判据，绕开了[原 Rodrigues 分母估计](../../proof/BLOCKER.md)，没有给出该估计。

[此前的 Hodge 分裂推导](../structural-period/HODGE_BRIDGE_ZH.md)把实关系转成一个扩张在指定嵌入上的分裂。现在直接构造它的对偶方向，用一条路径同时读出常数 $1$ 和原有理关系。全体嵌入只用于证明动机扩张非平凡。最后一步才回到指定嵌入。

<a id="test"></a>

## 1. 需要的单嵌入判据

固定 $F=\mathbb Q(\zeta)$，$\zeta=\exp(2\pi i/N)$，用这个嵌入做 Betti 标记。对一个数域上的系统 $V$ 写

$$
c_V:V_B\otimes_{\mathbb Q}\mathbb C
\longrightarrow V_{\mathrm{dR}}\otimes_F\mathbb C.
$$

**外部输入 [M，推论 7.2，Fixed line test]。** 系统需满足 [M，§§5.3、8.1] 的兼容表示条件。设 $e$ 为整 Betti 行。若在定义域的每个有限扩域上，$e$ 的 Galois 平移都在 $\mathbb Q_2$ 上张成整个对偶空间，则

$$
v\in V_{\mathrm{dR}}(\overline{\mathbb Q}),\qquad
e(c_V^{-1}v)=0\quad\Longrightarrow\quad v=0.
\tag{2}
$$

这里经 Betti–étale 比较把 $e$ 看作 $2$ 进对偶向量。平移取 $e\circ g$ 或 $e\circ g^{-1}$ 得到同一个集合。有理行可以先乘正整数清分母。所需几何条件是从 Tate 线、光滑拟射影簇上同调或相对光滑除子的上同调，经过有限直和、张量积和子商得到系统。定义子商的映射也须在有理 Betti 混合 Hodge 结构、代数 de Rham 和算术 $2$ 进实现中相容。在数域点上水平性自动满足。

**二维情形。** 若有兼容系统
$$
0\longrightarrow\mathbb Q(0)\xrightarrow{\ 1\ }V
\longrightarrow\mathbb Q(-2)\longrightarrow0
\tag{3}
$$
且其 $2$ 进实现在任意有限扩域后不分裂，则任意满足 $e(1)=1$ 的有理 Betti 行都满足 (2) 的张成条件。事实上，若在某个有限扩域后轨道张成真子空间，它只能是一条直线，于是 $\ker e$ 为 Galois 稳定直线。由 $e(1)=1$，此线与常数线互补，投影到 $\mathbb Q_2(-2)$ 给出同构，产生分裂，矛盾。

**在本题中复核推论 7.2 的最后一步。** 可以把外部输入 (2) 换成 [M 的命题 7.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2987-L3055)。对下文的二维 $V$，权为 $0,4$，Hodge 指标为 $0,2$，取该命题的界 $a=4$，链为 $0\subset V_B$。若 $v\ne0$ 且 $e(c_V^{-1}v)=0$，在 de Rham 侧另设过滤
$$
\mathcal F^0=V_{\mathrm{dR}},\qquad
\mathcal F^1=\cdots=\mathcal F^n=\overline{\mathbb Q}v,\qquad
\mathcal F^{n+1}=0
$$
（先扩标量到 $\overline{\mathbb Q}$）。这是额外的过滤，不改变原 Hodge 指标。平均过滤指标为 $n/2$。固定 $\alpha=1/2,\ \beta_-=4/5,\ \beta_+=9/10$，满足 [M，§5.3] 的指数条件。[M，§5 的正下界](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2314-L2324) $\eta_0=\eta_0(\beta_+)>0$ 与 $n$ 无关。

取 $n>4(3-\eta_0)/\eta_0$ 后固定定义全部数据的数域 $E$。无需扰动过滤，基、链和行都是固定的。平移在 $\mathbb Q_2$ 上张成，故生成的 $\mathbb Z_2$ 模具有固定有限指数。在尺度 $k$ 取标记深度 $m=\lfloor(\log_2 k)/16\rfloor$，原标记及平移标记的每组嵌入占比至少为 $2^{-4m}/[E:\mathbb Q]$，故占比乘 $k^{1/2}$ 足以控制固定高度和 $\log k$。关键是这些嵌入都延拓 **同一个** $E\hookrightarrow\mathbb C$，只改变有限标记。原行 $e$ 在每组中都消去第一步过滤，无需假设平移行也消去它。由命题 7.1 得 $n/2\le 4(3-\eta_0)/(2\eta_0)$，矛盾。此核对说明如何使用平均阶估计，未验证该估计的全部上游证明。

<a id="words"></a>

## 2. 在同一个路径空间中取两个坐标

固定 $0\ne q\in\mathbb Q^{I_N}$。令 $X=\mathbb P^1_F\setminus(\{0,\infty\}\cup\mu_N)$。记 $P$ 为从 $0$ 处切向量 $+1$ 到 $1$ 处切向量 $-1$ 的幺幂路径挠子，记 $A=W_4\mathcal O(P)$ 为路径函数的长度至多二的部分。[DG，定理 4.4、§§5.1–5.9] 给出混合 Tate 动机及其分次纤维函子 $\omega$ 下的模型。$\omega(A)$ 的坐标是非交换字的系数，字母为 $e_0$ 和 $e_\eta$（$\eta\in\mu_N$）。用 $[w]p$ 表示级数 $p$ 中字 $w$ 的系数。在分次模型中定义

$$
x_\eta(p)=[e_0e_\eta]p,\quad
f_a=x_{\zeta^a}-x_{\zeta^{-a}},\quad
f_q=\sum_{a\in I_N}q_af_a,\quad
L_q=\langle 1,f_q\rangle_{\mathbb Q}\subset\omega(A).
\tag{4}
$$

字母的下标是标号，$q_a$ 才是系数。各对标号互不相交。自由李代数的包络代数是张量代数，字坐标在线性意义下构成基，故 $q\ne0$ 时 $f_q\ne0$。这是形式坐标的结论，尚未对路径取值。

### 2.1 为什么这两个坐标组成子动机

按 [DG，(5.11.4)–(5.11.5)、命题 6.6]，动机群幺幂部分的元素在路径上作用为
$$
p\longmapsto h\,\theta_h(p),\qquad
\theta_h(e_0)=e_0,\qquad
\theta_h(e_\eta)=([\eta]h)^{-1}e_\eta([\eta]h),
\qquad [e_0]h=0.
$$
这里 $[\eta]$ 固定 $e_0$ 并把 $e_\alpha$ 换成 $e_{\eta\alpha}$。末项来自把路径投到 $\mathbb G_m$ 后得到的平凡挠子。具体地，起点切向量与终点在该投影中都对应 $1$。

设 $h_1$ 为 $h$ 的一次项。共轭对 $e_\eta$ 添加的二次项为 $e_\eta[\eta]h_1-([\eta]h_1)e_\eta$，不含 $e_0$。因此 $\theta_h$ 不改变任何 $e_0e_\eta$ 的系数。再左乘 $h$ 时唯一可能的交叉项 $[e_0]h\,[e_\eta]\theta_h(p)$ 也为零。于是
$$
x_\eta(h\,\theta_h(p))=x_\eta(h)+x_\eta(p).
\tag{5}
$$
对函数取逆作用仍保持 $L_q$。分次环面在二字坐标上按 $t^{-2}$ 作用，在常数上平凡。以上等式对任意 $\mathbb Q$ 代数上的点成立，故 $L_q$ 是动机群的子表示。由 [DG，§§2.1、5.3，命题 2.2] 得到子动机 $W_q\subset A$，满足 $\omega(W_q)=L_q$。它的两个非零分次分别是 $\mathbb Q(0)$ 和 $\mathbb Q(-2)$，权重 $2$ 的分次为零。**固定 (3) 的标记**，令常数 $1$ 对应子对象的标准元，令 $f_q$ 的像对应商对象的标准元。以下 $[W_q]$ 总指带这两个标记的扩张类。

由 [DG，§2.9、命题 2.10、§5.8]，$W_{q,\mathrm{dR}}=\omega(W_q)\otimes_{\mathbb Q}F$，且 $F^2_{\mathrm{Hdg}}W_{q,\mathrm{dR}}=F f_q$。商映射在这条线上是同构，故 $f_q$ 是上述标准元的唯一 $F^2$ 提升。只要求属于 $F^2$ 还不够。例如 $i\in F$ 时，$i f_q$ 仍在这条线上，但它在商中的像是标准元的 $i$ 倍。

### 2.2 直线路径的实际周期

对 $\sigma_b:F\hookrightarrow\mathbb C$，$\sigma_b(\zeta)=\zeta^b$，用 $\gamma_b$ 表示在直线路径 $[0,1]$ 上求值的有理 Betti 行。它在 $W_q$ 上满足 $\gamma_b(1)=1$。以下用相同符号表示字坐标的 de Rham 向量，$c_b$ 表示相应比较。依 [DG，§5.16、命题 5.17] 的次序，左侧字母在外层。若 $\eta\ne1$，有
$$
\begin{aligned}
\gamma_b(c_b^{-1}x_\eta)
 &=\int_0^1\frac{dt}{t}\int_0^t\frac{du}{u-\sigma_b(\eta)}\\
 &=\int_0^1\frac{\log(1-t/\sigma_b(\eta))}{t}\,dt
 =-\operatorname{Li}_2(\sigma_b(\eta)^{-1}).
\end{aligned}
$$
对数从 $t=0$ 的零值连续延拓。展开积分后各项的绝对积分之和为 $\sum_{n\ge1}1/n^2$，故可以逐项积分。所有用到的 $\eta$ 都异于 $1$，内层积分在 $t=0$ 为 $O(t)$，无需另加端点正则化常数。由[归一化公式](../../notes/identities.md)得到

$$
\boxed{\ \gamma_b(c_b^{-1} f_q)
 =\sum_a q_a\bigl(\operatorname{Li}_2(\zeta^{ab})-\operatorname{Li}_2(\zeta^{-ab})\bigr)
 =4i\sum_a q_a\Lambda(\pi ab/N).\ }
\tag{6}
$$

每个 $b$ 都重新计算相应路径积分。式 (6) 没有让数域自同构作用在超越数值上。

<a id="geometry"></a>

## 3. 为什么 (2) 适用于这个子动机

[M] 要求几何表示。我们将 $W_q$ 写成由一个光滑仿射七维簇的 $H^7$ 和 Tate 线经有限直和、张量和子商构成的对象。[Z，§3] 的普通路径命题原文只处理去掉 $\{0,1\}$ 或 $\{0\}$ 的仿射直线和有理端点。§§3.1–3.2 逐项说明为何可以改用有限个 $F$ 有理穿孔，§3.3 只需要 $j=3$。

### 3.1 两个不同的普通端点

设 $Y=\mathbb A^1_F\setminus\Sigma$，其中 $\Sigma\subset F$ 有限，$o,r\in Y(F)$ 且 $o\ne r$。记 $T_j(o,r)$ 为从 $o$ 到 $r$ 长度至多 $j$ 的路径函数。$j=0$ 给出常数。对 $j\ge1$，在 $B=Y^j$ 上设
$$
t_0=o,\qquad t_{j+1}=r,\qquad
d_i=t_{i+1}-t_i\quad(0\le i\le j),\qquad D=\bigcup_{i=0}^j\{d_i=0\}.
$$
则有三种实现相容的同构
$$
T_j(o,r)\simeq H^j(B,D).
\tag{7}
$$

具体核对如下。

* [DG，§§3.6–3.13、4.1–4.2] 的路径模型取 $Y^s$ 的上链，余面插入端点或重复相邻坐标，除去退化项并截到 $s\le j$。仿射直线的约化上链由留数给出 $\mathbb Q(-1)[-1]^{\oplus|\Sigma|}$。长度 $s$ 的张量项经总复形移位后集中在次数零，重数为 $|\Sigma|^s$。因而长度与权重 $2s$ 的截断相符。
* 用各分量的交来写相对复形。若恰好略去 $s+1$ 条等式，剩余等式把 $o,t_1,\ldots,t_j,r$ 分成两端固定、中央有 $s$ 个自由块的链，交即为 $Y^s$。全部等式的交为空。这一步只用到 $o\ne r$。相对复形移位 $[j]$ 后，按 [Z，命题 3.2 的证明] 取符号，把每列的副本相加，再投到正规化商，得到 [DG，命题 3.10] 的比较。记 $S\subset\{0,\ldots,j\}$ 是略去的等式指标集，$B'=S^c$。对这项乘 $(-1)^{\sum_{b\in B'}b+\binom{|B'|}{2}}$ 后，删去 $S$ 中第 $i$ 个指标的符号是 $(-1)^{s+i}$（从零起算），与正规化复形一致。
* 为检查拟同构，用 Dold–Kan 分解按正规化次数 $h$ 过滤。在第 $h$ 个分次，源的每一份正规化上链由非空 $S$ 和保序满射 $S\twoheadrightarrow\{0,\ldots,h\}$ 标记。若某次删项使标记不再满射，该项取零。取由标号 $h$ 的原像恰为 $\{j\}$ 的项组成的子复形。商复形上，若缺 $j$ 就在末尾添加标号为 $h$ 的 $j$，否则取零。删去末项的符号为正，其余删项成对抵消或落入所保留的子复形，故这是收缩同伦。当 $h=0$ 时子复形只剩 $\{j\}$。当 $h>0$ 时去掉 $j$ 并归纳，最终恰剩 $S=\{j-h,\ldots,j\}$ 上的一个正规化副本，比较在其上为恒等。这段正规化运算与穿孔数无关。
* 上述交、余面、退化都在 $F$ 上定义。各 $Y^s$ 在 $(\mathbb P^1)^s$ 中的边界为坐标正规交叉除子，坐标映射保持所用的对数形式。Betti 与过滤 de Rham 比较由同一图表得到。此处采用 [Z，引理 3.1、附录 A] 对**有限上链图表及其总复形**的 étale 实现与比较，适用于任意数域。这样保留了扩张数据。

### 3.2 把相交的边界移入光滑簇上同调

$D$ 一般不光滑，不能直接作为 [M] 允许的光滑除子。置 $b=j+1$，在 $B\times\mathbb A^{2b}$ 上取
$$
Z=\{u_iv_i=d_i\ (0\le i\le j)\},\qquad
\epsilon=\prod_i(1-s_i^*),
$$
其中 $s_i$ 把 $(u_i,v_i)$ 换成 $(1,d_i)$，保留其余坐标。任一相交的等式子集对应若干条链，各链至多有一个固定端点，故这些 $d_i$ 的微分线性无关。雅可比判据给出 $Z$ 光滑。各 $s_i$ 是交换的幂等映射。

记 $Z_D$ 为 $D$ 的逆像，$Z^\circ$ 为各 $u_i\ne0$ 的开集。按 [Z，引理 3.3]，在 $\epsilon$ 像上有
$$
H^*(Z)\ \longleftarrow\ H^*(Z,Z_D)
\longrightarrow\ H^*(Z^\circ,Z^\circ\cap Z_D)
$$
两箭头均为同构。左边用 $Z_D$ 的闭覆盖。在任意非空交上至少有一个因子 $u_iv_i=0$，可缩到 $(1,0)$，故 $1-s_i^*$ 杀掉该交的上同调。右边在 $D$ 外相同。在 $D$ 上取以各消失的 $d_i$ 为部分坐标的小多圆盘，同时把对应的 $(u_i,v_i,d_i)$ 缩成 $(a u_i,a v_i,a^2d_i)$，$a$ 从 $1$ 降到 $0$。其余因子固定 $u_i$，重算 $v_i$。在开集上则固定全部 $u_i$ 并同样缩底坐标。这使两边相对上链的导出直像在 $D$ 上的茎都无上同调。

在 $Z^\circ=B\times\mathbb G_m^b$ 上，$\epsilon$ 恰好选出每个环面因子的 $H^1$，故
$$
H^j(B,D)(-b)\simeq\epsilon H^{j+b}(Z).
\tag{8}
$$
同伦只用来检验 Betti 同构。两箭头、幂等元和外积本身来自代数映射及上同调函子性，因而 (8) 在三种实现中相容。

### 3.3 用三字环路函数恢复二字坐标

取 $Y=X$，普通点 $x=1/2,\ z=2$，切向点 $y_0=+1_0,\ y_1=(-1)_1$。写 $P_{v,u}$ 为从 $u$ 到 $v$ 的路径挠子。下列路径合成、求逆、局部单值绕行是动机态射，见 [DG，§§4.1–4.4、4.11、5.2、5.5、5.8]。在 $\omega$ 中用规范路径识别各挠子以便计算系数。这个平凡化不要求是动机态射。

**普通环路。** 令 $T=T_3(x,z)$，$C=W_6\mathcal O(P_{x,x})$。映射 $(u,v)\mapsto u^{-1}v$ 从 $P_{z,x}^2$ 满到 $P_{x,x}$，故拉回给出 $C\hookrightarrow T^{\otimes 2}$。确实，在 $\omega$ 中固定 $u$ 后可任取 $u^{-1}v$，而长度至多三的字拉回时每个因子的长度都至多三。由 (7)–(8)，
$$
T\simeq\bigl(\epsilon H^7(Z)\bigr)(4),\qquad
Z:\ u_i v_i=t_{i+1}-t_i\quad(0\le i\le3)
$$
其中 $(t_1,t_2,t_3)\in X^3$，$t_0=x,\ t_4=z$。

**把绕行运回 $x$。** 令 $p_i\in P_{y_i,x}$，记局部单值态射为 $m_i:\mathbb Q(1)\to P_{y_i,y_i}$。把 $C$ 中的函数沿 $(p_i,t)\mapsto p_i^{-1}m_i(t)p_i$ 拉回，取关于 $t$ 的一次齐次部分。由于 $\mathcal O(\mathbb Q(1))$ 的一次项是 $\mathbb Q(-1)$，等价地得到动机态射
$$
C\otimes\mathbb Q(1)\longrightarrow\mathcal O(P_{y_i,x}).
$$
令 $S_i$ 为其像与常数线之和。它是 $\mathbb Q(0)\oplus(C\otimes\mathbb Q(1))$ 的商。在 $\omega$ 中 $m_i(t)=\exp(te_i)$，所以 $\omega(S_i)$ 包含
$$
[w]H_i,\qquad H_i=p_i^{-1}e_i p_i,\quad |w|\le3.
$$
这里取一次项针对绕行参数，路径本身仍在完整挠子中。

**恢复字坐标。** 缩写 $[0\eta]=[e_0e_\eta]$ 等。映射 $(p_0,p_1)\mapsto p_1p_0^{-1}$ 满到 $P_{y_1,y_0}$。对 $\eta\in\mu_N\setminus\{1\}$，其拉回满足
$$
\boxed{\ [0\eta](p_1p_0^{-1})
 =[10\eta]H_1-[00\eta]H_0
    +[10]H_1\,[\eta0]H_0.\ }
\tag{8a}
$$
确实，$e_1$ 在字 $e_1e_0e_\eta$ 和 $e_1e_0$ 中只出现在首位，故对应两项为 $[0\eta]p_1$ 和 $[0]p_1$。又有 $[\eta0]H_0=[\eta]p_0^{-1}$，而
$$
[00\eta]H_0=[0\eta]p_0+[0]p_0^{-1}[\eta]p_0
             =-[0\eta]p_0^{-1},
$$
末式取自 $p_0^{-1}p_0=1$。代回即得乘积的三个切分项。只在这些字上使用 (8a)，无需从截断的共轭作用恢复整条路径。

因此 $W_q$ 的拉回落在 $S_0\otimes S_1$ 中，且为单射。事实上，再投到模 $S_0\otimes S_1$ 的商，(8a) 给出零映射，故由 $\omega$ 的忠实正合性可在动机中因子分解。于是 $W_q$ 是
$$
\left(\mathbb Q(0)\oplus\bigl(T^{\otimes 2}\otimes\mathbb Q(1)\bigr)\right)^{\otimes 2}
$$
的子商。这里仅用字系数检查包含，没有把单个字当成动机态射。

[DG] 的 Betti 与过滤 de Rham 实现及 [Z，引理 3.1] 的算术 $2$ 进实现保持上述动机态射及其像、核。因此 $W_q$ 上的比较与直线路径行均为 §2.2 中相应数据的限制。按 [M，§8.1] 取 Betti 上同调模挠后的格，在子空间取饱和交，再取商格。这些操作与 $2$ 进完备化相容。可将定义域扩大到包含 $i$ 和有限个表示数据的有限扩域，§5 对每个这样的扩域都适用。

<a id="nonsplit"></a>

## 4. 用扩张的调节子检验非分裂

令 $d(a)=2\Lambda(\pi a/N)$，$R=(d(ab))_{b,a\in I_N}$。先核对 $R$ 的可逆性。对 $(\mathbb Z/N)^\times$ 的任一奇特征 $\chi$，设其本原特征为 $\chi^*$，导子为 $f$。有
$$
\sum_{a\in(\mathbb Z/N)^\times}\chi(a)d(a)
=\frac{f}{iN}\,\tau(\chi^*)L(2,\overline{\chi^*})
  \prod_{\substack{p\mid N\\p\nmid f}}(1-p\chi^*(p))\ne0.
\tag{9}
$$
确实，奇性把左端变成 $\sum_a\chi(a)\operatorname{Li}_2(\zeta^a)/i$。对 $p\mid N,\ p\nmid f$ 作容斥，每个平方自由因子 $s$ 给出系数 $\mu(s)\chi^*(s)$。模 $N/s$ 的和按模 $f$ 分组，二重对数分布式给出因子 $fs/N$，剩下本原 Gauss 和与 $L$ 值的乘积。Gauss 和非零，Euler 乘积在 $2$ 绝对收敛且非零，额外各因子因 $|p\chi^*(p)|=p$ 也非零。详见[完整谱公式及证明](general-regulator-20261007/REPORT_READABLE_ZH.md#full-spectrum)。

奇特征限制到 $I_N$ 是一组复基。$R$ 把这样的基向量送到对应逆特征向量乘以 (9) 的一半，故 $R$ 可逆。下面直接在 §2 的扩张上计算调节子。

### 4.1 比较一对共轭嵌入

记 $\mathcal E_F=\operatorname{Ext}^1_{\mathrm{MT}(F)}(\mathbb Q(-2),\mathbb Q(0))$。对带标记的扩张 $E$ 和嵌入 $\sigma_b$，用 [DG，命题 2.10、§§2.11、2.13] 的规范同构，把 $c_b$ 的目标写为 $\omega(E)_{\mathbb C}$。取复共轭诱导的有理 Betti 同构 $J_b:E_{B,b}\to E_{B,-b}$，并将它**复线性**延拓。定义
$$
\Phi_b(E)=c_{-b}J_bc_b^{-1}\quad\text{作用于 }\omega(E)_{\mathbb C}.
$$
它对动机态射自然。它在 $\mathbb Q(0)$ 上为恒等，在 $\mathbb Q(-2)$ 上也为恒等，因为共轭在 $\mathbb Q(-1)$ 的 Betti 生成元上作用为 $-1$，且两端的 Tate 比较因子相同。于是对商的标准元在 $\omega(E)$ 中的任意提升 $t$ 有
$$
(\Phi_b(E)-1)t=2i\,r_b(E)\,1.
$$
右端与提升无关。在 $\omega$ 和 Betti 的有理基下有 $\overline{c_b}=c_{-b}J_b$，由此 $\overline{\Phi_b}=\Phi_b^{-1}$，而 $(\Phi_b-1)^2=0$，故 $r_b(E)$ 为实数。在 Baer 和中，先将两个扩张的直和沿商的对角线拉回，再沿常数项的加法推出，右端系数随之相加。故 $r_\infty=(r_b)_{b\in I_N}$ 是 $\mathcal E_F$ 上的有理线性映射。分裂时由自然性 $\Phi_b(E)=1$，从而 $r_\infty(E)=0$。

同一条直线在共轭下仍是该直线，故 $\gamma_{-b}J_b=\gamma_b$。对 $W_q$ 取 $t=f_q$，在上式两边施以 $\gamma_{-b}c_{-b}^{-1}$。由于 $f_q$ 来自 $\omega$ 中的有理字向量，两边用的正是 (6) 的同一个 $f_q$。因此
$$
\begin{aligned}
2i\,r_b(W_q)
 &=\gamma_b(c_b^{-1} f_q)-\gamma_{-b}(c_{-b}^{-1} f_q)\\
 &=4i(Rq)_b,\qquad
 \boxed{\ r_\infty(W_q)=2Rq.\ }
\end{aligned}
\tag{10}
$$
这已证明 $q\ne0$ 时 $[W_q]\ne0$。非零坐标 $b$ 可以依赖 $q$，指定坐标 $b=1$ 留给 §6。

分裂对象也可以有非零纯虚周期。例如在 $F$ 含 $i$ 时，把 Tate 向量乘以 $i$ 即可得到 $i(2\pi i)^2$。此时 $\Phi_b$ 仍为恒等。在两个嵌入中分别代入 $\sigma_b(i)$ 和 $\sigma_{-b}(i)$ 会改变 $\omega(E)_{\mathbb C}$ 中的输入，不能据此计算 $(\Phi_b-1)t$。

<a id="bloch"></a>

### 4.2 与有理 Bloch 类的对应

在 $B(F)_{\mathbb Q}$ 中取 $\beta_q=\sum_a q_a[\zeta^a]$。每个 $z\in\mu_N\setminus\{1\}$ 在 $F^\times\otimes\mathbb Q$ 中为零，故 $z\wedge(1-z)=0$ 在有理化后成立。取 Bloch–Wigner 归一化 $r_B([z])_b=D(\sigma_b z)$。由 [NY，§2]，$r_B$ 在有理 Bloch 群上单射，该群与 $K_3(F)\otimes\mathbb Q$ 都有维数 $r_2(F)=|I_N|$。由 [DG，§1.6、(2.1.3)]，$\mathcal E_F$ 也有这个维数。

先取单个字 $g_z=-x_{z^{-1}}$。由 (5)，$\langle1,g_z\rangle$ 同样给出一个扩张 $E(z)$，商标记由 $g_z$ 指定。§2.2 的积分是 $\operatorname{Li}_2(\sigma_b z)$，故按 §4.1 计算，
$$
r_b(E(z))=
\frac{\operatorname{Li}_2(\sigma_b z)-\operatorname{Li}_2(\sigma_{-b}z)}{2i}
=D(\sigma_b z).
$$
这里 $|z|=1$。于是 $[\zeta^a]$ 和 $[E(\zeta^a)]$ 在各自调节子下都有列矩阵 $R$。由 $R$ 可逆和上述维数，两组分别是有理基，$r_\infty$ 也单射，且两个调节子的**有理像**相同。这就确定了唯一满足 $r_\infty\Theta_N=r_B$ 的有理同构
$$
\Theta_N=r_\infty^{-1}r_B:B(F)_{\mathbb Q}\xrightarrow{\sim}\mathcal E_F,
\qquad \Theta_N([z])=[E(z)]\quad(z\in\mu_N\setminus\{1\}).
$$
由 $r_B$ 单射和 $D(z^{-1})=-D(z)$ 可知 $[z^{-1}]=-[z]$。又 $f_a=g_{\zeta^a}-g_{\zeta^{-a}}$，故由 (10) 和 $r_\infty$ 单射，
$$
\boxed{\ [W_q]=\Theta_N\!\left(\sum_a q_a([\zeta^a]-[\zeta^{-a}])\right)
                 =2\Theta_N(\beta_q).\ }
\tag{10a}
$$
系数 $2$ 来自反对称化。这个等式使用上面定义的 $\Theta_N$，没有核定其他文献中 Suslin 同构或 Chern 类映射的归一化常数。§5 对 $[W_q(2)]$ 本身作实现，不需要这种额外等同。

<a id="etale"></a>

## 5. 从动机非分裂到每个有限扩域上的 $2$ 进非分裂

将 (3) 张量 $\mathbb Q(2)$，得到
$$
0\longrightarrow\mathbb Q(2)\longrightarrow W_q(2)
\longrightarrow\mathbb Q(0)\longrightarrow0.
$$
扩张类属于 $\operatorname{Ext}^1_{\mathrm{MT}(F)}(\mathbb Q(0),\mathbb Q(2))=H^1_{\mathrm{mot}}(F,\mathbb Q(2))$。[DG，§1.6、(2.1.3)、§2.5] 给出此识别及从整数环局部化到数域的解释。这里只用权重二。对偶和 Tate 扭转均保持分裂与否。

**所需单射。** 在 [Z，引理 3.1] 的实现约定下，对数域 $F$ 有
$$
H^1_{\mathrm{mot}}(F,\mathbb Q(2))\otimes_{\mathbb Q}\mathbb Q_2
\hookrightarrow H^1_{\mathrm{cont}}(G_F,\mathbb Q_2(2)).
\tag{11}
$$
这里 $G_F=\operatorname{Gal}(\overline F/F)$。[Z，引理 4.1] 的原命题使用由普通多重 $\zeta$ 值生成的子范畴，不能把其中的对象直接认作 $W_q$。下面在 $F$ 上证明所需版本。

**有限生成。** 记 $C_F=H^1_{\mathrm{mot}}(F,\mathbb Z(2))$。用 [FS，定理 13.6，(13.6.1)] 的强收敛谱序列
$$
E_2^{p,s}=H^{p-s}_{\mathrm{mot}}(F,\mathbb Z(-s))
          =\mathrm{CH}^{-s}(F,-p-s)
\ \Longrightarrow\ K_{-p-s}(F).
$$
$C_F$ 位于 $(-1,-2)$。对 $r\ge2$，出微分落在 $p=r-1>0$，由高阶 Chow 群的维数限制消失。入微分的源为 $(-1-r,r-3)$，在 $r=2,3$ 时分别为 $H^{-2}(F,\mathbb Z(1))$ 和 $H^{-4}(F,\mathbb Z(0))$，由 $\mathbb Z(1)\simeq\mathbb G_m[-1]$ 及 $\mathbb Z(0)=\mathbb Z$ 都为零。$r\ge4$ 时余维为负。因此该项等于其 $E_\infty$ 项，是 $K_3(F)$ 的子商。Quillen 的局部化序列给出
$$
K_3(\mathcal O_F)\longrightarrow K_3(F)\longrightarrow
\bigoplus_{\mathfrak p} K_2(\kappa(\mathfrak p)).
$$
首群有限生成，末群为零，故 $C_F$ 有限生成。此处只核算了 $(-1,-2)$ 这一项，不需要控制所有扭转的入微分。

**逐层检测。** 系数正合列和 [V，定理 6.17(1)] 在次数 $1$、扭转 $2$、模数 $2^m$ 给出
$$
C_F/2^m C_F
\hookrightarrow H^1_{\mathrm{mot}}(F,\mathbb Z/2^m(2))
\xrightarrow{\ \sim\ } H^1(G_F,\mu_{2^m}^{\otimes2}).
\tag{12}
$$
在 [V] 中给 $\operatorname{Spec}F$ 添一个不交基点，取次数 $1\le 2$，再用特征零下的刚性和 Kummer 识别。[Z，引理 3.1 和附录 A 末节] 同时给出两项相容性。对 §3 的有限上链图表先比较再取总复形，随后通过 §3.3 的子商得到 $W_q$ 的算术表示。对整类 $c$ 则实现三角 $\mathbb Z(2)\to L_c\to\mathbb Z\xrightarrow{c}\mathbb Z(2)[1]$，得到其有理像的连续整余循环代表，模 $2^m$ 的类正是 (12) 的像。由于 $C_F\otimes\mathbb Q=H^1_{\mathrm{mot}}(F,\mathbb Q(2))$，可取 $c$ 使其有理像等于 $[W_q(2)]$ 的某个非零整数倍。因为两处是同一正合张量函子，后一构造实现的类就是前一表示扭转后的扩张类的相同倍数。

取 $C_F$ 中的 $c_1,\ldots,c_s$，使其像为有理基，记相应整余循环为 $z_j$。若 $\sum_j b_jz_j=\delta v$，其中 $b_j\in\mathbb Q_2$、$v\in\mathbb Q_2(2)$，同乘一个 $2$ 的幂把 $b_j,v$ 全部变为整的。约到每个 $2^m$，由 (12) 有 $\sum_j(b_j\bmod 2^m)c_j=0$ 于 $C_F/2^m C_F$。有限生成给出
$$
\varprojlim_m C_F/2^m C_F=C_F\otimes\mathbb Z_2.
$$
再反演 $2$ 可知所有 $b_j$ 都为零，证明 (11)。

**有限扩域。** 对任意有限扩域 $L/F$，限制后再余限制在 $H^1(G_F,\mathbb Q_2(2))$ 上等于乘 $[L:F]$，这在 $\mathbb Q_2$ 上可逆。故 §4 的非零类经 (11) 和限制后仍非零。扭转回来，$W_q$ 的 $2$ 进实现在每个 $L$ 上都不分裂。

<a id="conclusion"></a>

## 6. 回到指定嵌入

任取 $0\ne q\in\mathbb Q^{I_N}$。§§2–3 给出兼容表示的 $W_q$，§§4–5 验证其 $2$ 进非分裂。令 $e=\gamma_1|_{W_q}$。由 $e(1)=1$ 和 §1，$e$ 在每个有限扩域后的平移都张成对偶。取 $v=f_q$，它是非零代数 de Rham 向量。若 (1) 的左端为零，则 (6) 在 $b=1$ 处给出 $e(c_1^{-1}v)=0$。对 $e$ 清分母后应用 (2)，得到 $v=0$，矛盾。故 (1) 成立。$\square$

特别地，[十二分角](../../docs/N12_CURRENT_STATE.md)有 $I_{12}=\{1,5\}$。设两值为 $A,B$，则 $v_3=4(A-B)$、$v_8=6(A+B)$。此时 $R=2\left(\begin{smallmatrix}A&B\\B&A\end{smallmatrix}\right)$，$\det R=v_3v_8/6\ne0$。即使 $Aq_1+Bq_5=0$，非零 $q$ 也必有 $Bq_1+Aq_5\ne0$。后者足以检验扩张，前者的排除仍用 (2)。从 $(A,B)$ 到 $(v_3,v_8)$ 的有理变换行列式为 $48$，所以相同输入下 $v_8/v_3$ 无理。

<a id="stronger"></a>

## 7. 同一假设下的加强推论

本节不参与 (1) 的证明。用 (11) 的 $\mathbb Q_2$ 线性单射性和 (2) 对称幂上的情形，还可推出固定 $N$ 时
$$
\pi,\quad \bigl(\Lambda(\pi a/N)\bigr)_{a\in I_N}
\quad\text{在 }\overline{\mathbb Q}\text{ 上代数无关。}
\tag{13}
$$
这是本地推论，须与 §§1–6 分开审查。

令 $r=|I_N|$。由 (5) 取子动机 $W\subset A$，使 $\omega(W)=\langle 1,(f_a)_a\rangle_{\mathbb Q}$。式 (8a) 同时适用于所有 $a$，故 §3 的同一张量子商也给出 $W$ 的兼容表示。有
$$
0\longrightarrow\mathbb Q(0)\longrightarrow W
\longrightarrow\mathbb Q(-2)^r\longrightarrow0.
$$
选定 (4) 给出的商基。沿非零有理列 $q$ 拉回扩张，正好得到 $W_q$。由 (10)，各坐标扩张类的调节子列矩阵为 $2R$，故各坐标对应的扩张类在有理动机上同调中线性无关。由 (11) 和限制的单射性，在任意有限扩域 $L/F$ 上，这些类仍在 $\mathbb Q_2$ 上线性无关。

在 $2$ 进纤维上选取商基的任意提升。令 $\chi_2$ 为 $2$ 进圆分特征，$s=\chi_2^{-2}$，则
$$
\rho(g)=
\begin{pmatrix}1&u(g)\\0&s(g)I_r\end{pmatrix},
\qquad
u(gh)=u(h)+s(h)u(g)\quad(g,h\in G_L).
$$
在 $H=\ker(s|_{G_L})$ 上，行向量 $u$ 是加法同态。若 $u(H)$ 不张成 $\mathbb Q_2^r$，取其非零湮灭列 $b$。则 $U(gh)=U(g)$ 对所有 $h\in H$ 成立，其中 $U(g)=u(g)b$。故 $U$ 只依赖 $s(g)$。有限扩域 $L$ 不能包含全部 $2$ 幂次单位根，且圆分特征像在 $\mathbb Z_2^\times$ 中指数有限，故 $s(G_L)$ 无限。可取 $s(g_0)\ne1$，比较 $U(gg_0)$ 与 $U(g_0g)$ 得
$$
U(g)=\frac{U(g_0)}{s(g_0)-1}\,(s(g)-1).
$$
于是把常数坐标取为 $U(g_0)/(s(g_0)-1)$、商坐标取为 $b$ 就得到特征为 $s$ 的向量，分裂了沿 $b$ 的拉回，矛盾。因此 $u(H)$ 包含一组基的所有整数线性组合，在仿射 $r$ 维空间中 Zariski 稠密。

另加一条 Tate 线，置 $V=W\oplus\mathbb Q(-2)$，取行 $\lambda=\gamma_1\oplus\lambda_T$，其中 $\lambda_T$ 在标准 Betti 基上取 $1$。写其坐标为 $(1,w,1)$，则其轨道为
$$
(1,\ u(g)+s(g)w,\ s(g)).
$$
固定 $s(g)$，把 $g$ 换成 $gh$，$h\in H$，中间一块作稠密平移。末坐标又有无穷多值，故轨道在首坐标为 $1$ 的仿射超平面中 Zariski 稠密。这个论证适用于每个有限扩域。

对任意 $d\ge1$，$\lambda^{\otimes d}$ 限制到 $\operatorname{Sym}^d V$ 后的各平移张成整个对偶。否则有非零齐次 $d$ 次多项式在上述超平面上恒为零，但齐次 $d$ 次多项式令首坐标为 $1$ 后仍可唯一还原。有理对称化幂等元 $\frac{1}{d!}\sum_{\sigma\in\mathfrak S_d}\sigma$ 在三种实现中相容。即使 $2\mid d!$，也可先取有理像再与格取饱和交。因此可以对这个系统及清分母后的行使用 (2)。

令 $t_T$ 为所添 Tate 线的标准 de Rham 生成元。在 $1,(f_a)_a,t_T$ 这组基上，$\lambda c_V^{-1}$ 的坐标依次为
$$
1,\quad\bigl(4i\Lambda(\pi a/N)\bigr)_a,\quad (2\pi i)^2.
$$
若 (13) 不成立，把 $\pi$ 换成 $(2\pi i)^2$ 后数量不变，所生成域的超越次数也不变，故仍有非零多项式关系。再用 $4i$ 同时缩放各 $\Lambda$，相应改写多项式系数。用首坐标将所得关系齐次化到总次数 $d$。把每个单项式换成对应基向量的对称积，就得到一个非零的代数 de Rham 向量，但其逆比较后按该行求值为零，违反 (2)。这证明了条件推论 (13)。

<a id="sources"></a>

## 8. 依赖和审读范围

OpenAI 两篇的源码均署 2026-12-09，目录版次为 12 月 11 日，列入[12 月 12 日发布记录](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026)。下列链接固定发布提交，未据此认定已正式发表或经独立复核。

* **[M]** OpenAI，[Monodromy and algebraic relations among periods，推论 7.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3176-L3202)。核读[数域点条件](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2582-L2609)、[兼容表示及格](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3365-L3406)、推论 7.2 和定理 7.3 的陈述及局部论证。本文只用 7.2，未复审其依赖的比较估计和算术张量几何。
* **[Z]** OpenAI，[Algebraic independence of odd zeta values，§3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L446-L875)、[§4.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L929-L1058)、[附录 A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1240-L1488)。采用引理 3.1，包括有限图表比较和整扩张类的约化相容性。§3 和 §5 分别重做圆分穿孔与权二的适用性论证。没有从奇数 $\zeta$ 值的结论推出本题。
* **[DG]** Deligne–Goncharov，[Groupes fondamentaux motiviques de Tate mixte](https://arxiv.org/pdf/math/0302267v2)，arXiv v2，正式发表于 2005 年。核对[§§2.9–2.13 的有理分次和共轭](https://arxiv.org/pdf/math/0302267v2#page=19)、§§3–4 的路径模型和[局部单值态射](https://arxiv.org/pdf/math/0302267v2#page=44)，以及 [§5 的作用公式](https://arxiv.org/pdf/math/0302267v2#page=58)、[积分次序](https://arxiv.org/pdf/math/0302267v2#page=62)和[命题 6.6](https://arxiv.org/pdf/math/0302267v2#page=72)。本稿符号由积分直接确定。
* **[NY]** Neumann–Yang，[Rationality problems for K-theory and Chern–Simons invariants of hyperbolic 3-manifolds，§2，第 5 页](https://arxiv.org/pdf/math/9712225v1#page=5)，1995 年发表，1997-12-04 上传 arXiv v1。采用该文转述的 Bloch 群、$K_3$ 的有理维数和全调节子定理，另核对[第 9 页](https://arxiv.org/pdf/math/9712225v1#page=9)的圆分基陈述。(8a)、(10) 和 (10a) 是本稿计算。
* **[FS]** Friedlander–Suslin（2002），[定理 13.6，印刷页 834–835](https://www.numdam.org/item/ASENS_2002_4_35_6_773_0.pdf#page=62)。**[V]** Voevodsky（2011），[arXiv v2，定理 6.17(1)](https://arxiv.org/pdf/0805.4430v2#page=42)。另核对 Cisinski–Déglise（2016）[§7.1.7](https://arxiv.org/pdf/1305.5361v4#page=88) 和[定理 7.2.24](https://arxiv.org/pdf/1305.5361v4#page=98)。Quillen 三项经典结果沿用 [Z，§4.2 末段](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1045-L1057) 所引版本与定位，未重新审读原证明。

[OpenAI 的 Lean 范围说明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md#L24)未将一般周期关系的单值群定理列入 Comparator 陈述。本文没有把推论 7.2、引理 3.1 或圆分应用视为经过 Lean 核验的结果。文献日期和版本指纹见[文献索引](../../literature/README.md#cyclotomic-fixed-line)。
