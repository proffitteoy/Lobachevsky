# 圆分调节子路线的显式改造：有限阶修正、模素数共振与全阶发散

日期：2026-09-25。

**结论状态：本报告没有补出 Milnor B 所需的最后下降定理，也没有证明指定 Chebyshev 逼近的全处高度预算。** 本轮实际完成了任意固定有限阶的代数修正，计算了修正后根单位尖点首项的精确 Kummer 类，并给出两项无限阶论证：整指数修正的模素数共振障碍，以及规范全阶反修正的阶乘发散。下列定理给出自身证明；它们不是 Milnor B 的证明，也尚未经独立同行审稿。

本轮没有修改远程仓库。研究输入为上一轮 `RESEARCH_NOTE_ZH.md` 和当前仓库 `docs/research-main-direction-action.md`。本文用文献结论时明确给出来源；精确有限检验与浮点诊断单列于末节。

## 1. 对象与完整渐近展开

固定 $N\ge3$，令 $F=\mathbb Q(\zeta_N)$、$I_N=\{a:0<a<N/2,(a,N)=1\}$。整数向量记作 $q=(q_a)_{a\in I_N}$，解析变量另记作 $Q$，避免混淆。置 $x_a=\zeta_N^a$、$\theta_a=\pi a/N$，以及

$$
L_N(q)=\sum_aq_a\Lambda(\theta_a),\qquad
Z_q(Q)=\prod_a\left(\frac{(x_aQ;Q)_\infty}{(x_a^{-1}Q;Q)_\infty}\right)^{q_a},
\qquad (z;Q)_\infty=\prod_{j\ge0}(1-zQ^j).
$$

所有对数取从 $|Q|<1$ 内逐因子定义的解析分支。对 $Q=e^{-t}$、$t>0$，定义

$$
\Delta_k(a)=\operatorname{Li}_{2-2k}(x_a)-\operatorname{Li}_{2-2k}(x_a^{-1}),
\qquad
b_k(q)=-\frac{B_{2k}}{(2k)!}\sum_aq_a\Delta_k(a),
\qquad
\kappa_q=i\sum_aq_a(\pi/2-\theta_a).
$$

这里 $B_{2k}$ 为 Bernoulli 数；非正整数阶多重对数是有理函数，因此 $b_k(q)\in F$。对每个固定 $K\ge1$，有

$$
\log Z_q(e^{-t})
=-\frac{4i}{t}L_N(q)+\kappa_q
+\sum_{k=1}^K b_k(q)t^{2k-1}+O_{N,q,K}(t^{2K+1}). \tag{1}
$$

特别地，$b_1(q)=-(i/12)\sum_aq_a\cot\theta_a$，且 $e^{4N\kappa_q}=1$。

**证明。** 对 $|x|=1$、$x\ne1$，令 $f_x(u)=\log(1-xe^{-u})$。它在实半轴无奇点，任意所需阶导数均可积，且 $\int_0^\infty f_x(u)\,du=-\operatorname{Li}_2(x)$。Euler–Maclaurin 作用于 $\sum_{j\ge1}f_x(jt)$；将展开保留至比目标多一项，再把最后一项并入余项，得到

$$
\log(xe^{-t};e^{-t})_\infty
=-\frac{\operatorname{Li}_2(x)}{t}-\frac12\log(1-x)
-\sum_{k=1}^K\frac{B_{2k}}{(2k)!}\operatorname{Li}_{2-2k}(x)t^{2k-1}
+O_{x,K}(t^{2K+1}).
$$

相减并利用 $\operatorname{Li}_2(x_a)-\operatorname{Li}_2(x_a^{-1})=4i\Lambda(\theta_a)$，即得 (1)。常数项来自 $\arg(1-e^{2i\theta_a})=\theta_a-\pi/2$。证毕。

这是任意**固定阶数**的定理，尚未给出 $K$ 与素数 $p$ 同时增长时的统一余项。后文不会把 $O_{N,q,K}$ 当作不依赖 $K$ 的常数。

### 引理 1：高阶代数系数的有理独立性

对每个 $k\ge2$，$\{\Delta_k(a):a\in I_N\}$ 在 $\mathbb Q$ 上线性无关。因此 $q\ne0$ 时 $b_k(q)\ne0$。

**证明。** 连续求导得到

$$
\Delta_k(a)=\frac{i(-1)^{k-1}}{2^{2k-2}}\cot^{(2k-2)}(\theta_a).
$$

令 $n=2k-1>1$。余切的部分分式在求偶数阶导数后绝对收敛，故对任意模 $N$ 的奇 Dirichlet 特征 $\chi$，可以重新求和，得到

$$
\sum_{a\in I_N}\chi(a)\cot^{(n-1)}(\pi a/N)
=(n-1)!\left(\frac N\pi\right)^n L(n,\chi)\ne0. \tag{2}
$$

式 (2) 对非本原特征也成立：右侧采用该模数的完整 Dirichlet 级数，其绝对收敛 Euler 乘积非零。完整剩余类上的和是半周期和的两倍，正负整数部分也给出两倍，因子相消。

因此由 $\Delta_k(ab)$ 组成的奇评价矩阵，在奇特征 Fourier 基下没有零特征因子。若 $\sum_aq_a\Delta_k(a)=0$，这是 $F$ 内的**代数等式**，可以合法施加所有 $\sigma_b(\zeta_N)=\zeta_N^b$，从而非奇异评价矩阵乘 $q$ 为零，故 $q=0$。Bernoulli 数 $B_{2k}\ne0$，结论成立。证毕。

这一论证不对真实的 Lobachevsky 数值关系施加 Galois 作用。后者不是已知的数域内等式。

## 2. 改造一：任意固定有限阶的代数反修正

记形式幂级数 $S_q(t)=\sum_{k\ge1}b_k(q)t^{2k-1}$。定义

$$
\mathcal C_q(X)=\exp\bigl(-4N S_q(-\log(1+X))\bigr)\in F[[X]],
\qquad
P_{q,M}(Q)=\sum_{j=0}^M[X^j]\mathcal C_q(X)\,(Q-1)^j. \tag{3}
$$

式 (3) 的每个有限截断只用 Bernoulli 数和根单位处的有理函数值，不用未知的 $L_N(q)$。

### 定理 A：有限阶修正并保留周期

对每个固定 $M\ge0$，$P_{q,M}\in F[Q]$、$P_{q,M}(1)=1$，并且

$$
P_{q,M}(e^{-t})Z_q(e^{-t})^{4N}
=\exp\left(-\frac{16Ni}{t}L_N(q)\right)
\bigl(1+O_{N,q,M}(t^{M+1})\bigr). \tag{4}
$$

**证明。** 在形式幂级数环中，$X=e^{-t}-1$ 与 $t=-\log(1+X)$ 互逆，且 $X=O(t)$。由定义，$P_{q,M}(e^{-t})=\exp(-4NS_q(t))+O(t^{M+1})$，这里等号只使用到 $M$ 阶有限喷射。将 (1) 取足够高的固定阶数，乘回该多项式，并使用 $e^{4N\kappa_q}=1$，即得 (4)。证毕。

这确实消除了上一轮暴露的一阶余切项，并可消去任意预先指定的有限阶。它不会自动给出模性或全处分母上界。

### 可执行的 $N=12$ 示例

取 $q=(1,-1)$，不假定它是周期关系。此时

$$
b_1=-\frac{i\sqrt3}{6},\qquad
b_2=-\frac{i\sqrt3}{45},\qquad
b_3=-\frac{22i\sqrt3}{945}.
$$

令 $X=Q-1$，可取

$$
\begin{aligned}
P_{q,6}(1+X)={}&1-8i\sqrt3X+(-96+4i\sqrt3)X^2
+\left(96+\frac{3784i\sqrt3}{15}\right)X^3\\
&+\left(\frac{7112}{5}-\frac{1902i\sqrt3}{5}\right)X^4
+\left(-\frac{14704}{5}-\frac{602212i\sqrt3}{315}\right)X^5\\
&+\left(-\frac{845832}{175}+\frac{341090i\sqrt3}{63}\right)X^6.
\end{aligned}
$$

它满足 (4) 中的 $O(t^7)$ 结论。`polynomial_repair.py` 用精确代数计算构造并验证了全部六阶系数；没有对周期做数值代入。

## 3. 根单位尖点首项：实际保留下来的 Kummer 信息

固定 $p>3$、$p\equiv1\pmod N$，令 $\eta=\zeta_p$、$E=F(\eta)$。定义

$$
U_{p,a}=\prod_{j=1}^{p-1}
\left(\frac{1-x_a\eta^j}{1-x_a^{-1}\eta^j}\right)^j,
\qquad U_p(q)=\prod_aU_{p,a}^{q_a}.
$$

若 $p\nmid m$，以 $\sigma_m$ 表示固定 $F$ 且把 $\eta$ 送到 $\eta^m$ 的自同构。重新编号 $j\equiv mk\pmod p$ 即得

$$
[\sigma_mU_p(q)]=[U_p(q)]^{m^{-1}}
\quad\hbox{于 }E^\times/E^{\times p}. \tag{5}
$$

指数 $m^{-1}$ 在 $\mathbb F_p$ 中取值。

### 定理 B：根单位尖点常数的精确识别

对 $p\nmid m$，有

$$
\log Z_q((\eta e^{-t})^m)
=-\frac{4i}{p^2mt}L_N(q)+c_{q,p,m}+O_{N,q,p,m}(t),
$$

其中 $C_{q,p,m}=e^{c_{q,p,m}}\ne0$ 满足

$$
C_{q,p,m}^{4Np}=(\sigma_mU_p(q))^{-4N}. \tag{6}
$$

**证明。** 把 Pochhammer 的正整数指标分为模 $p$ 的 $p$ 个剩余类。对每个 $1\le j\le p$，其因子是
$(x_a\eta^{mj}e^{-mjt};e^{-mpt})_\infty$。
带移位的 Euler–Maclaurin 展开给出常数

$$
c_{q,p,m}=\sum_{a,j=1}^p q_a\left(\frac12-\frac jp\right)
\bigl(\log(1-x_a\eta^{mj})-\log(1-x_a^{-1}\eta^{mj})\bigr).
$$

二重对数分配式 $\sum_{j=1}^p\operatorname{Li}_2(x_a\eta^{mj})=p^{-1}\operatorname{Li}_2(x_a^p)=p^{-1}\operatorname{Li}_2(x_a)$ 给出主项。

记 $R_q=\prod_a(-x_a)^{q_a}$。由于 $x_a^p=x_a$，有 $\prod_{j=1}^p(1-x_a\eta^{mj})=1-x_a$。常数项直接取 $2p$ 次幂，得到 $C_{q,p,m}^{2p}=R_q^{-p}(\sigma_mU_p(q))^{-2}$。再取 $2N$ 次幂并利用 $R_q^{2N}=1$，即得 (6)。所有分支歧义均被整数幂消掉。证毕。

### 已有文献输入及其适用范围

取整 Bloch 类 $b(q)=N\sum_aq_a([x_a]-[x_a^{-1}])$。乘 $N$ 清除了边界中的根单位挠因素。CGZ [1] 的 Theorem 1.2、式 (7)–(8) 在本专门化中给出

$$
R_\eta(b(q))=[U_p(q)^N]. \tag{7}
$$

这里使用的是文献的模幂调节子单射定理，未在本报告重证。半周期根单位符号构成 $B(F)\otimes\mathbb Q$ 的基，见 NY [2] §4。因此，除去只依赖 $N$ 的有限坏素数及有限指标子格的素因子后，$q\not\equiv0\pmod p$ 蕴含 $[U_p(q)]\ne1$。对固定非零整数向量 $q$，这适用于所有充分大的允许素数。

定义

$$
\alpha_p(q)=\lim_{t\downarrow0}
\exp\left(\frac{16Ni}{p^2t}L_N(q)\right)Z_q(\eta e^{-t})^{4N}.
$$

由 (6)，$\alpha_p(q)^p=U_p(q)^{-4N}\in E^\times$。在上述非零模幂类条件下，Kummer 理论给出 $[E(\alpha_p(q)):E]=p$。

现在乘上定理 A 的多项式。固定 $M$，当 $p>M+1$ 时，$[E:F]=p-1>M\ge\deg P_{q,M}$，故 $P_{q,M}(\eta)\ne0$。改造后的首项为 $P_{q,M}(\eta)\alpha_p(q)$，其 $p$ 次幂与原首项之 $p$ 次幂相差 $E$ 中的 $p$ 次幂，因而 **Kummer 类完全保持**。

若反设 $L_N(q)=0$，这个规范化首项就是实际径向极限。上述结论只说明这个极限生成次数 $p$ 的扩张，不会自行造成矛盾。复解析极限并不自动属于原系数域。

### 推论 B1：有界次数代数因子不能强行下降

设 $\alpha^p=u\in E^\times$ 且 $u\notin E^{\times p}$。若 $g\ne0$ 是代数数，$d=[E(g):E]$ 不被 $p$ 整除，且整数 $m$ 不被 $p$ 整除，则 $(\alpha g)^m\notin E$。

**证明。** 否则 $\alpha^m\in E(g)$。由 $\alpha^p\in E$ 及 $(m,p)=1$，Bezout 等式推出 $\alpha\in E(g)$，于是 $p=[E(\alpha):E]$ 整除 $d$，矛盾。证毕。

因此，固定有界次数、非零的代数首项修正不足以得到 CGZ 式的固定幂下降。这个结论不排除次数随 $p$ 增长的修正，也不排除附有新算术结构的不同构造。

## 4. 改造二：本原整指数滤波及精确共振

先坚持只用有限个 $Z_q(Q^m)$ 的整指数乘积，避免多项式修正的分母。

### 定理 C：本原整系数消项器

对 $s\ge1$、$1\le m\le s$ 定义

$$
w_{s,m}=(-1)^{m-1}\frac ms\binom{2s}{s-m}
=(-1)^{m-1}\left[\binom{2s-1}{s-m}-\binom{2s-1}{s-m-1}\right]. \tag{8}
$$

则 $w_{s,m}\in\mathbb Z$，且 $w_{s,s}=(-1)^{s-1}$，所以该向量本原。令 $\mu_s=\sum_mw_{s,m}/m$。有

$$
\sum_mw_{s,m}m^{2k-1}=0\quad(1\le k<s),\qquad
\mu_s=\frac1{2s}\binom{2s}s,
\qquad
\sum_mw_{s,m}m^{2s-1}=(-1)^{s-1}(2s-1)!. \tag{9}
$$

此外 $\sum_mw_{s,m}=\binom{2s-2}{s-1}/s$，$\sum_m|w_{s,m}|=\tfrac12\binom{2s}s$。

**证明。** (8) 的第二式直接给出整性及本原性。对中心 $2s$ 阶差分作用于 $x^{2k}$，将 $m$ 与 $-m$ 配对，即得 (9) 中的消失矩及首个非零矩。常数多项式的中心差分给出交错二项式半和，从而得到 $\mu_s$；余下两项由 (8) 的二项式差求和得到。矩约束的系数矩阵为 $m(m^2)^{k-1}$，是列乘非零因子的 Vandermonde 型矩阵，秩为 $s-1$，故 (8) 还生成这组矩约束的一维有理核。证毕。

取

$$
Y_{q,s}(Q)=\prod_{m=1}^s Z_q(Q^m)^{4Nw_{s,m}}.
$$

由 (1) 和 (9)，

$$
Y_{q,s}(e^{-t})=
\exp\left(-\frac{16Ni\mu_s}{t}L_N(q)
+4N(-1)^{s-1}(2s-1)!b_s(q)t^{2s-1}+O_{N,q,s}(t^{2s+1})\right). \tag{10}
$$

因此前 $s-1$ 个奇次修正确实全部消失，原周期仅乘同一非零有理数 $\mu_s$。

对 $s<p$，定义规范根单位首项 $\alpha_{q,s,p}$，即从 $Y_{q,s}(\eta e^{-t})$ 除去 $\exp(-16Ni\mu_sL_N(q)/(p^2t))$ 后取极限。由 (5)–(7)，

$$
\alpha_{q,s,p}^{p}=\prod_{m=1}^s(\sigma_mU_p(q))^{-4Nw_{s,m}},
\qquad
[\alpha_{q,s,p}^{p}]=[R_\eta(b(q))]^{-4\overline\mu_s}. \tag{11}
$$

若 $2s<p$，$\mu_s$ 是 $p$-进单位，因而在好素数处保留非零 Kummer 类。若 $s<p\le2s$，由阶乘赋值式
$v_p\binom{2s}s=\lfloor2s/p\rfloor=1$，而 $p\nmid2s$，故 $v_p(\mu_s)=1$，(11) 中的类恒为零。

### 定理 D：一般整指数修正的 $t^{p-2}$ 共振障碍

固定 $p>3$、$p\equiv1\pmod N$。允许任意有限整数数组 $c_{a,m}$，并令

$$
W(Q)=\prod_{a,m}
\left(\frac{(x_aQ^m;Q^m)_\infty}{(x_a^{-1}Q^m;Q^m)_\infty}\right)^{4Nc_{a,m}},
\qquad m\ge1.
$$

如果 $\log W(e^{-t})$ 的正则部分中 $t^{p-2}$ 项恰为零，则 $W$ 在 $Q=\eta$ 处除去 $1/t$ 主项后的非零首项 $\alpha_W$ 满足 $[\alpha_W^p]=1$ 于 $E^\times/E^{\times p}$。本命题不要求 $c_{a,m}$ 分解成 $q_aw_m$，也允许 $p\mid m$。

**证明。** 令 $k=(p-1)/2\ge2$。该系数是非零有理因子乘

$$
\sum_a\Delta_k(a)\,v_a,\qquad
v_a=\sum_m c_{a,m}m^{p-2}\in\mathbb Z.
$$

由引理 1，消项迫使每个 $v_a=0$。模 $p$ 后，Fermat 小定理给出

$$
\sum_{p\nmid m}c_{a,m}m^{-1}\equiv0\pmod p
\quad\hbox{对每个 }a. \tag{12}
$$

对 $p\nmid m$，(6) 和 (5) 说明根单位首项之 $p$ 次幂的模幂类指数正是 $-4N\sum c_{a,m}m^{-1}$。对 $p\mid m$，$(\eta e^{-t})^m=e^{-mt}$，其常数为 $e^{\kappa_{e_a}}$，已被 $4N$ 次幂消去，不贡献 Kummer 类。因此 (12) 恰好把所有模幂类指数消掉。证毕。

这解释了一个可能误判为“收尾”的现象：反修正后的模幂类确实可以变成零，但在这个范围内，消失来自修正算子的模 $p$ 退化，不能反推原调节子消失。

例如 $p=13$：$s=6$ 时权重为 $(132,-165,110,-44,10,-1)$，$\mu_6=77\equiv12\pmod{13}$；$s=7$ 时权重为 $(429,-572,429,-208,65,-12,1)$，$\mu_7=1716/7\equiv0\pmod{13}$。后者刚好开始消去 $t^{11}=t^{p-2}$ 项。若再除以 $\mu_7$ 把实周期系数归一为 1，最后一个本原权重会产生一个 $13$-进分母；不能在模 13 类群中将这个操作视作可逆整变换。

## 5. Kubert 跨分母改造也必须支付共振分母

这里直接检验更贴近 Milnor 的根单位分配操作，而非只缩放 $Q$。

对形式根单位符号，记 $\mathcal R_m[x]=m\sum_{u^m=x}[u]$。在有理 Bloch 空间中，分配关系保持权二类；本节的解析计算也可不借助该结构，直接由

$$
\sum_{u^m=x}\operatorname{Li}_s(u)=m^{1-s}\operatorname{Li}_s(x)
$$

验证。对 $s=2$，可在单位圆上使用绝对收敛级数；对非正整数 $s$，先在单位圆内求和，再利用有理函数恒等式延拓。于是 $\mathcal R_m$ 保持二重对数主项，却将第 $k$ 个正则系数乘以 $m^{2k}$。

### 定理 E：归一化 Kubert 修正的同一共振障碍

设 $p>3$，所有使用的 $m$ 均与 $p$ 互素，修正为有限有理线性组合 $\sum_m c_m\mathcal R_m$。若所有 $c_m$ 是 $p$-整的、$\sum_m c_m=1$，则它不能为任意非零原始整数向量 $q$ 消去 $t^{p-2}$ 项。

**证明。** 由引理 1，$b_{(p-1)/2}(q)\ne0$。消去该项要求 $\sum_m c_m m^{p-1}=0$。因 $p\nmid m$，模 $p$ 后左侧等于 $\sum_m c_m=1$，矛盾。证毕。

对支持 $m=1,\ldots,s$，有一个显式归一化修正：

$$
c_{s,m}=\frac{2(-1)^{m-1}(s!)^2}{(s-m)!(s+m)!}
=\frac{w_{s,m}}{m\mu_s}.
$$

Lagrange 插值在节点 $1^2,\ldots,s^2$ 取 0 点值，给出 $\sum_mc_{s,m}=1$ 和 $\sum_mc_{s,m}m^{2k}=0$（$1\le k<s$）。当 $s<p\le2s$，$c_{s,s}$ 的分母恰含 $p$；清分母必然重新引入被 $p$ 整除的总缩放。

例如 $s=7$ 的系数为 $(7/4,-7/6,7/12,-7/33,7/132,-7/858,1/1716)$，最后两项显式含分母 13。

如果允许使用 $m$ 被 $p$ 整除的精化，就会引入 $p$ 阶根单位，改变系数域和整 Bloch 类的边界清除条件；本定理没有覆盖该情况。尤其不能把有理 Bloch 分配式未经整性检查就当成模 $p$ 的可逆变换。

## 6. 全阶反修正的阶乘发散

定理 A 允许任意有限阶修正。能否令 $M\to\infty$，直接得到一个在 $Q=1$ 解析的完整修正因子？下列显式计算给出答案。

### 定理 F：规范反修正的最近 Borel 极点

设 $q\ne0$，令 $a_* =\min\{a\in I_N:q_a\ne0\}$，$A_*=4\pi^2a_*/N$。定义正则对数的形式 Borel 变换

$$
\mathcal B_q(\xi)=\sum_{k\ge1}\frac{b_k(q)}{(2k-2)!}\xi^{2k-2}.
$$

它在原点收敛，并有以下亚纯延拓：

$$
\mathcal B_q(\xi)=
-\frac{i}{4\pi^2}\sum_aq_a\sum_{m\ge1}\frac1{m^2}
\left[\cot\left(\theta_a+\frac{\xi}{4\pi m}\right)
+\cot\left(\theta_a-\frac{\xi}{4\pi m}\right)\right]. \tag{13}
$$

最近的两个极点为 $\pm A_*$，在 $A_*$ 处的留数为 $iq_{a_*}/\pi\ne0$。从而

$$
b_k(q)\sim-\frac{2iq_{a_*}}\pi\frac{(2k-2)!}{A_*^{2k-1}}
\qquad(k\to\infty). \tag{14}
$$

因此 $S_q(t)$ 的收敛半径为零，(3) 中完整的形式反修正 $\mathcal C_q(X)$ 的收敛半径也为零。

**证明。** 由 Bernoulli 数的 Euler 公式
$B_{2k}=(-1)^{k+1}2(2k)!\zeta(2k)/(2\pi)^{2k}$，并代入 $\Delta_k$ 的余切导数表达式，得到

$$
\frac{b_k(q)}{(2k-2)!}
=-\frac{i\zeta(2k)}{2\pi^2(4\pi)^{2k-2}}
\sum_aq_a\frac{\cot^{(2k-2)}(\theta_a)}{(2k-2)!}.
$$

将 $\zeta(2k)=\sum_{m\ge1}m^{-2k}$ 展开，并对余切取偶 Taylor 部分，即得 (13)。在避开余切极点的任意紧集上，大 $m$ 项由常数乘 $m^{-2}$ 控制，故该和局部正规收敛。

极点位于 $\xi=\pm4\pi m(\theta_a+n\pi)$。由于 $0<\theta_a<\pi/2$，最小绝对值的非零极点只能来自 $a=a_*$、$m=1$、$n=0$；其他有效 $a$ 均更大，其他 $m$ 或平移也给出更远的极点。$\cot(\theta_a-\xi/(4\pi))$ 在 $\xi=4\pi\theta_a$ 的留数为 $-4\pi$，代入 (13) 得 $iq_{a_*}/\pi$。偶性给出负极点处相反的留数。

从 (13) 减去这两个主部后，余下函数在半径严格大于 $A_*$ 的圆盘内解析。Cauchy 系数估计于是给出

$$
\frac{b_k(q)}{(2k-2)!}
=-\frac{2iq_{a_*}}{\pi A_*^{2k-1}}+O(R^{-2k+2})
$$

其中 $R>A_*$ 可取为小于下一个候选极点距离的任意固定数，故 (14) 成立。阶乘增长推出 $S_q$ 零收敛半径。

若 $\mathcal C_q(X)$ 在原点收敛，因为常数项为 1，它具有收敛的局部解析对数。形式对数唯一性给出 $\log\mathcal C_q(X)=-4NS_q(-\log(1+X))$；再作解析可逆代换 $X=e^{-t}-1$ 就迫使 $S_q(t)$ 收敛，矛盾。证毕。

### 后果与严格限制

在 $Q=1$ 邻域内，不存在常数项为 1 的普通解析函数，其 Taylor 系数能实现定理 A 的全部反修正。一个在该点正则的代数函数也不行。

这没有排除扇形上的 Borel 求和、非解析补全、带非平凡变换项的函数或 Habiro 形式级数。它排除的是“将有限阶多项式修正直接取极限，免费得到普通解析／模函数修正”的做法。全文没有为 $M\sim p$ 给出统一误差或全处高度净收益。

## 7. 与调节子文献的准确接点

CGZ [1] §7.3 的 Theorem 7.5 通过 Nahm 和的模性比较不同尖点，取得首项固定幂的代数下降；再使用模幂调节子单射性推出 Bloch 类为挠。定理 A 的有限阶径向消项没有提供这种模性。定理 B 表明其根单位首项仍有真实的 $p$ 次 Kummer 扩张，而定理 D、E 说明某些整性保持的强消项会把原模 $p$ 信息一并破坏。

GSWZ [3] 构造数域的 Habiro 环及由 $K_3(F)$ 编号的模；其元素是不同根单位附近的形式幂级数族，通过 Frobenius 和依赖 Bloch 类的修正进行算术粘合。本文只把它作为这些发散而有算术结构的展开的候选框架，尚未完成本构造的全部粘合条件。**属于一个由 Bloch 类编号的模，与该类或该模的扭曲已经平凡，是不同命题。**

新检索到的 Fang–Chen 预印本 [4] Theorem 1.1 将圆分 Iwasawa 伪测度的主部识别为 depleted Coleman 调节子的倍数；Corollary 1.2 给出相应局部 $K_3$ 实现。其 Theorem 1.3 允许经归一化精化控制有限的 Iwasawa 权变量喷射。这里的参数是权空间变量，不能与本文的径向 $t$ 系数混用；其消失条件也是 $p$-进调节子消失，尚未接成单个复嵌入的 Lobachevsky 周期消失。本轮核对了这些陈述和设定，未独立逐式审读整篇证明。

上一轮指定的 Ramakrishnan 1989 和 Milnor 1983 原件，本轮仍未取得完整可读正文。本文的 Kubert 计算为自身推导，不冒称引用了未读原文中的高度定理。

## 8. 最后定理仍缺在何处

对固定非零整数 $q$，要通过原模幂调节子完成反证，仍需在反设 $L_N(q)=0$ 下取得原始类的真正下降，例如存在固定 $m\ge1$ 和无限好素数 $p$，满足

$$
\alpha_p(q)^m\in F(\zeta_p),\qquad p\nmid m. \tag{15}
$$

由定理 B，(15) 会与次数恰为 $p$ 冲突。也可以转向另一构造，证明仓库加性逼近 $\beta_p$ 的分母理想净预算
$p\log(3+2\sqrt2)-\log N\mathfrak d(\beta_p)\to+\infty$。

**本文没有证明 (15)，没有证明该全处预算，也没有证明 Milnor B。** 有限阶修正、全阶形式发散和模 $p$ 共振共同缩小了可行改造的范围；不能把它们登记为最后定理已补齐。

后续接回仓库时，定理 A–F 可作为“构造与方法边界”新增证明稿。不得将一般分母状态或 $N=12$ 状态改成已证，也不得把 (15) 从待证条件移入已证定理列表。

## 9. 实际运行的检验与复现

执行环境：Python 3.13.5、SymPy 1.14.0、mpmath 1.3.0。可使用相容的较新版本，但本报告只记录上述实际环境。

| 文件 | 实际核验 | 类型 |
|---|---|---|
| `verify_exact.py` | $s=1,\ldots,64$；2016 条消失矩；6280 组素数／阶数共振；10 组有限域满秩检测矩阵；450 次逆特征核验 | 精确有限代数检验 |
| `verify_kubert.py` | 64 阶归一化权重；2016 条偶次矩；1686 组素数／阶数分母检查 | 精确有理数检验 |
| `polynomial_repair.py` | $N=12,q=(1,-1)$ 的六阶反修正全部系数 | 精确符号检验 |
| `diagnostics.py` | 18 组滤波渐近；5 组最近 Borel 极点系数增长比较；15 组根单位首项幂恒等式 | 90 位浮点诊断 |

有限域检测覆盖 $(N,p)=(5,11),(5,31),(8,17),(8,41),(12,13),(12,37),(15,31),(15,61),(16,17),(16,97)$。其矩阵秩依次为 $2,2,2,2,2,2,4,4,4,4$。检测器在分裂素数处计算实际循环单位的剩余幂类，所证结论仅限这些有限输入。

浮点诊断的 15 个首项幂恒等式最大绝对差约为 $6.21\times10^{-86}$。$N=12,q=(1,-1)$ 在 $k=10,20,40$ 时，实际 $b_k$ 与 (14) 最近极点预测的比值分别约为 $1.00000095396$、$1.00000000000090949$、$1+8.27\times10^{-25}$。这些数据是诊断，不作为任何无限阶命题的证明。

```bash
python verify_exact.py
python verify_kubert.py
python polynomial_repair.py
python diagnostics.py
```

各脚本写入同目录 JSON。代码不访问网络、不修改仓库、不声称完成 Milnor B。无限阶论证在正文给出，有限检验不能替代它们的独立审稿。

## 文献与核查边界

[1] F. Calegari, S. Garoufalidis, D. Zagier, *Bloch groups, algebraic K-theory, units, and Nahm’s conjecture*, arXiv:1712.04887v3。核对 Theorem 1.2、式 (6)–(8)、Corollary 7.2、Theorem 7.5 及其证明；PDF 第 3、36、40 页。https://arxiv.org/pdf/1712.04887v3

[2] W. D. Neumann, J. Yang, *Rationality problems for K-theory and Chern–Simons invariants of hyperbolic 3-manifolds*, arXiv:math/9712225。使用 §4 的根单位基和单嵌入 regulator 讨论。https://arxiv.org/pdf/math/9712225

[3] S. Garoufalidis, P. Scholze, C. Wheeler, D. Zagier, *The Habiro ring of a number field*, arXiv:2412.04241v2，修订于 2025-08-27。核对引言、§1.5 的带类编号模、§3.1–3.2 的局部 regulator 及粘合设定、§4.7 的模性讨论；未完整审读全篇。https://arxiv.org/html/2412.04241v2

[4] H. Fang, Z. Chen, *Bloch-regulator Principal Parts of Cyclotomic Iwasawa Pseudomeasures*, arXiv:2608.29587v1，2026-08-30。核对引言 Theorem 1.1、Corollary 1.2、Theorem 1.3 与参数约定；未独立审读全篇证明，未作为定理 A–F 的证明前提。https://arxiv.org/html/2608.29587v1

[5] 上一轮生成的 `RESEARCH_NOTE_ZH.md`，2026-09-25。用于承接问题和已有失败接法；本文的修正构造、Kummer 首项公式、共振论证、Borel 计算均写出独立推导，不以此前数值为前提。

[6] `proffitteoy/Lobachevsky`，`docs/research-main-direction-action.md`，访问日期 2026-09-25。用于核对项目验收条件；本轮未更改远程内容。https://github.com/proffitteoy/Lobachevsky
