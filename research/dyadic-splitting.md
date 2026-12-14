# 指定嵌入的分裂与模 $2^m$ 的最小分裂次数

2026-12-14 · 本地推导，待独立审读。沿用[主稿](../proof/MAIN.md)的有理标记。本文只用经典结果，不采用 [M]、[Z]。下文给出算术实现的分裂次数和两个局部检验。**指定嵌入非零性仍未证明。**

在数域 $F$ 上记
$$
 C=H^1_{\rm mot}(F,\mathbb Z(2)),\qquad T=C_{\rm tors},\qquad A=C/T.
$$

**结论。** 设 $x\in A$ 本原，即 $x$ 可扩成 $A$ 的一组整基。任选整提升 $c\in C$。对每个 $m\ge1$，使 $c$ 的模 $2^m$ 伽罗瓦表示的短正合列分裂的有限扩域次数都被 $2^m$ 整除，且有次数恰为 $2^m$ 的扩域。若同时要求一组整基中的 $d$ 个类分裂，最小次数为 $2^{md}$。扩域不要求正规。在 $N=2^a,3\cdot2^a$ 两族圆分域上，[只看唯一的二进处](#local)就有相同结论。对十二分角，模 $2$ 时[两个指定的 Frobenius](#two-primes) 就能检出全部本原类。

因此，要从复周期为零得到矛盾，只须从该零关系推出某一级分裂所需的次数过小。本文没有推出这个上界。事实上，每一级分别能在某个有限扩域上分裂，本身完全符合非零类的行为。

<a id="line"></a>

## 1. 哪个扩张需要分裂

令 $F=\mathbb Q(\zeta_N)$，$N\ge3$。固定 $\zeta_N\mapsto\exp(2\pi i/N)$ 和 $0\ne q\in\mathbb Q^{I_N}$。用 [Deligne–Goncharov，以下称 DG](#sources) 的混合 Tate 动机。这里只需[主稿 §2](../proof/MAIN.md#words)的路径和[§4](../proof/MAIN.md#nonsplit)的非分裂论证，可以略过为 [M] 构造几何表示的 §3。

- DG (5.11.4)–(5.11.5) 的作用为 $p\mapsto h\theta_h(p)$，$\theta_h(e_\eta)=([\eta]h)^{-1}e_\eta([\eta]h)$。由命题 6.6 有 $[e_0]h=0$。共轭新增的二次项不含 $e_0$，左乘的交叉项也为零。因此 $[e_0e_\eta]$ 只增加常数。逆作用仍保持 $\langle1,f_q\rangle$，分次环面也保持它。由分次纤维函子的 Tannaka 等价得到带标记的 $W_q$。
- DG §2.9、命题 2.10 给出 $F_{\rm Hdg}^2 W_{q,\rm dR}=F f_q$。固定商 $\mathbb Q(-2)$ 的**有理标准元**为 $f_q$ 的像。设 $u$ 为 Betti 侧商标准元在 $\ker e$ 中的唯一提升，$e=\gamma_1|_{W_q}$，存在唯一性来自 $e(1)=1$。据 DG (5.16.1)、命题 5.17 和主稿 (6)，
$$
 c_1^{-1}f_q=P_q\,1+(2\pi i)^2u,\qquad
 P_q=4i\sum_aq_a\Lambda(\pi a/N).
 \tag{1}
$$

有理混合 Hodge 分裂等价于存在 $b\in\mathbb Q$ 使 $u+b\,1$ 落在这条 Hodge 线上。即 $P_q=b(2\pi i)^2$。由于 $P_q$ 纯虚，必有 $b=0$。反过来 $P_q=0$ 时 $u$ 就给出分裂。这里固定了商标记，不能随意将 $f_q$ 乘以一个代数数。

记 $R_{ba}=2\Lambda(\pi ab/N)$，$a,b\in I_N$。对每个嵌入重新作 (1) 的积分，得到 $P_{q,b}=2i(Rq)_b$。由主稿 (9)，奇特征上的 Gauss 和、绝对收敛的 Euler 乘积和诱导特征的附加因子都非零，故 $R$ 可逆。某个 $P_{q,b}\ne0$，所以 $W_q$ 在动机中不分裂。由 DG §1.6、(2.1.3) 得

$$
 0\ne w_q=[W_q(2)]\in H^1_{\rm mot}(F,\mathbb Q(2))=A\otimes\mathbb Q.
$$

取 $\mathbb Q w_q\cap A=\mathbb Z x_q$。两个生成元只差符号。**本原化在 $A$ 中进行**。仅将 $q$ 约成互素整数，不能保证 $w_q$ 是整类或其模 $2$ 像非零。乘非零有理数保持有理 Hodge 扩张类是否为零，所以 $P_q=0$ 当且仅当 $x_q$ 的有理 Hodge 实现在指定嵌入分裂。

<a id="arithmetic"></a>

## 2. 用经典比较构造同一动机类的算术像

以下 $F$ 可为任意数域。由 Friedlander–Suslin 定理 13.6，
$$
 E_2^{p,s}=\mathrm{CH}^{-s}(F,-p-s)\Longrightarrow K_{-p-s}(F).
$$
$C$ 在 $(-1,-2)$。出微分的目标有 $p>0$，高阶 Chow 复形在相应次数没有所需余维的循环。入微分的源在页数 $2,3$ 分别为 $H^{-2}(F,\mathbb Z(1))$、$H^{-4}(F,\mathbb Z(0))$，均为零，以后余维为负。故 $C$ 是 $K_3(F)$ 的子商。Quillen 的定理给出 $K_3(\mathcal O_F)$ 有限生成，Soulé 的奇次同构给出 $K_3(\mathcal O_F)\simeq K_3(F)$。因此 $A$ 是有限秩自由阿贝尔群。

记 $G=G_F$，$M_m=\mathbb Z/2^m(2)=\mu_{2^m}^{\otimes 2}$，$M=\varprojlim M_m=\mathbb Z_2(2)$。系数正合列、Voevodsky 定理 6.17(1) 及特征零的 étale 刚性给出

$$
 C/2^m C \hookrightarrow
 H^1_{\rm mot}(F,\mathbb Z/2^m(2))
 \xrightarrow{\sim} H^1(G,M_m).
 \tag{2}
$$

次数 $0$ 也有同样的有限系数比较。记 (2) 中 $c$ 的像为 $z_{c,m}$ 的类。可以逐级选择相容的连续余循环。高一级代表约化后与已选代表差一个余边界，提升产生这个余边界的元素并作修正即可。取逆极限得 $z_c:G\to M$。相容代表给出的极限类唯一，因为各级产生两个代表之差的元素构成非空有限集，任意有限段都能从最高级向下相容选取，紧性给出相容全列。

**与有理扩张的关系。** 在 Cisinski–Déglise 的 $h$ 动机范畴中，§7.1.7 在特征零、次数 $1$、扭转 $2$ 识别整类。系数三角给出上面同一约化，有限系数经刚性和 Kummer 序列识别 Tate 扭转。具体地，将
$$
 \mathbb Z(2)\longrightarrow E_c\longrightarrow\mathbb Z
 \xrightarrow{c}\mathbb Z(2)[1]
$$
先将系数局部化到离散赋值环 $\mathbb Z_{(2)}$，再按定义 7.2.7、§7.2.10 作导出 $2$ 进完备化。模 $2^m$ 仍是原三角的模 $2^m$ 约化，因为完备化映射的锥上乘 $2$ 可逆。命题 7.2.21、推论 7.2.22 把它读作可构造 $2$ 进层的扩张，两端都在标准 $t$ 结构的心中，故中项也在心中。在数域点上得到连续表示。按 §7.2.23、定理 7.2.24 反演 $2$ 后，这是有理类 $c\otimes1$ 的算术实现，余循环即 $z_c$ 的有理像。这里使用有理动机到 $h$ 动机的标准识别，见推论 5.5.5 及定理 7.1.2 证明中的有理比较。

这给出 $w_q$ **作为扩张类**的算术像。它没有构造[主稿 §3](../proof/MAIN.md#geometry)整张有限上链图表与 Betti 标记的比较，也不声称已经核完 [Z] 引理 3.1 的全部内容。

<a id="degree"></a>

## 3. 在圆分特征平方的核上，整平移取遍全部坐标

选择 $M$ 的一个 $\mathbb Z_2$ 基。记 $\psi=\chi_2^2$，$H=\ker(\psi:G\to\mathbb Z_2^\times)$。在 $H$ 上，$z_c$ 是加法同态，余边界限制为零，挠类也限制为零，因为 $M$ 无挠。因此可记其限制为 $z_x|_H$，其中 $x=c\bmod T$。

**引理。** 映射
$$
 A/2A\longrightarrow\operatorname{Hom}_{\rm cont}(H,\mathbb F_2),
 \qquad \bar x\longmapsto z_x|_H\bmod 2
 \tag{3}
$$
单射。

**证明。** $\chi_2(G)$ 在 $\mathbb Z_2^\times$ 中开，故 $\psi(G)$ 是 $1+8\mathbb Z_2$ 的非平凡闭开子群。令 $s=\min_{\psi(g)\ne1}v_2(\psi(g)-1)$。由 $2$ 进对数，$\psi(G)=1+2^s\mathbb Z_2$ 是拓扑循环群，唯一非零的模 $2$ 特征为
$$
 \tau(g)=\frac{\psi(g)-1}{2^s}\pmod2.
$$

这个特征来自 $C$ 中的挠元。取 $M_s$ 的基元，它被 $G$ 固定。经次数 $0$ 的有限系数比较，再取整系数连接映射，得到 $t\in C[2^s]$。约到模 $2$ 时，由连接映射的自然性，只须用
$$
 0\longrightarrow M_1\xrightarrow{\,2^s\,}M_{s+1}
 \longrightarrow M_s\longrightarrow0.
$$
首箭头对基坐标取提升再乘 $2^s$。将原基元提升到 $M_{s+1}$，作用后作差再除以 $2^s$，正是 $\tau$。

若 $z_c\bmod 2$ 在 $H$ 上为零，它是经过 $G/H$ 的特征，故为零或 $\tau$。由 (2) 的单射，$c$ 或 $c-t$ 属于 $2C$。两种情形都给出 $x\in2A$。这证明 (3)。

**整平移。** 若 $x_1,\ldots,x_d$ 是同一组整基中的元素，则
$$
 H\longrightarrow\mathbb Z_2^d,\qquad
 h\longmapsto(z_{x_1}(h),\ldots,z_{x_d}(h))
 \tag{4}
$$
满射。先看模 $2$。若模 $2$ 像为真子空间，非零湮灭行会违反 (3)。故可取 $d$ 个像组成奇行列式矩阵。像是紧的加法子群，包含这些列的所有 $\mathbb Z_2$ 线性组合，因而是全空间。

**分裂次数。** 任选上述各类的整提升。模 $2^m$ 时，给商的基元 $1$ 选取提升的所有办法组成以 $(\mathbb Z/2^m)^d$ 为平移群的挠集。作用为
$$
 y\longmapsto\psi(g)y+(z_{c_j}(g))_{j=1}^d\pmod {2^m}.
$$
由 (4)，仅 $H$ 已通过平移传递作用。一个点的稳定子开且指数恰为 $2^{md}$。在 $L/F$ 上同时分裂等价于 $G_L$ 固定某个点。指数乘法给出 $2^{md}\mid[L:F]$，取任一点稳定子的固定域即达等号。

**有理非分裂。** 在 $H\cap G_L$ 上，(4) 的像仍有有限指数。因此这些类在每个有限扩域上的有理 $2$ 进像线性无关，任何余边界在此子群上都为零。特别地，$w_q$ 的像非零。扭转回 $W_q$ 后，任何在常数 $1$ 上取值 $1$ 的 $\mathbb Q_2$ 线性泛函，其轨道都张成对偶，否则行核就是稳定的互补直线。这一步不要求先指定哪一行来自直线路径。

<a id="local"></a>

## 4. 两族圆分域在唯一的二进处已经取遍平移

设 $N=2^a$ 或 $N=3\cdot2^a$，$a\ge0$，$N\ge3$。取 $B=\mathbb Q$ 或 $\mathbb Q(\zeta_3)$，使 $F=B(\mu_{2^a})$。设 $v$ 是 $F$ 中唯一在 $2$ 上的素处，$D_v\subset G$ 为相应的分解群。

**局部结论。** (4) 的定义域缩到 $H\cap D_v$ 后仍是满射。尤其对每个本原类，在 $F_v$ 上模 $2^m$ 分裂的最小扩域次数仍是 $2^m$，有理 $2$ 进表示在 $F_v$ 的任意有限扩域上仍不分裂。

**第一步，模 $2$ 的像在奇素处不分歧。** 对任意数域 $F$，用 $M_1\simeq\mu_2$ 与 Kummer 同构，将 (2) 的模 $2$ 像记作 $D(c)\in F^\times/F^{\times2}$。在剩余域大小为奇数 $Q$ 的局部域取 $n>v_2(Q-1)$，作包含 $\mu_{2^n}$ 的有限非分歧扩域。选一个本原根，将 $M_n$ 的一个扭转平凡化。于是 $z_{c,n}$ 的限制类由局部 Kummer 元素表示，记其赋值模 $2^n$ 为 $u$。限制类在算术 Frobenius 下不变，而后者保留 Kummer 元素的赋值，在额外的扭转上乘 $Q$。因此 $(Q-1)u=0\bmod 2^n$，故 $u$ 偶。再约到模 $2$，非分歧扩域不改变赋值，所以 $D(c)$ 在该处赋值为偶数。剩余特征为奇时，单位开平方只可能给出平凡或非分歧扩张。

**第二步，局部平方迫使全局平方。** $B$ 中 $2$ 是素元，在 Eisenstein 整数环中这是因为 $X^2+X+1$ 模 $2$ 不可约。$F/B$ 是次数为 $2$ 的幂的伽罗瓦扩张，只有 $2$ 可能分歧，且它在 $2$ 处全分歧。对 $a\ge2$，将 $X^{2^{a-1}}+1$ 平移 $1$ 后用 Eisenstein 判别法即得全分歧，导数说明没有其他有限分歧。$a\le1$ 时 $F=B$。

设 $E/F$ 是一个在奇素处不分歧、在 $v$ 完全分裂的非平凡二次扩张。取它在 $B$ 上的正规闭包 $K$。由于 $v$ 唯一，所有共轭二次扩张都在 $v$ 完全分裂，合成后仍如此。$K/B$ 在奇素处不分歧，$\Gamma=\operatorname{Gal}(K/B)$ 是有限 $2$ 群。在 $2$ 上选一个分解群 $D\subset\Gamma$。由局部次数，$|D|=[F:B]<|\Gamma|$。故 $D$ 包含于一个指数 $2$ 的正规子群。这里用到有限 $2$ 群的极大真子群指数为 $2$，可按中心归纳。若中心包含在极大真子群中就除去中心，否则该子群与中心生成全群，子群正规且商是无真非平凡子群的 $2$ 群。

这个指数 $2$ 子群的固定域给出 $B$ 的非平凡二次扩张，在奇素处不分歧、在 $2$ 上完全分裂。但 $\mathcal O_B$ 是主理想整环，单位模平方由 $-1$ 生成。奇素处赋值均偶的平方类只能由 $-1,2$ 生成。在 $2$ 处为平方先排除含 $2$ 的类，再排除 $-1$。事实上若 $y^2=-1$，则 $y\equiv1\bmod2$，从而 $y^2\equiv1\bmod4$，矛盾。这排除了 $E$。

**第三步，去掉圆分特征。** 每个 $F(\mu_{2^n})$ 仍只有一个素处在 $2$ 上，所以 $\psi(D_v)=\psi(G)$。若 $z_c\bmod2$ 在 $D_v\cap H$ 上为零，其在 $D_v$ 上的限制为零或 $\tau|_{D_v}$。必要时减去 §3 的挠元 $t$，可使模 $2$ 特征在 $D_v$ 上为零。前两步给出它在 $G$ 上为零。由 (2) 得 $x\in2A$。这就证明了 (3) 的局部版本，§3 的整基和稳定子证明逐字适用。

因此在这两族中，若 $L/F$ 使本原类模 $2^m$ 分裂，则**每个** $w\mid v$ 都满足 $2^m\mid[L_w:F_v]$。当 $[L:F]=2^m$ 时，$v$ 在 $L$ 中只能有一个延拓。

<a id="two-primes"></a>

## 5. 十二分角的两个模 $2$ 读数

取 $\zeta=\exp(2\pi i/12)$，$F=\mathbb Q(\zeta)$，$i=\zeta^3$。沿用 §4 的 $D(c)$，以下方括号表示平方类。

**挠元。** 此时 $\chi_2(G)=1+4\mathbb Z_2$。事实上 $F=\mathbb Q(i,\zeta_3)$，任何 $1\bmod 4$ 的奇数模 $2^n$ 都可配上 $1\bmod3$ 给出固定 $F$ 的圆分自同构。因此 $s=3$，$\tau=(\chi_2^2-1)/8\bmod2=(\chi_2-1)/4\bmod2$，它描述 $\sqrt i=\zeta_8$ 的变号，即平方类 $[i]$。每个挠元在 $H$ 上限制为零，故由 §3，$D(T)=\langle[i]\rangle$。

**可能的平方类。** §4 第一步的偶赋值条件将 $D(c)$ 限制在至多三维的空间内。给出直接证明。写 $\omega=\zeta^4$。环 $\mathbb Z[\omega,i]$ 对绝对范数欧几里得。对 $a+bi\in F$，其中 $a,b\in\mathbb Q(\omega)$，分别减去最近的 Eisenstein 整数。边长一的正三角形铺砌给出两项误差 $a',b'$ 的模均至多 $1/\sqrt3$。余项绝对范数
$$
 \big|(a')^2+(b')^2\big|^2\le4/9<1.
$$
故该环是主理想整环，整闭，从而就是 $\mathcal O_F$。模 $1-i$ 的商为 $\mathbb F_4$，且 $2=i(1-i)^2$，故只有这一处在 $2$ 上。于是每个这样的平方类都由单位和 $1-i$ 代表。单位在一个复嵌入下的 $\log|\cdot|$ 像离散，核有限。因为这个对数有界时另一对共轭的模也有界，只有有限多个这样的代数整数。核为有限循环群，故单位模平方至多二维。

取两个素理想
$$
 \mathfrak p=(73,\zeta-3),\qquad \mathfrak q=(97,\zeta-6).
$$
$3,6$ 分别满足 $\Phi_{12}(X)=X^4-X^2+1$ 的相应同余。$1-\zeta$ 是单位，因为 $\Phi_{12}(1)=1$。对下表三列取二次剩余符号，等于算术 Frobenius 对平方根的作用。

| 素理想 | $i$ 的剩余值 | $[i]$ | $[1-i]$ | $[1-\zeta]$ |
|---|---:|---:|---:|---:|
| $\mathfrak p$ | $27$ | $+1$ | $-1$ | $+1$ |
| $\mathfrak q$ | $22$ | $+1$ | $-1$ | $-1$ |

表中两行给出后两列模去 $[i]$ 后的独立性，且 $[i]\ne1$，因为 $\zeta_8\notin F$。故三列构成上述空间的基。写
$$
 D(c)=[i]^e[1-i]^a[1-\zeta]^b,\qquad e,a,b\in\mathbb F_2.
$$
将 $+1,-1$ 分别记成 $0,1$。两处读数恰为
$$
 (\epsilon_{\mathfrak p}(c),\epsilon_{\mathfrak q}(c))=(a,a+b).
 \tag{5}
$$
因此两处同时为零，当且仅当 $D(c)\in D(T)$，由 (2) 等价于 $x=c\bmod T\in2A$。两处读数都与整提升的选择无关。这给出 $A/2A\hookrightarrow\mathbb F_2^2$。两个独立的圆分扩张给出 $\operatorname{rank}A\ge2$，故这里还是同构。**$a,b$ 是平方类坐标**。检出全部本原类不需要知道圆分有理基在整格中的指标。这里尚未求出由任意 $q_1,q_5$ 计算 $a,b$ 的换基公式。

用 Python 3.12.0rc3 的整数模幂即可逐项复算，无浮点误差。下列复算也核对了两边各自全部四个根。

~~~python
for p, expected in [(73, (1, 72, 1)), (97, (1, 96, 96))]:
    roots = [z for z in range(p) if (z**4 - z*z + 1) % p == 0]
    assert len(roots) == 4
    for z in roots:
        i = pow(z, 3, p)
        assert tuple(pow(t, (p-1)//2, p) for t in (i, 1-i, 1-z)) == expected
~~~

**同一对坐标也能在 $2$ 处读出。** 置 $\varpi=1-i$。有
$$
 \mathcal O_{F_v}/(2)=\mathbb F_4[\varepsilon]/(\varepsilon^2),\qquad
 \varepsilon=\bar\varpi,\qquad \mathbb F_4=\mathbb F_2(\bar\omega).
$$
取 $D(c)$ 的任意代表 $y$，写 $j=v_\varpi(y)$，并将单位部分唯一写为 $\varpi^{-j}y\equiv u_0(1+\varepsilon u_1)\bmod2$，其中 $u_0\in\mathbb F_4^\times,\ u_1\in\mathbb F_4$。则
$$
 \boxed{\quad(a,b)=\big(j\bmod2,\ \operatorname{Tr}_{\mathbb F_4/\mathbb F_2}(u_1)\big).\quad}
 \tag{5a}
$$
乘以平方只改变 $j$ 的偶数部分和 $u_0$。因 $i=1-\varpi$，挠元的贡献是 $\operatorname{Tr}(1)=0$。又 $\zeta=-i\omega$，所以
$$
 1-\zeta=1+i\omega=-\omega^2(1+\varpi\omega^2).
$$
这里 $-\omega^2=(i\omega)^2$，$\operatorname{Tr}(\bar\omega^2)=1$，由此得到 (5a)。因此对本原方向，若 $j$ 偶，则单位的一次系数必有迹 $1$。

<a id="boundary"></a>

## 6. 一个嵌入上的信息还差多少

**即使平移后的行仍是有理 Betti 行，也不能传播零值。** 设 $\lambda$ 是商行，$\lambda(1)=0,\lambda(u)=1$。任何另一条在常数上取值 $1$ 的有理行都形如 $e+b\lambda$，并且
$$
 (e+b\lambda)c_1^{-1}f_q=P_q+b(2\pi i)^2,\qquad b\in\mathbb Q.
 \tag{6}
$$
把算术实现与 Betti 空间在 $\mathbb Q_2$ 上按两端标记作线性识别。在 $H$ 上，扭转因子为 $1$，算术平移不依赖提升的选择。由 (4)，$w_q$ 是本原类的非零有理倍数，所以平移参数取遍 $\mathbb Q_2$ 中某个开格，特别包含非零有理数 $b$。这只用到了两端标记，任意这样的识别都成立。

若 $P_q=0$，(6) 在这个平移行上恰为**非零实数**。其虚部和在 $\mathbb C/(2\pi i)^2\mathbb Q$ 中的类却仍为零。故即使能够传递虚部消失或 Hodge 扩张类消失，也无法用两条行的线性无关性推出矛盾。需要控制指定的有理分裂本身。

**还缺的推论。** 对每个 $q\ne0$ 取 §1 的 $x_q$。若能由 $P_q=0$ 独立地推出存在整提升 $c$、整数 $m\ge1$ 和有限扩域 $L/F$，使得
$$
 z_{c,m}|_{G_L}\text{ 的上同调类为零},
 \qquad v_2([L:F])<m,
 \tag{7}
$$
就会与 §3 矛盾。要求同一个 $L$ 适用于所有 $m$ 也足够。只要求逐级存在 $L_m$ 会失去次数限制，§3 表明每个本原类都满足这种弱条件。

在 §4 两族中，(7) 甚至可以只要求在 $F_v$ 的某个有限扩域上成立，用局部次数代替全局次数。在十二分角，只需从 $P_q=0$ 推出 $x_q$ 在 (5) 或 (5a) 的两个读数都为零。这一复数与有限域之间的比较尚未建立。基变换到 $\mathbb C$ 会使每个模 $2$ 的伽罗瓦表示扩张都分裂，因为 $G_{\mathbb C}$ 平凡。对有理 Hodge 周期商直接取模 $2$ 也丢失所有信息，因为该商可除。把 (7) 改写成两处平方剩余条件没有消除这一困难。对本族，(7) 的条件命题与猜想逻辑等价，新增的无条件内容是分裂次数、整平移、二进处的局部结论及 (5)–(5a)。

<a id="sources"></a>

## 来源与核读范围

- Deligne–Goncharov，[原文 v2](https://arxiv.org/pdf/math/0302267v2)，首发 2003-02-21，修订 2003-02-27，期刊版 2005 年。核对 §1.6、[命题 2.10](https://arxiv.org/pdf/math/0302267v2#page=19)、§§2.13–2.15、[作用次序](https://arxiv.org/pdf/math/0302267v2#page=58)、[命题 5.17](https://arxiv.org/pdf/math/0302267v2#page=62) 和[命题 6.6](https://arxiv.org/pdf/math/0302267v2#page=72)。命题 2.14 使用全体嵌入。
- Friedlander–Suslin (2002)，[定理 13.6，(13.6.1)](https://www.numdam.org/item/ASENS_2002_4_35_6_773_0.pdf#page=62)。Quillen 和 Soulé 的结果按 Weibel，*The K-book*（2013，核读作者网站章稿）的 [IV 定理 6.9](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.IV.pdf#page=59) 和 [V 定理 6.8](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.V.pdf#page=44) 中关于 $K_3$ 的陈述使用。
- [Voevodsky，定理 6.17(1)](https://arxiv.org/pdf/0805.4430v2#page=42)，2008-05-28 首稿，2010-02-09 修订 v2，2011 年期刊版。对 $\operatorname{Spec}F$ 添不交基点，取扭转 $2$，次数 $0,1$。Cisinski–Déglise，[定理 4.5.2](https://arxiv.org/pdf/1305.5361v4#page=41)、[推论 5.5.4](https://arxiv.org/pdf/1305.5361v4#page=54) 和 [5.5.5](https://arxiv.org/pdf/1305.5361v4#page=55)、[§§7.1.1–7.1.7](https://arxiv.org/pdf/1305.5361v4#page=86)、[§7.2 的完备化](https://arxiv.org/pdf/1305.5361v4#page=93)及[命题 7.2.21 至定理 7.2.24](https://arxiv.org/pdf/1305.5361v4#page=96)，2013-05-23 首稿，2014-12-05 修订 v4，2016 年期刊版。这里只核对所用陈述、构造和适用条件，未重证基础定理。
