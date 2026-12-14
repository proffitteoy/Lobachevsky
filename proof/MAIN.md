# 为什么完整调节子还不够 · Milnor 猜想的条件证明

**2026-12-14**　[问题与出处](../docs/problem.md) · [还需核验什么](BLOCKER.md) · [Lean 核验范围](../formalization/README.md) · [文献版本](#sources)

取 Lobachevsky 函数 $\Lambda(\theta)=-\int_0^\theta\log|2\sin u|\,du$。由周期性和奇性，每对互为相反数的本原剩余类只需选一个代表。对 $N\ge3$，令 $I_N=\{a\in\mathbb Z:0<a<N/2,\ (a,N)=1\}$。Milnor 猜想 B 要求对每个这样的 $N$ 都有

$$
\sum_{a\in I_N} q_a\Lambda(\pi a/N)=0,\quad q_a\in\mathbb Q
\quad\Longrightarrow\quad q=0.
\tag{1}
$$

## 先看十二分角

令 $A=\Lambda(\pi/12)$，$B=\Lambda(5\pi/12)$。要排除的是 $Aq_1+Bq_5=0$ 的非零有理解。把两个角都乘以 $5$，由于 $25\equiv1\pmod{12}$，两项恰好交换。把两行排在一起，按调节子的惯例乘以 $2$，得到

$$
R_{12}=2\begin{pmatrix} A&B\\ B&A\end{pmatrix},
\qquad
\det R_{12}=4(A-B)(A+B)>0 .
$$

确实，[倍角公式和正性](../notes/identities.md)给出 $2(A-B)=\Lambda(\pi/6)>0$ 和 $B>0$。不过，把实向量 $(B,-A)^{\mathsf t}$ 代入，第一行得零，第二行得 $2(B^2-A^2)\ne0$。由这个向量张成的实直线上，有没有非零有理点？行列式只告诉我们两行没有共同的非零解。

对一般的 $N$，把上述两行换成每对共轭嵌入中一个代表所对应的行，记

$$
R_N=\bigl(2\Lambda(\pi ab/N)\bigr)_{b,a\in I_N},\qquad
P_{q,b}=2i(R_Nq)_b.
$$

[§4](#nonsplit) 会证明 $R_N$ 可逆。于是每个非零 $q$ 都有某个 $P_{q,b}\ne0$。式 (1) 要求我们事先就能取 $b=1$。

**本文的条件结论。** 假设对每个非零有理列 $q$，[§3.4 的三种实现和整扩张类相容](#realization)，且同一批有限标记满足 [§6.3 的测量规则](#sizes)与 [§6.4 的比较 (D)](#transfer)。结合[所列经典结果](#sources)，下文推出 (1)，进而推出猜想 A。这些前提分别涉及 OpenAI 预印本 [Z] 引理 3.1、附录 A 和 [M] §5。上游论证及其在圆分路径上的适用性仍待独立核验。

<a id="test"></a>

## 1. 怎样记住第一行

固定 $0\ne q\in\mathbb Q^{I_N}$，令 $\zeta=\exp(2\pi i/N)$，$F=\mathbb Q(\zeta)$。在每个嵌入 $\sigma_b:\zeta\mapsto\zeta^b$ 下，都沿直线路径 $[0,1]$ 积分。我们要找到两个函数，一个沿任何路径都取值 $1$，另一个沿这条直线恰好取值 $P_{q,b}$。保留常数有什么用？常数上的值始终是 $1$。如果第一行在第二个函数上的值为零，第二个函数就张成这一行的整个核。

[§2](#words) 把这两个函数做成带标记的二维扩张 $V=W_q$，

$$
0\longrightarrow\mathbb Q(0)\xrightarrow{\ 1\ }V
\longrightarrow\mathbb Q(-2)\longrightarrow0
\tag{3}
$$

在 Betti 实现中，路径给出有理线性泛函 $\gamma_b$。在 de Rham 实现中，第二个函数给出向量 $f_q$。用比较同构 $c_b:V_{B,b}\otimes_{\mathbb Q}\mathbb C\to V_{\rm dR}\otimes_{F,\sigma_b}\mathbb C$ 将两者配对。取指定嵌入上的 $e=\gamma_1|_V$，则

$$
e(1)=1,\qquad F^2_{\rm Hdg}V_{\rm dR}=F f_q,\qquad e(c_1^{-1}f_q)=P_{q,1}.
$$

[§3](#geometry) 说明怎样让路径、微分形式和 $2$ 进表示来自同一组几何映射。[§§4–5](#nonsplit) 用全体 $P_{q,b}$ 证明这个扩张的 $2$ 进实现 $V_2$ 在每个有限扩域上仍不分裂。

通过 Betti–étale 比较把 $e$ 看成 $2$ 进对偶向量。在每个有限扩域上，它的 Galois 平移必张成 $V_2^\vee$。否则它们只张成一条直线，$\ker e$ 就是稳定直线。由于 $e(1)=1$，这个核与常数线互补，投影到 $\mathbb Q_2(-2)$ 给出同构，使扩张分裂。

但这里平移的是 $2$ 进对偶向量。并没有一个作用把复数等式 $P_{q,1}=0$ 传给其他嵌入。[§6](#conclusion) 在上述测量和比较前提下，只为这一个 $f_q$ 证明

$$
 V_2\ \text{非分裂}\quad\Longrightarrow\quad e(c_1^{-1}f_q)\ne0 .
 \tag{2a}
$$

办法是让一次平移改变有限格上的标记，始终固定原来的复嵌入。假如 $P_{q,1}=0$，同一批数据会给出一个下界 $p_0\ge 2\eta$ 和一个严格上界 $p_0<2\eta$。要独立补出后一个界，可直接读[式 (D)](#transfer) 和[充分条件 (E)](#distance)。

<a id="words"></a>

## 2. 在同一个路径空间中取两个坐标

先把角换成单位根。令 $z=\exp(2i\theta)$，则正弦级数给出 $\operatorname{Li}_2(z)-\operatorname{Li}_2(z^{-1})=4i\Lambda(\theta)$。二重对数可以写成两次积分，外层用 $dt/t$，内层用 $du/(u-\eta)$。所以我们寻找一个长度为二的字，再把 $\eta$ 和 $\eta^{-1}$ 对应的字相减。

令 $X=\mathbb P^1_F\setminus(\{0,\infty\}\cup\mu_N)$。记 $\mathcal P$ 为从 $0$ 处切向量 $+1$ 到 $1$ 处切向量 $-1$ 的幺幂路径挠子，记 $A=W_4\mathcal O(\mathcal P)$ 为路径函数的长度至多二的部分。

[DG，定理 4.4、§§5.1–5.9] 给出混合 Tate 动机及其分次纤维函子 $\omega$ 下的模型。$\omega(A)$ 的坐标是非交换字的系数，字母为 $e_0$ 和 $e_\eta$（$\eta\in\mu_N$）。用 $[w]p$ 表示级数 $p$ 中字 $w$ 的系数。在分次模型中定义

$$
\begin{aligned}
x_\eta(p)&=[e_0e_\eta]p, & f_a&=x_{\zeta^a}-x_{\zeta^{-a}},\\
f_q&=\sum_{a\in I_N}q_af_a, & L_q&=\langle 1,f_q\rangle_{\mathbb Q}\subset\omega(A).
\end{aligned}
\tag{4}
$$

字母的下标是标号，$q_a$ 才是系数。各对标号互不相交。自由李代数的包络代数是张量代数，字坐标在线性意义下构成基，故 $q\ne0$ 时 $f_q\ne0$。这是形式坐标的结论，尚未对路径取值。

### 2.1 为什么这两个坐标组成子动机

按 [DG，(5.11.4)–(5.11.5)、命题 6.6]，动机群幺幂部分的元素在路径上作用为

$$
\begin{aligned}
p&\longmapsto h\,\theta_h(p), & [e_0]h&=0,\\
\theta_h(e_0)&=e_0, &
\theta_h(e_\eta)&=([\eta]h)^{-1}e_\eta([\eta]h).
\end{aligned}
$$

这里 $[\eta]$ 固定 $e_0$ 并把 $e_\alpha$ 换成 $e_{\eta\alpha}$。条件 $[e_0]h=0$ 来自把路径投到 $\mathbb G_m$ 后得到的平凡挠子。具体地，起点切向量与终点在该投影中都对应 $1$。

设 $h_1$ 为 $h$ 的一次项。共轭对 $e_\eta$ 添加的二次项为 $e_\eta[\eta]h_1-([\eta]h_1)e_\eta$，不含 $e_0$。因此 $\theta_h$ 不改变任何 $e_0e_\eta$ 的系数。再左乘 $h$ 时唯一可能的交叉项 $[e_0]h\,[e_\eta]\theta_h(p)$ 也为零。于是

$$
x_\eta(h\,\theta_h(p))=x_\eta(h)+x_\eta(p).
\tag{5}
$$

因此作用只给 $f_q$ 加上一个与 $p$ 无关的常数，常数 $1$ 本身固定。对函数取逆作用仍保持 $L_q$。分次环面在二字坐标上按 $t^{-2}$ 作用，在常数上平凡。以上等式对任意 $\mathbb Q$ 代数上的点成立，故 $L_q$ 是动机群的子表示。

由 [DG，§§2.1、5.3，命题 2.2] 得到子动机 $W_q\subset A$，满足 $\omega(W_q)=L_q$。它的两个非零分次分别是 $\mathbb Q(0)$ 和 $\mathbb Q(-2)$，权重 $2$ 的分次为零。

**固定 (3) 的标记**，令常数 $1$ 对应子对象的标准元，令 $f_q$ 的像对应商对象的标准元。以下 $[W_q]$ 总指带这两个标记的扩张类。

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

对数从 $t=0$ 的零值连续延拓。展开积分后各项的绝对积分之和为 $\sum_{n\ge1}1/n^2$，故可以逐项积分。所有用到的 $\eta$ 都异于 $1$，内层积分在 $t=0$ 为 $O(t)$，无需另加端点正则化常数。由[归一化公式](../notes/identities.md)得到

$$
\begin{aligned}
\gamma_b(c_b^{-1} f_q)
 &=\sum_a q_a\bigl(\operatorname{Li}_2(\zeta^{ab})-\operatorname{Li}_2(\zeta^{-ab})\bigr)\\
 &=4i\sum_a q_a\Lambda(\pi ab/N)=P_{q,b}.
\end{aligned}
\tag{6}
$$

每个 $b$ 都重新计算相应路径积分。式 (6) 没有让数域自同构作用在超越数值上。

<a id="geometry"></a>

## 3. 如何验证二维判据的几何条件

积分的端点 $0,1$ 恰好都被从 $X$ 中挖掉了。切向量可以指定积分路径，但 [M] 要求从光滑簇的上同调和 Tate 线出发，借助有限直和、张量积和相容的子商给出表示。我们先换用普通端点，再从普通点走到穿孔附近，绕一圈后沿原路返回。绕行占了一个字母，所以要恢复二字系数，就得让普通路径保留到三字。

[Z，§3] 的普通路径命题只处理去掉 $\{0,1\}$ 或 $\{0\}$ 的仿射直线和有理端点。下面对有限个 $F$ 有理穿孔做同一构造。长度 $j=3$ 时，底空间有三个坐标，加上四个边界方程各自引入的一个自由度，最终只用一个光滑仿射七维簇的 $H^7$。

### 3.1 两个不同的普通端点

设 $Y=\mathbb A^1_F\setminus\Sigma$，其中 $\Sigma\subset F$ 有限，$o,r\in Y(F)$ 且 $o\ne r$。记 $T_j(o,r)$ 为从 $o$ 到 $r$ 长度至多 $j$ 的路径函数。$j=0$ 给出常数。对 $j\ge1$，在 $B=Y^j$ 上设

$$
t_0=o,\qquad t_{j+1}=r,\qquad
d_i=t_{i+1}-t_i\quad(0\le i\le j),\qquad D=\bigcup_{i=0}^j\{d_i=0\}.
$$

在 [§3.4 的相容性前提](#realization) 下，路径的长度截断可以写成相对上同调

$$
T_j(o,r)\simeq H^j(B,D).
\tag{7}
$$

这里每一条等式都表示路径上的两个相邻点重合，首尾也允许与端点重合。只要 $o\ne r$，这些等式就不可能同时成立。

<details>
<summary>核对式 (7) 的相对复形、符号和收缩同伦</summary>

* [DG，§§3.6–3.13、4.1–4.2] 的路径模型取 $Y^s$ 的上链，余面插入端点或重复相邻坐标，除去退化项并截到 $s\le j$。仿射直线的约化上链由留数给出 $\mathbb Q(-1)[-1]^{\oplus|\Sigma|}$。长度 $s$ 的张量项经总复形移位后集中在次数零，重数为 $|\Sigma|^s$。因而长度与权重 $2s$ 的截断相符。
* 用各分量的交来写相对复形。若恰好略去 $s+1$ 条等式，剩余等式把 $o,t_1,\ldots,t_j,r$ 分成两端固定、中央有 $s$ 个自由块的链，交即为 $Y^s$。全部等式的交为空。这一步只用到 $o\ne r$。相对复形移位 $[j]$ 后，按 [Z，命题 3.2 的证明] 取符号，把每列的副本相加，再投到正规化商，得到 [DG，命题 3.10] 的比较。记 $S\subset\{0,\ldots,j\}$ 是略去的等式指标集，$B'=S^c$。对这项乘 $(-1)^{\sum_{b\in B'}b+\binom{|B'|}{2}}$ 后，删去 $S$ 中第 $i$ 个指标的符号是 $(-1)^{s+i}$（从零起算），与正规化复形一致。
* 为检查拟同构，用 Dold–Kan 分解按正规化次数 $h$ 过滤。在第 $h$ 个分次，源的每一份正规化上链由非空 $S$ 和保序满射 $S\twoheadrightarrow\{0,\ldots,h\}$ 标记。若某次删项使标记不再满射，该项取零。取由标号 $h$ 的原像恰为 $\{j\}$ 的项组成的子复形。商复形上，若缺 $j$ 就在末尾添加标号为 $h$ 的 $j$，否则取零。删去末项的符号为正，其余删项成对抵消或落入所保留的子复形，故这是收缩同伦。当 $h=0$ 时子复形只剩 $\{j\}$。当 $h>0$ 时去掉 $j$ 并归纳，最终恰剩 $S=\{j-h,\ldots,j\}$ 上的一个正规化副本，比较在其上为恒等。这段正规化运算与穿孔数无关。
* 上述交、余面、退化都在 $F$ 上定义。各 $Y^s$ 在 $(\mathbb P^1)^s$ 中的边界为坐标正规交叉除子，坐标映射保持所用的对数形式。Betti 与过滤 de Rham 比较由同一图表得到。此处采用[有限系数上链的比较](#realization)，按 [Z，附录 A] 在取总复形之前保留各个映射，从而保留扩张数据。

</details>

### 3.2 把相交的边界移入光滑簇上同调

$D$ 一般不光滑，不能直接作为 [M] 允许的光滑除子。置 $b=j+1$，在 $B\times\mathbb A^{2b}$ 上取

$$
Z=\{u_iv_i=d_i\ (0\le i\le j)\},\qquad
\epsilon=\prod_i(1-s_i^*),
$$

其中 $s_i$ 把 $(u_i,v_i)$ 换成 $(1,d_i)$，保留其余坐标。任一相交的等式子集对应若干条链，各链至多有一个固定端点，故这些 $d_i$ 的微分线性无关。雅可比判据给出 $Z$ 光滑。各 $s_i$ 是交换的幂等映射。

<details>
<summary>为什么取幂等元的像以后可以限制到所有 uᵢ 非零的开集</summary>

记 $Z_D$ 为 $D$ 的逆像，$Z^\circ$ 为各 $u_i\ne0$ 的开集。按 [Z，引理 3.3]，在 $\epsilon$ 像上有

$$
H^*(Z)\ \longleftarrow\ H^*(Z,Z_D)
\longrightarrow\ H^*(Z^\circ,Z^\circ\cap Z_D)
$$

两箭头均为同构。左边用 $Z_D$ 的闭覆盖。在任意非空交上至少有一个因子 $u_iv_i=0$，可缩到 $(1,0)$，故 $1-s_i^*$ 杀掉该交的上同调。右边在 $D$ 外相同。在 $D$ 上取以各消失的 $d_i$ 为部分坐标的小多圆盘，同时把对应的 $(u_i,v_i,d_i)$ 缩成 $(a u_i,a v_i,a^2d_i)$，$a$ 从 $1$ 降到 $0$。其余因子固定 $u_i$，重算 $v_i$。在开集上则固定全部 $u_i$ 并同样缩底坐标。这使两边相对上链的导出直像在 $D$ 上的茎都无上同调。

</details>

在开集 $Z^\circ=B\times\mathbb G_m^b$ 上，$\epsilon$ 恰好选出每个环面因子的 $H^1$，故

$$
H^j(B,D)(-b)\simeq\epsilon H^{j+b}(Z).
\tag{8}
$$

同伦只用来检验 Betti 同构。两箭头、幂等元和外积本身来自代数映射及上同调函子性，三种实现的相容性依赖 §3.4。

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

<a id="realization"></a>

### 3.4 三种实现必须保留同一个扩张

要把 (8a) 用到算术表示上，需同时识别三件事。路径行仍是 §2.2 的 $\gamma_b$，常数和商的标记仍是 $1,f_q$，而 [§5](#etale) 逐层检测的整类有理化后，正好给出这个几何表示的扭转扩张类的同一个非零整数倍。逐个分次比较维数会遗漏第三件事。

这里借用 [Z，引理 3.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L579-L595) 及附录 A 的函子比较。下列四步列明圆分情形要核验的内容，尤其是从光滑簇延伸到动机态射时的自然性。这部分仍作为外部前提。

<details>
<summary>从有限系数上链到同一个有理扩张类的四步比较</summary>

**有限图表。** 取 $Y=X$，端点 $1/2,2$，长度至多三。输入为 $Y^s$（$0\le s\le3$）、余面和退化、相对复形中各交及其限制、光滑化的代数映射、外积和幂等元。相交的边界用闭覆盖及相对上链处理。式 (7)–(8a) 将结果接到 $T=(\epsilon H^7(Z))(4)$、普通环路、局部绕行和 $W_q$。最后几步还要比较动机态射。

1. **先在上链层比较。** 写 $R_m=\mathbb Z/2^m$。按 [Z，附录 A 的有限系数构造](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1249-L1321)，用 étale 刚性将 $\mathbb Z(1)$ 的像由 Kummer 序列识别为 $\mu_{2^m}$。若 $S/F$ 光滑，$A_S=\rho^*(M(S)^\vee)$ 是刚性等价的逆函子送出的上链。对每个有限 étale $U/F$ 测试得到

   $$
   R\Gamma(U,A_S)
   \simeq R\operatorname{Hom}(M(U\times_F S),\mathbf1)
   \simeq R\Gamma_{\rm et}(S_U,R_m).
   $$

   前者用可对偶性，后者用常层的同伦不变性和添、忘转移的伴随。需要这些拟同构在 $U,S$ 和系数约化上相干自然，且保持外积。于是得到带 $G_F$ 作用的上链图表，先取正规化直和因子，再取有限总复形，保留不同字长之间的扩张。

2. **过渡到 $2$ 进系数。** 按 [Z 的完美复形论证](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1323-L1390)，光滑射影对偶、特征零的紧化消解及逐个去掉边界的 Gysin 三角给出所需可对偶性。忘掉作用后，各层完美复形取模 $2$ 微分为零的极小自由模型。相容约化间的拟同构模 $2$ 逐次同构，由 Nakayama 引理在本层也逐次同构。逆极限仍是有界有限自由模型，导出约化回到各层。有限上同调群满足 Mittag–Leffler 条件，极限作用连续。反演 $2$ 后，Tate 对象集中在次数零，扩张也如此，故在混合 Tate 心上得到正合张量实现。

3. **保留标记与子商。** [SGA 4 的 Artin 比较在此处的用法](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1392-L1412)给出有限系数奇异上链，正向环路经 $z\mapsto z^{2^m}$ 提升的终点为 $\exp(2\pi i/2^m)$，二次张量固定扭转 $2$ 的基。Betti 与过滤 de Rham 比较沿用 [DG]。对 §3.3 的动机态射，还需 [Z 的自然性延拓](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1414-L1468)。把光滑簇范畴 $\mathcal S$ 有理线性化，用可表右模写有界复形 $P^\bullet$，对偶到链后用 $P^\bullet\otimes^{\mathbf L}_{\mathbb Q[\mathcal S]}C_*$ 计算。Yoneda 引理给出对映射有理线性组合的自然性。再经局部化、直和因子、Tate 逆和有理正部分，才可将比较用于合成、局部单值、取像与商，得到同一个带 $1,f_q$ 标记的 $V$。这一步的延拓与 [DG] 路径比较的一致性须独立核验。

4. **比较同一有理类。** 取 $c\in H^1_{\rm mot}(F,\mathbb Z(2))$，其有理像为 $d[V(2)]$，$0\ne d\in\mathbb Z$。对三角 $\mathbb Z(2)\to L_c\to\mathbb Z\xrightarrow c\mathbb Z(2)[1]$ 应用同一实现。按 [Z 的整类约化](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1470-L1488)，每层从 $L_{c,m}$ 取 $1$ 的提升 $v_m$，因核上的约化满射可逐层修正使其相容。于是 $(\sigma v_m-v_m)_m$ 给出连续余循环，它模 $2^m$ 的类为[式 (12)](#etale) 中 $c$ 的像，反演 $2$ 后为 $d[V_2(2)]$。这里比较的是有理类的倍数，未假定路径格等于所取的整扩张格。

</details>

**用于 §6 的格。** 按 [M，§8.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3365-L3406)，先取 Betti 上同调模挠格，子空间取饱和交，商取自由商格。短正合列的商无挠，故在 $2$ 进完备化及模 $2^j$ 后仍正合。不能先模 $2^j$ 再对任意矩阵取核或像。必要时扩大一次固定数域以稳定格。[§5](#etale) 的非分裂性对该有限扩域仍成立。

<a id="nonsplit"></a>

## 4. 用扩张的调节子检验非分裂

若扩张分裂，两个 Tate 分次就可以分开比较。在这两个分次上，复共轭的作用都是 $+1$。因此在相同的有理标记下，比较一对共轭嵌入应当看不到差别。我们将用 (6) 说明，至少有一对嵌入给出非零的差。

令 $d(a)=2\Lambda(\pi a/N)$，$R_N=(d(ab))_{b,a\in I_N}$。先核对 $R_N$ 的可逆性。对 $(\mathbb Z/N)^\times$ 的任一奇特征 $\chi$，设其本原特征为 $\chi^*$，导子为 $f$。有

$$
\sum_{a\in(\mathbb Z/N)^\times}\chi(a)d(a)
=\frac{f}{iN}\,\tau(\chi^*)L(2,\overline{\chi^*})
  \prod_{\substack{p\mid N\\p\nmid f}}(1-p\chi^*(p))\ne0.
\tag{9}
$$

<details>
<summary>非本原奇特征在式 (9) 中多出哪些因子</summary>

确实，奇性把左端变成 $\sum_a\chi(a)\operatorname{Li}_2(\zeta^a)/i$。对 $p\mid N,\ p\nmid f$ 作容斥，每个平方自由因子 $s$ 给出系数 $\mu(s)\chi^*(s)$。模 $N/s$ 的和按模 $f$ 分组，二重对数分布式给出因子 $fs/N$，剩下本原 Gauss 和与 $L$ 值的乘积。Gauss 和非零，Euler 乘积在 $2$ 绝对收敛且非零，额外各因子因 $|p\chi^*(p)|=p$ 也非零。详见[完整谱公式及证明](../research/routes/general-regulator-20261007/REPORT_READABLE_ZH.md#full-spectrum)。

</details>

奇特征限制到 $I_N$ 是一组复基。$R_N$ 把这样的基向量送到对应逆特征向量乘以 (9) 的一半，故 $R_N$ 可逆。下面直接在 §2 的扩张上计算调节子。

### 4.1 为什么必须固定商上的有理生成元

记 $\mathcal E_F=\operatorname{Ext}^1_{\mathrm{MT}(F)}(\mathbb Q(-2),\mathbb Q(0))$。对带标记的扩张 $E$ 和嵌入 $\sigma_b$，用 [DG，命题 2.10、§§2.11、2.13] 的规范同构，把 $c_b$ 的目标写为 $\omega(E)_{\mathbb C}$。取复共轭诱导的有理 Betti 同构 $J_b:E_{B,b}\to E_{B,-b}$，并将它**复线性**延拓。定义

$$
\Phi_b(E)=c_{-b}J_bc_b^{-1}\quad\text{作用于 }\omega(E)_{\mathbb C}.
$$

它对动机态射自然。它在 $\mathbb Q(0)$ 上为恒等，在 $\mathbb Q(-2)$ 上也为恒等，因为共轭在 $\mathbb Q(-1)$ 的 Betti 生成元上作用为 $-1$，且两端的 Tate 比较因子相同。于是对商的标准元在 $\omega(E)$ 中的任意提升 $t$ 有

$$
(\Phi_b(E)-1)t=2i\,r_b(E)\,1.
$$

右端与提升无关。在 $\omega$ 和 Betti 的有理基下有 $\overline{c_b}=c_{-b}J_b$，由此 $\overline{\Phi_b}=\Phi_b^{-1}$，而 $(\Phi_b-1)^2=0$，故 $r_b(E)$ 为实数。

在 Baer 和中，先将两个扩张的直和沿商的对角线拉回，再沿常数项的加法推出，右端系数随之相加。故 $r_\infty=(r_b)_{b\in I_N}$ 是 $\mathcal E_F$ 上的有理线性映射。分裂时由自然性 $\Phi_b(E)=1$，从而 $r_\infty(E)=0$。

同一条直线在共轭下仍是该直线，故 $\gamma_{-b}J_b=\gamma_b$。对 $W_q$ 取 $t=f_q$，在上式两边施以 $\gamma_{-b}c_{-b}^{-1}$。由于 $f_q$ 来自 $\omega$ 中的有理字向量，两边用的正是 (6) 的同一个 $f_q$。因此

$$
\begin{aligned}
2i\,r_b(W_q)
 &=\gamma_b(c_b^{-1} f_q)-\gamma_{-b}(c_{-b}^{-1} f_q)\\
 &=4i(R_Nq)_b,\qquad
 \boxed{\ r_\infty(W_q)=2R_Nq.\ }
\end{aligned}
\tag{10}
$$

由于 $R_N$ 可逆，$q\ne0$ 时至少一个差非零。故 $[W_q]\ne0$。非零坐标 $b$ 可以依赖 $q$，指定坐标 $b=1$ 留给 §6。

分裂对象也可以有非零纯虚周期。例如在 $F$ 含 $i$ 时，把 Tate 向量乘以 $i$ 即可得到 $i(2\pi i)^2$。此时 $\Phi_b$ 仍为恒等。在两个嵌入中分别代入 $\sigma_b(i)$ 和 $\sigma_{-b}(i)$ 会改变 $\omega(E)_{\mathbb C}$ 中的输入，不能据此计算 $(\Phi_b-1)t$。

<a id="etale"></a>

## 5. 从动机非分裂到每个有限扩域上的 $2$ 进非分裂

接下来要在有限格上改变标记。若 $2$ 进实现把刚才的非零扩张送成了分裂扩张，就没有理由能找到所需的平移。为检测这个类，我们先作一次 Tate 扭转，把商变成常数线。这样每次只需追踪商中 $1$ 的一个提升。

将 (3) 张量 $\mathbb Q(2)$，得到

$$
0\longrightarrow\mathbb Q(2)\longrightarrow W_q(2)
\longrightarrow\mathbb Q(0)\longrightarrow0.
$$

扩张类属于 $\operatorname{Ext}^1_{\mathrm{MT}(F)}(\mathbb Q(0),\mathbb Q(2))=H^1_{\mathrm{mot}}(F,\mathbb Q(2))$。[DG，§1.6、(2.1.3)、§2.5] 给出此识别及从整数环局部化到数域的解释。这里只用权重二。对偶和 Tate 扭转均保持分裂与否。

**所需单射。** 在 [§3.4 的实现相容性前提](#realization)下，对数域 $F$ 有

$$
H^1_{\mathrm{mot}}(F,\mathbb Q(2))\otimes_{\mathbb Q}\mathbb Q_2
\hookrightarrow H^1_{\mathrm{cont}}(G_F,\mathbb Q_2(2)).
\tag{11}
$$

这里 $G_F=\operatorname{Gal}(\overline F/F)$。[Z，引理 4.1] 的原命题使用由普通多重 $\zeta$ 值生成的子范畴，不能把其中的对象直接认作 $W_q$。下面在 $F$ 上证明所需版本。

令 $C_F=H^1_{\mathrm{mot}}(F,\mathbb Z(2))$。它是有限生成阿贝尔群。因此可以用全部模 $2^m$ 的像检测其自由部分，最后再反演 $2$。

<details>
<summary>为什么权二的整群有限生成</summary>

用 [FS，定理 13.6，(13.6.1)] 的强收敛谱序列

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

</details>

**逐层检测。** 系数正合列和 [V，定理 6.17(1)] 在次数 $1$、扭转 $2$、模数 $2^m$ 给出

$$
C_F/2^m C_F
\hookrightarrow H^1_{\mathrm{mot}}(F,\mathbb Z/2^m(2))
\xrightarrow{\ \sim\ } H^1(G_F,\mu_{2^m}^{\otimes2}).
\tag{12}
$$

在 [V] 中给 $\operatorname{Spec}F$ 添一个不交基点，取次数 $1\le 2$，再用特征零下的刚性和 Kummer 识别。

由 $C_F\otimes\mathbb Q=H^1_{\mathrm{mot}}(F,\mathbb Q(2))$，可取整类 $c$ 使其有理像为 $[W_q(2)]$ 的非零整数倍。[§3.4 比较的第 4 步](#realization)给出连续整余循环，其模 $2^m$ 的类正是 (12) 中 $c$ 的像。此处用 [Z] 的关键是核对该余循环有理化后确为 §3 几何表示扭转后扩张类的相同倍数。

取 $C_F$ 中的 $c_1,\ldots,c_s$，使其像为有理基，记相应整余循环为 $z_j$。若 $\sum_j b_jz_j=\delta v$，其中 $b_j\in\mathbb Q_2$、$v\in\mathbb Q_2(2)$，同乘一个 $2$ 的幂把 $b_j,v$ 全部变为整的。约到每个 $2^m$，由 (12) 有 $\sum_j(b_j\bmod 2^m)c_j=0$ 于 $C_F/2^m C_F$。有限生成给出

$$
\varprojlim_m C_F/2^m C_F=C_F\otimes\mathbb Z_2.
$$

再反演 $2$ 可知所有 $b_j$ 都为零，证明 (11)。

**有限扩域。** 对任意有限扩域 $L/F$，限制后再余限制在 $H^1(G_F,\mathbb Q_2(2))$ 上等于乘 $[L:F]$，这在 $\mathbb Q_2$ 上可逆。故 §4 的非零类经 (11) 和限制后仍非零。扭转回来，$W_q$ 的 $2$ 进实现在每个 $L$ 上都不分裂。

<a id="conclusion"></a>

## 6. 固定复嵌入，只改变有限标记

现在只看 $\zeta\mapsto\exp(2\pi i/N)$。令 $V=W_q$，$f=f_q$，$e=\gamma_1|_V$。反设

$$
P=e(c_1^{-1}f)=0 .
$$

下文的 $a,b$ 改指两条行向量，分别是原行 $a$ 和它的一次 $2$ 进平移 $b$。反设迫使原行在某些二进制位上测得零，两个行向量线性无关又迫使平移行在这些位上测得一个正数。最后，把平移行换到另一组标记下，它恰好变回原行。**映射变回原行时，测得的数能改变多少？** 这正是 (D) 要回答的问题。

<a id="flags"></a>

### 6.1 为什么要再给同一条直线一个指标

令 $D=c_1^{-1}(\mathbb C f)$。由[§2.1](#words)和 (3)，权分次为 $0,4$，Hodge 过滤 $G$ 满足 $G^0=V_{B,\mathbb C}$、$G^1=G^2=D$、$G^3=0$。另在 de Rham 侧指定

$$
\mathcal F^0=V_{\rm dR},\qquad
\mathcal F^1=\mathcal F^2=\mathcal F^3=F f,\qquad \mathcal F^4=0 .
\tag{A}
$$

以下用 $\mathcal F$ 也表示拉回 Betti 侧后的过滤。数域点上 $\Omega^1=0$，故横截条件自动成立。两套过滤共用正步直线，原 Hodge 指标保持为 $2$。若 $P=0$，则 $D=\ker(e_{\mathbb C})$。这时清分母所得整行 $a=L e$ 同时保持两套过滤，从 $V$ 映到权零、两个指标均为零的常数线。它也保持权过滤，矩阵固定。这里只需要带过滤的格映射，未断言 $a$ 是动机态射或 Galois 等变。

若辅助过滤也停在 $2$，§6.3 的总量正好等于非负位所能容纳的上界。把它提高到 $3$，就多出 $2\eta>0$。由于正步仍是同一条线，这个改动不影响 $a$ 消去正步的事实。

<a id="marking"></a>

### 6.2 两组标记如何把平移行送回原行

先按照 [M，数域点的条件](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2582-L2631)固定包含 $F,i$ 及表示和 (A) 所需数据的数域 $E$，包括比较定理要求的有限扩域。取[饱和格](#realization) $\Lambda_B$，使 $\Lambda_B\otimes\mathbb Z_2$ 稳定，再固定 $L\in\mathbb Z_{>0}$ 使 $a$ 整。深度和下述平移都在这之后选。

经 Betti–étale 比较，在以常数 $1$ 开头的有理基下写 $e=(1,w)$，$G_E$ 在 $V_2$ 上的作用写成

$$
\rho(g)=\begin{pmatrix}1&u(g)\\0&s(g)\end{pmatrix}.
$$

§5 保证扩张在 $E$ 上仍不分裂。于是存在 $g\in G_E$ 使 $s(g)=1$、$u(g)\ne0$。否则 $u$ 在 $\ker s$ 上为零，便通过交换群 $s(G_E)$ 分解。比较 $gt$ 与 $tg$ 得 $u(g)(s(t)-1)=u(t)(s(g)-1)$。若有 $s(t)\ne1$，取 $c=u(t)/(s(t)-1)$，则 $u(g)=c(s(g)-1)$，直线 $\mathbb Q_2(c,1)^{\mathsf t}$ 给出稳定补空间。若 $s$ 恒为 $1$，则 $u$ 恒为零，也分裂。

取这样的 $g$，简写 $b=a\circ g$。除以 $L$ 后两行分别为 $(1,w)$ 和 $(1,w+u(g))$，所以线性无关。这里 $b$ 只需在 $2$ 进格上取整值。[Lean 中的同一步](../formalization/Lobachevsky/Orbit.lean)先在 $G_F$ 取纯平移，再取落入指定有限指数子群的正次幂。

在格上选定模 $2^m$ 的基作为标记。固定 $E$ 的复嵌入，把它延拓到标记的定义域，取两组延拓，使标记分别对应 $1$ 和 $g$。两组在 $E$ 上完全相同。我们将按连续的二进制位分段，以下 $R$ 表示位段范围的半宽，矩阵仍记为 $R_N$。

具体地，位 $d$ 的位置是 $d\log 2/r$，其中 $r=\log k$，$k\to\infty$。取充分大的固定 $R$，把 $[-R,0)$ 等分成固定的 $n>16R$ 段，称为负位段。对任意一段 $J$，记该段位数为 $j$。选取随 $k$ 增长的标记深度 $m=\lfloor(\log_2 k)/16\rfloor$，使充分大时每段都有 $j\le m$。

<details>
<summary>标记需要多深，两组延拓各占多少</summary>

$$
\alpha=\tfrac12,\quad \beta_-=\tfrac45,\quad \beta_+=\tfrac9{10},
\qquad m=\left\lfloor\frac{\log_2 k}{16}\right\rfloor,\qquad r=\log k.
$$

标记的定义域 $E_k/E$ 的次数由 $\lvert\mathrm{GL}_2(\mathbb Z/2^m)\rvert\le 2^{4m}$ 控制。再扩域时保留每个嵌入的全部延拓。最小占比 $\delta\ge 2^{-4m}/[E:\mathbb Q]$，故 $\delta k^\alpha\ge k^{1/4}/[E:\mathbb Q]$。点的高度 $h$ 固定，充分大时 $1+h+\log k\le\delta k^\alpha$，且 $\max(7/10,(1+\alpha)/2)<\beta_-<\beta_+<1$。

共用端点一致取整。每段 $J$ 的位数 $j=(R/n)\log_2 k+O(1)$，故充分大时 $j\le m$。

</details>

在每个负位段上记

$$
 A_J=(\Lambda_B/2^j\Lambda_B)^{\oplus2},\qquad
 B_J=(\mathbb Z/2^j)^{\oplus2}.
$$

映射 $a_J,b_J:A_J\to B_J$ 在两份实坐标上分别使用 $a,b$ 的模 $2^j$ 约化。目标的算术作用平凡。由[标记的运输规则](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3066-L3093)，从第 0 组到第 1 组，源上作用为 $g\bmod 2^j$，于是

$$
 b_J\circ g_J^{-1}=a_J .
 \tag{B}
$$

式 (B) 只识别两组有限群上的映射。两组的复纤维、路径和 $P$ 始终相同。没有给 $b$ 赋予复周期，也没有把 $P=0$ 共轭到另一个圆分嵌入。

<a id="sizes"></a>

### 6.3 为什么平移行在负位段上必须测出正数

**这里开始借用 [M] §5 的状态构造和运算。** 每段上的有限群同时带有由两套过滤决定的状态。用 $s(X)$ 表示状态的大小。给定行映射 $l$，写 $l_!X$ 为它的像所带的状态。它的大小可以是零，即使底下的群有许多元素。以下用到大小的可加性、上下界、保过滤映射的性质，以及取像时的损失界。

<details>
<summary>有限群上如何定义大小、保序关系和行像</summary>

**所用的状态运算。** 依 [M，§5.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L1950-L2033)，有限群 $A$ 的标签属于 $A^\vee=\operatorname{Hom}(A,\mathbb Q/\mathbb Z)$。在固定非主超滤下，态 $X$ 的大小为

$$
 s(X)=\lim_k\frac{\ell(X_k)-\tfrac14\log |A|}{r/2}.
$$

$\ell$ 是沿基准测地线投影的长度坐标，基准态 $c_u$ 的长度为 $u\log |A|$。下界态 $\mathrm{cold}=c_{1/4}$ 大小为零，上界态 $\mathrm{hot}=c_{3/4}$ 大小为 $\lim_k\log|A|/r$。一般态的大小由过滤决定，不能只数群的元素。我们用到下列[分次与映射规则](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2035-L2143)。

* 乘积上大小相加，沿子群和商分次时大小之和也保持不变。低位在标签上对应商，在原群上对应子群。分次后的态记为 $X_J$。
* 对 $l:A\to B$，若标签剪切 $(\xi,\upsilon)\mapsto(\xi-l^{\mathsf t}\upsilon,\upsilon)$ 对 $X\otimes Y$ 的位移除以 $\sqrt r/2$ 后趋于零，称 $l:X\to Y$ 为箭头。恒等箭头定义序，大小保序。
* $l_!X$ 是 $X\otimes\mathrm{cold}_B$ 沿满射 $[l,1]:A\oplus B\to B$ 的商态。商的泛性质给出 $l_!X\le Y\iff l:X\to Y$。把两个行映射叠成一个矩阵时，到乘积的箭头逐分量检验。

</details>

在第 $i$ 组取 [M，Flag states](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2314-L2353) 给出的 $X_i=L(V,\mathcal F;G)$。记 $X_{i,J}$ 为其负位分段，$U$ 为第 0 组 $[0,R)$ 部分的大小。对每段置

$$
 x_J=s(X_{0,J}),\qquad A_J'=s((a_J)_!X_{0,J}),\qquad
 M_J=s((b_J)_!X_{0,J}),\qquad C_J=s((a_J)_!X_{1,J}).
$$

第 0 组中的原行和平移行分别给出 $A'_J,M_J$。第 1 组只测原行，给出 $C_J$。我们最终要比较的两个数是

$$
p_0=\sum_J M_J,\qquad p_1=\sum_J C_J.
$$

**总量。** 令 $h(H)=\sum_p p\dim\operatorname{gr}^p_H$。按 [M，构造与大小](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L5503-L5566)，权 $d$ 的基向量缩放约 $k^{-d/2}$，两份实坐标的零指标基准贡献 $2R-d$。每个过滤及其共轭各贡献一次，两个过滤的系数分别是 $\eta$ 与 $1-\eta$。本题 $\sum d=4$、$h(\mathcal F)=3$、$h(G)=2$，所以第 0 组给出

$$
 \sum_J x_J+U=4R-4+2\eta\cdot3+2(1-\eta)\cdot2=4R+2\eta.
$$

非负位段有四份实坐标，每份至多贡献 $R$，故 $U\le4R$。这里仅需本次网格 $\eta>0$，无需知道统一常数，也无需两组的 $\eta$ 相同。[M 的正性论证](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L5297-L5337)用两步增量 $2\eta$ 控制剪切位移的平方，正下界仍依赖其所引 [Adelic comparison](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L10148-L10153) 的命题 F.15。若 (A) 只取到 $2$，总量恰为 $4R$，这一论证没有严格余量。

**原行。** 若 $P=0$，§6.1 的 $a$ 满足 [M 的映射条件](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L5568-L5581)，在每段均给出到常数线状态的箭头。权零、指标均零的常数线在位置 $0$ 以下全为下界态。因此两组都有 $A_J'=C_J=0$。这里没有对 $M_J$ 作任何消失假设。

**联合核。** 在格基中将 $a,b$ 叠成矩阵 $T$。设其 $\mathbb Z_2$ 初等因子为 $2^{v_1},2^{v_2}$。每段上两份实坐标的联合核满足

$$
 |\ker T_J|=2^{2\sum_{\nu=1}^2\min(j,v_\nu)}
 \le 2^{2\operatorname{ord}_2(\det T)}.
$$

右端固定。按 [M 的大小损失界](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2145-L2189)，$s(X_{0,J})-s((T_J)_!X_{0,J})$ 介于零和 $\lim_k\log|\ker T_J|/r=0$ 之间。所以叠放两行不损失大小。向两个行像的乘积映射，按保序性得到 $x_J\le A_J'+M_J$。

<details>
<summary>联合核有界为何足够</summary>

对单射 $l$，$[l,1]$ 的核向第二因子投影仍为单射，该因子处于下界态，故核的大小为零。对满射，损失是核分次的大小，至多为其上界态的大小。一般映射经其像分解。再把 $T_J$ 看作到两个行像之积的箭头，得 $x_J\le A_J'+M_J$。

</details>

现在从总量中减去 $U$，至少还剩 $2\eta$。原行的贡献全为零，这些大小只能由平移行承担。因此反设 $P=0$ 蕴含

$$
 \boxed{\quad 0<2\eta\le \sum_J x_J\le\sum_J M_J=p_0,\qquad
                   p_1=\sum_J C_J=0.\quad}
 \tag{C}
$$

这一步分别在每一组内计算，还没有比较两组的大小。

<a id="transfer"></a>

### 6.4 两组之间只需要一个严格不等式

(B) 告诉我们如何把行从第 0 组送到第 1 组。它只比较了有限群上的映射。两组过滤产生的状态也参与测量，所以 (B) 本身不能比较 $p_0$ 和 $p_1$。

**待独立证明的比较。** 对 §6.2 预先指定的两组标记和下述一个商，能同时选取两组的嵌入、允许的局部泛函和网格，以及共同的 $\beta\to\beta_*\in(\beta_-,\beta_+)$，使 §6.3 的规则成立，且

$$
 \boxed{\qquad p_1=0\quad\Longrightarrow\quad p_0<2\eta .\qquad}
 \tag{D}
$$

右端使用第 0 组总量公式中的 $\eta$。这里 $\beta_-=4/5,\ \beta_+=9/10$。网格确定后选 $\beta_*$ 避开两个网格的例外集，取趋于它的共同指数序列 $\beta$，由 $S=k^\beta$ 指定变形尺度。所有段共用这些选择。特别是不能先选出使 (C) 成立的数据，再换一批数据验证 (D)。

**怎样应用 [M] 的比较定理。** 对 $i=0,1$ 分别取 $l_{0,J}=b_J,\ l_{1,J}=a_J$。只指定第 0 组的指令，在第 1 组按 (B) 运输。所用的乘积态和商映射为

$$
 Z_i=\bigotimes_J(X_{i,J}\otimes\mathrm{cold}_{B_J}),\quad
 Q_i=\bigoplus_J[l_{i,J},1]:
 \bigoplus_J(A_J\oplus B_J)\twoheadrightarrow\bigoplus_J B_J .
$$

取 $Z_i$ 沿 $Q_i$ 的商态。因为这个商是逐段直和，商态的大小即第 0 组的 $\sum_J M_J$ 或第 1 组的 $\sum_J C_J$。乘积、下界态和指定商都是 [M] 所允许的有限操作。段数固定，端点有界，所用标记深度足够。

若接受 [M，Comparison of transverse filtrations](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2633-L2652)，对这一个商就得到 $p_0=p_1$。预印本的[原证明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3095-L3159)比较多个行像再作平均。本题在接收组总量为零时得到第 0 组的总量也为零，由 $\eta>0$ 即得 (D)。即使比较有误差，只要第 0 组总量超出第 1 组的部分严格小于 $2\eta$ 即可。

由 (C)，$p_1=0$ 而 $p_0\ge 2\eta$，与 (D) 矛盾。这就证明了 (2a)。到这里用的是 [M] §5 在上述数据上的比较，未调用该文的命题 7.1 或一般固定直线判据。**跨组比较仍是外部输入。**

<a id="distance"></a>

### 6.5 怎样用一个时刻的距离估计补出 (D)

要自行证明 (D)，不必先证明两组所有测量都相等。下面给出一个充分条件。若只关心条件结论，可直接看[§6.6](#milnor)。

若沿 [M] 的上游补证，须先换到[标签的对偶约定](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L6215-L6257)。将基准区间平移到 $[0,1/2]$，距离除以 $\sqrt r$，长度除以 $r$。设 $Y_i$ 为 $Z_i$ 所在群的标签群，$H_i=\operatorname{im}Q_i^{\mathsf t}\subset Y_i$。原群的商在标签侧成为**子群**。按分次可加性，

$$
 p_i/2=\ell_{i,Y_i}-\ell_{i,Y_i/H_i},
$$

其中 $\ell_{i,U}$ 是标签商 $U$ 上的归一化极限长度。因而一个行像问题在此处需要两个读数，直接把 $H_i$ 当作标签商会取错量。

对 $U=Y_i,Y_i/H_i$，选取集合截面，以 $U\times\ker(Y_i\to U)$ 标记 $Y_i$。在平移后的坐标中，读数时只升高商因子的参数，取 $c_t^U\otimes c_0^{\ker(Y_i\to U)}$。记 $d_{i,U}(t)$ 为同样平移后的 $Z_i$ 到[读数射线](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L6471-L6518)上时刻 $t$ 处的极限距离，$L_U=\lim_k\log|U|/r$。先固定正整数 $t$，再取 $k$ 的极限。按 [M] 的商长度估计，可用两组状态到下界态的归一化距离平方的共同上界 $K$ 使

$$
 0\le d_{i,U}(t)^2-t^2L_U+2t\ell_{i,U}\le K .
$$

<details>
<summary>距离平方的两个界从哪里来</summary>

先固定 $k$，用已经除以 $\sqrt r$ 的距离。设射线 $\rho$ 从下界态 $o$ 出发，速度为 $v$，$x$ 是待测的状态。沿用 [M，§5.1](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L1983-L2002) 的 $\mathrm{CAT}(0)$ 空间，并采用 [M] 对商长度与 Busemann 函数的识别。此时 $v^2=\log|U|/r$，归一化商长度为

$$
\ell=\lim_{s\to\infty}v\bigl(sv-d(x,\rho(s))\bigr).
$$

对 $s>t$，三角不等式给出 $tv-\ell/v\le d(x,\rho(t))$（$v>0$）。两边乘 $2tv$，再用 $2tv\,d(x,\rho(t))\le t^2v^2+d(x,\rho(t))^2$，就得到下界。

对上界，把 $\rho(t)$ 看作 $o$ 与 $\rho(s)$ 之间比例为 $t/s$ 的点。由 $\mathrm{CAT}(0)$ 的距离平方凸性，

$$
\begin{aligned}
d(x,\rho(t))^2-t^2v^2
&\le (1-t/s)d(x,o)^2\\
&\quad + (t/s)\bigl(d(x,\rho(s))^2-s^2v^2\bigr).
\end{aligned}
$$

令 $s\to\infty$，第二项趋于 $-2t\ell$，即得上界 $d(x,o)^2$。若 $v=0$，射线常值且 $\ell=0$，结论也成立。这个计算在每个固定的 $k$ 上完成，再取 $k$ 的极限。商长度的识别与统一有界性仍沿用 [M]。

</details>

在每一段 $J$ 上，$A_J$ 有四个 $\mathbb Z/2^j$ 因子，$B_J$ 有两个。映射 $[l_{i,J},1]$ 满射，故对偶映射单射。于是 $|Y_i|=2^{6\sum_J j}$，$|H_i|=2^{2\sum_J j}$。由于 $\sum_J j=R\log_2 k+O(1)$，两组都有

$$
L_{Y_i}=6R,\qquad L_{Y_i/H_i}=4R,\qquad L_{H_i}=2R.
$$

现在令 $\Delta_i(t)=d_{i,Y_i}(t)^2-d_{i,Y_i/H_i}(t)^2$。两次读数的误差各在 $[0,K]$ 中，所以相减后误差至多为 $K$。代入 $p_i/2$ 和上面的长度可得

$$
-K \le \underbrace{\Delta_i(t)-2Rt^2}_{\delta_i}+t p_i\le K .
$$

要给 $p_0-p_1$ 找上界，就用第 0 组的上界减去第 1 组的下界。两组的 $2Rt^2$ 恰好消去，留下

$$
 t(p_0-p_1)\le 2K+\Delta_1(t)-\Delta_0(t).
$$

因此在 $p_1=0$ 时，只需找到一个正整数时刻 $t$，使

$$
 \boxed{\quad 2K+\Delta_1(t)-\Delta_0(t)<2\eta t .\quad}
 \tag{E}
$$

这就给出 $p_0<2\eta$。例如若能先固定 $K\le K_*$、$\eta\ge\eta_*>0$，可预选 $t>2K_*/\eta_*$，只需在这个 $t$ 上证明 $\Delta_1(t)-\Delta_0(t)\le\eta_*t$。若 (E) 取等号，仍允许 (C) 中的 $p_0=2\eta$。这里的一个时刻仍涉及 $k\to\infty$ 时的整列数据，单个有限商上的计算不能验证 (E)。

[BandData.transfer_of_readings](../formalization/Lobachevsky/Periods.lean) 取 $\delta_i=\Delta_i(t)-2Rt^2$，只用第 0 组的上界、第 1 组的下界及 (E) 即推出 (D)。Lean 尚未构造这些读数或证明 (E)。

<details>
<summary>沿 [M] 的圆盘特化继续核验时还要检查什么</summary>

[M] 走的是更强的[圆盘特化](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L6358-L6425)路线。要沿用它，须先对 (A) 实现[中心过滤和算术指令](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L4796-L4825)，保证[先定测量、再选网格与共同指数](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L4967-L5024)，最后把[窗口比较还原到中心距离](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L9917-L9979)。若生成过程用嵌套的子商，仍须核验特化与这些子商交换，不能把中间的多重试验也视作一次。本文只约化了最终要比较的量，未证明这些上游估计。

</details>

<a id="milnor"></a>

### 6.6 从路径的非零值回到原问题

对任意 $0\ne q\in\mathbb Q^{I_N}$，§§2–3 给出所需的带标记扩张，§§4–5 检验 $2$ 进非分裂。由 §6.4 的条件推导和 (6) 的 $b=1$ 情形，

$$
0\ne e(c_1^{-1}f_q)=4i\sum_{a\in I_N}q_a\Lambda(\pi a/N).
$$

所以在上述前提下，第一行的核中没有非零有理点，即得 (1)。

对所有 $N\ge3$ 应用上述结论就得到猜想 B。若一条关系涉及不同分母，先取公共分母，再在形式分布模中用有理系数将它化为该分母的本原半系代表。由 (1)，化简后的系数全为零，原关系因而属于形式关系空间，得到猜想 A。此处用到的生成性与跨分母单射性见[有理约化的证明与核查](../experiments/results/2026-09-30-distribution-audit/REPORT_ZH.md)。 $\square$

<a id="twelve"></a>

### 回看十二分角

开篇已经证明 $\det R_{12}>0$。现在由 (1) 可在同样的前提下排除第一行的非零有理解。再用[正理想四面体和八面体的体积公式](../archive/routes/turks-head-volume.md)，

$$
v_3=4(A-B),\qquad v_8=6(A+B).
$$

这次换基的矩阵有有理系数，行列式为 $48$，且 $v_3>0$。因此 $A,B$ 在 $\mathbb Q$ 上线性无关等价于 $v_8/v_3$ 无理。Lean 已验证[行列式正性和比值的代数等价式](../docs/N12_CURRENT_STATE.md)，无理性仍有上述前提。

<a id="bloch"></a>
<a id="stronger"></a>

## 7. 旧式号与补充结果

(1) 的证明到 §6 为止。[一般固定直线判据 (2)](../archive/routes/symmetric-powers.md#fixed-line) 与[对称幂推论 (13)](../archive/routes/symmetric-powers.md#stronger)涉及更高维的系统。[有理 Bloch 类对照 (10a)](../archive/routes/bloch-regulator.md#bloch)另行核对反对称化的因子 $2$。

<a id="sources"></a>

## 8. 依赖和审读范围

OpenAI 两篇的源码均署 2026-12-09，目录版次为 12 月 11 日，列入[12 月 12 日发布记录](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#december-12-2026)。下列链接固定发布提交，未据此认定已正式发表或经独立复核。

* **[M]** OpenAI，[Monodromy and algebraic relations among periods，§5](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L1950-L2652)。主线使用[状态运算](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2106-L2219)、[双过滤的大小和映射](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2314-L2353)、[数域点的比较](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L2582-L2652)与[兼容表示及格](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3365-L3406)。[二维推导](#conclusion)对照[命题 7.1 的证明与推论 7.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3056-L3202)改用负位段和单个行像。归档的对称幂推论仍用一般判据。未独立复核状态构造、算术特化及其所引的算术张量几何。
* **[Z]** OpenAI，[Algebraic independence of odd zeta values，§3](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L446-L875)、[§4.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L929-L1058)、[附录 A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1240-L1488)。引理 3.1 的[本题用量](#realization)限于有限图表、取子商及权二整扩张类的相容性。§3 和 §5 分别重做圆分穿孔与权二的适用性论证。没有从奇数 $\zeta$ 值的结论推出本题。
* **[DG]** Deligne–Goncharov，[Groupes fondamentaux motiviques de Tate mixte](https://arxiv.org/pdf/math/0302267v2)，arXiv v2，正式发表于 2005 年。核对[§§2.9–2.13 的有理分次和共轭](https://arxiv.org/pdf/math/0302267v2#page=19)、§§3–4 的路径模型和[局部单值态射](https://arxiv.org/pdf/math/0302267v2#page=44)，以及 [§5 的作用公式](https://arxiv.org/pdf/math/0302267v2#page=58)、[积分次序](https://arxiv.org/pdf/math/0302267v2#page=62)和[命题 6.6](https://arxiv.org/pdf/math/0302267v2#page=72)。本稿符号由积分直接确定。

* **[FS]** Friedlander–Suslin（2002），[定理 13.6，印刷页 834–835](https://www.numdam.org/item/ASENS_2002_4_35_6_773_0.pdf#page=62)。**[V]** Voevodsky（2011），[arXiv v2，定理 6.17(1)](https://arxiv.org/pdf/0805.4430v2#page=42)。另核对 Cisinski–Déglise（2016）[§7.1.7](https://arxiv.org/pdf/1305.5361v4#page=88) 和[定理 7.2.24](https://arxiv.org/pdf/1305.5361v4#page=98)。Quillen 三项经典结果沿用 [Z，§4.2 末段](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1045-L1057) 所引版本与定位，未重新审读原证明。

[OpenAI 的 Lean 范围说明](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/382.md#L24)未将一般周期关系的单值群定理列入 Comparator 陈述。本文没有把 [M] §5、推论 7.2、[Z] 引理 3.1 或完整圆分应用视为经过 Lean 核验的结果。文献日期和版本指纹见[文献索引](../literature/README.md#cyclotomic-fixed-line)。

[早期圆分稿](https://github.com/proffitteoy/Lobachevsky/blob/ae720bd493cd0abfb34e27bff0ad7251e3366e58/research/routes/cyclotomic-fixed-line.md)中的切向端点论证，在 §3.3 改为显式三字计算。本文保留原式号以便逐项核对。
