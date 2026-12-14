# 圆分路径的对称幂与代数无关性

**2026-12-14 · 加强推论，单独待审。** 本文保留[主稿](../../proof/MAIN.md)原第 7 节的推导和式号。式 (1) 是 Milnor 猜想 B。下文另需在所有对称幂上使用[固定直线判据 (2)](#fixed-line)，并使用[几何子商 (8a)](../../proof/MAIN.md#geometry)、[扩张调节子 (10)](../../proof/MAIN.md#nonsplit)和[权二实现的单射 (11)](../../proof/MAIN.md#etale)。依赖版本见[来源](../../proof/MAIN.md#sources)。

<a id="fixed-line"></a>

## 这项加强需要一般固定直线判据

按[主稿 §1](../../proof/MAIN.md#test) 的约定，用 $c_V$ 表示系统 $V$ 在指定嵌入上的 Betti 到 de Rham 比较，简写 $R=R_N$。[M，推论 7.2](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026/build/main.tex#L3176-L3202)要求系统满足 [M，§§5.3、8.1] 的兼容表示条件。设 $e$ 为整 Betti 行，且对定义域的每个有限扩域，其 Galois 平移都在 $\mathbb Q_2$ 上张成整个对偶空间。则

$$
v\in V_{\mathrm{dR}}(\overline{\mathbb Q}),\qquad
e(c_V^{-1}v)=0\quad\Longrightarrow\quad v=0.
\tag{2}
$$

在二维扩张 (3) 中，若算术实现在每个有限扩域后都不分裂，满足 $e(1)=1$ 的有理行经清分母后满足张成条件。否则轨道只张成一条直线，$\ker e$ 就是常数线的 Galois 稳定补空间。但以下还要处理任意次数的对称幂。主稿的 (2a) 只处理指定向量 $f_q$，不足以推出 (13)。

<a id="stronger"></a>

## 对称幂上的推导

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
