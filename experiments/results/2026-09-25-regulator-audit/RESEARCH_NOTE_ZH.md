# Lobachevsky 最后算术缺口：regulator 文献核查与两项路线筛选

日期：2026-09-25。

**状态：本报告没有证明 Milnor B，也没有证明当前 Chebyshev 族所缺的全处分母估计。** 本次工作核对实际可读的原始研究论文，整理了模幂调节子的一种成功收尾机制，并对仓库标准单位和一个直接的奇 q-乘积提升作了数学推导。没有修改远程仓库。

## 1. 来源与阅读边界

### 1.1 本轮逐页核对的研究论文

- **[NY]** Walter D. Neumann, Jun Yang, *Rationality problems for K-theory and Chern–Simons invariants of hyperbolic 3-manifolds*, arXiv:math/9712225。本文使用其 §4，PDF 第 9–10 页，及 §2 的 Borel regulator 结论。特别是 §4 的根单位基说明、Conjecture 4.1 和 Proposition 4.3。
- **[G]** Alexander Goncharov, *Volumes of hyperbolic manifolds and mixed Tate motives*, arXiv:alg-geom/9601021v3。本文核对 PDF 第 13 页、页内编号 12 的 Conjecture 2.8；它明确指向 Ramakrishnan [R] 的 7.1.2。
- **[CGZ]** Frank Calegari, Stavros Garoufalidis, Don Zagier, *Bloch groups, algebraic K-theory, units, and Nahm’s conjecture*, arXiv:1712.04887v3，2021-04-06 修订。核对 Theorem 1.2、式 (7)–(8)、Corollary 7.2、Theorem 7.5 及其证明。PDF 第 3、36–37、40 页。

### 1.2 用户指定老文献的访问状态

- **[R]** Dinakar Ramakrishnan, *Regulators, algebraic cycles, and values of L-functions*, Contemporary Mathematics 83 (1989), 183–310，DOI: 10.1090/conm/083/991982。本轮未取得完整可读原件；对 7.1.2 的定位来自 [G] 的明确引用，对权二及 CM 情形的数学内容由 [NY] 交叉核实。不能据此宣称完整审读了 [R] §7.1，亦不能声称已排查全节中所有高度论内容。
- **[M]** John Milnor, *On polylogarithms, Hurwitz zeta functions, and the Kubert identities*, L’Enseignement Mathématique 29 (1983), 281–322，DOI: 10.5169/seals-52983。本轮取得 E-Periodica 卷目录，定位 §5 “Universal Kubert functions”，印刷页 294；§6 “On Q-linear relations”，印刷页 300；Appendix 3 “Volume and the Dehn invariant in hyperbolic 3-space”，印刷页 315。正文下载没有成功；下文的 Kubert 公式是直接推导，不冒充对该文定理的逐字复述。

### 1.3 仓库核对范围

读取了 `docs/GLOBAL_CYCLOTOMIC_CURRENT_STATE.md`、`history/submissions/2026-09-25/FOLLOWUP_BLOCKER_AUDIT_ZH_READABLE.md` 及 `history/submissions/2026-09-24/CHARACTER_REGULATOR_RESULTS_ZH.md`。仓库区分“提交稿给出证明”和“已独立审稿”；本报告保留这一界线。下面涉及标准单位的两个筛选推导给出自身论证，不依赖有限实验宣称全阶结果。

## 2. 三个逻辑层次应当分开

取 $N\ge3$、$F=\mathbb Q(\zeta_N)$、$I_N=\{a:0<a<N/2,(a,N)=1\}$、$r=\varphi(N)/2$，并定义 $L_N(q)=\sum_{a\in I_N}q_a\Lambda(\pi a/N)$。

**形式层。** Kubert 分配恒等式和奇偶对称给出已知关系，可以用于组织有理符号空间与跨分母映射。

**周期层。** 令 $x(q)=\sum_aq_a[\zeta_N^a]\in B(F)\otimes\mathbb Q$。根单位符号构成该有理 Bloch 空间的基，且 $D(\zeta_N^a)=2\Lambda(\pi a/N)$。[NY] §4 因而直接将 Milnor B 解释为固定嵌入下 $D:B(F)\otimes\mathbb Q\to\mathbb R$ 的单射性。在圆分域这一 CM 情形，[NY] Proposition 4.3 又将它与该域、该嵌入上的复 Bloch regulator 单射性联系起来。不能把“所有圆分域的权二特例”扩大成“任意域、任意权的完整 Ramakrishnan 猜想”。

**指定逼近层。** 仓库的 $D_p(q)^r(3+2\sqrt2)^{-p}\to0$ 是某一代数逼近族的充分收尾条件。周期映射单射本身没有在已核对的材料中附带这个具体分母增长上界；这里没有建立逆向蕴含。

Borel 的全部嵌入 regulator 非退化控制完整向量。仅取向量的一个实坐标时，其在有理 Bloch 空间上的核仍需研究；不能对未知数值周期关系免费施加 Galois 自同构。

## 3. Kubert 恒等式的直接核验

记 $f(x)=\Lambda(\pi x)=\frac12\sum_{n\ge1}\sin(2\pi nx)/n^2$。级数绝对收敛，故可交换有限和与级数。对正整数 $m$，单位根正交性给出

$$
\sum_{j=0}^{m-1}f\left(\frac{x+j}{m}\right)
=\frac{1}{2m}\sum_{k\ge1}\frac{\sin(2\pi kx)}{k^2}
=\frac1m f(x).
$$

因此权二分配关系为 $f(x)=m\sum_{j=0}^{m-1}f((x+j)/m)$，另有 $f(-x)=-f(x)$。它们产生真实数值恒等式；要证明这些关系已穷尽某个有理点值空间的关系，还需证明相应求值映射没有额外核。不能由公式的正确性跳过这一步。

阅读 [M] §5–6 时应专门核对：形式商的维数、特定求值映射、已证定理和猜想的各自量词；Hurwitz zeta 值与多重对数值之间若使用 Fourier 变换，还必须检查变换的系数域，不能自动将代数系数变换当成有理关系的等价变换。

## 4. 将全处预算写成精确的分母理想条件

本节采用仓库固定实数域 $K$，$[K:\mathbb Q]=r$ 的代数逼近 $\beta_p=q\cdot b_p\ne0$。在反设 $L_N(q)=0$ 下，有指定嵌入 $\sigma_0$ 上的 $|\sigma_0\beta_p|\le C_q\rho^{-p}$，其中 $\rho=3+2\sqrt2$；其余嵌入有界。

定义分母理想与有限处成本

$$
\mathfrak d(\beta)=\prod_{\mathfrak l}\mathfrak l^{\max(0,-v_{\mathfrak l}(\beta))},
\qquad H_{\mathrm{fin}}(\beta)=\log N\mathfrak d(\beta).
$$

写主分式理想 $(\beta)=\mathfrak a/\mathfrak d$，其中 $\mathfrak a,\mathfrak d$ 是互素整理想，则 $|N_{K/\mathbb Q}\beta|=N\mathfrak a/N\mathfrak d$，且非零整理想满足 $N\mathfrak a\ge1$。因此

$$
1\le N\mathfrak d(\beta_p)\,|N_{K/\mathbb Q}\beta_p|
\le C_q\exp\bigl(H_{\mathrm{fin}}(\beta_p)-p\log\rho\bigr).
$$

足够的精确验收条件是沿同一无限素数子列

$$
p\log\rho-H_{\mathrm{fin}}(\beta_p)\longrightarrow+\infty.
$$

若正整数 $D_p$ 清除分母，则 $N\mathfrak d(\beta_p)\le D_p^r$，所以仓库的共同整数分母条件蕴含此条件，但后者可能更精细。表达“低于临界斜率”时，应明确给出趋于无穷的正余量，或严格的渐近斜率差；孤立的“减去 $o(p)$”没有自行保证余量趋于无穷。

所有 $p$ 上方素理想的赋值恰为 $-2$，在不分歧好素数处贡献 $2r\log p$。这只是对数阶的一部分；真正需要核对的是其余全部有限处的总和。

## 5. CGZ 文献里确实完成过的收尾方式

[CGZ] Theorem 1.2 对排除有限坏因子的 $p$ 给出单射 $R_{\zeta_p}:B(F)/pB(F)\to F(\zeta_p)^\times/F(\zeta_p)^{\times p}$，像属于逆圆分特征部分，并可由单位代表。

同文 §7.3 的成功案例额外使用了 Nahm 和的**模性**。由不同尖点渐近的比较，渐近首项的某个固定幂次下降到 $F(\zeta_n)$；Corollary 7.2 将这一事实变成模 $n$ 幂调节子类的固定幂次为平凡。然后才用有限生成性与模幂调节子单射性推出 Bloch 类为挠。这里的输入远强于指定实数处的渐近有界，且依赖其特定 Nahm 和与模性条件。

对我们的固定整 Bloch 类 $x$，一种可以替代高度法的**未证目标**是：

$$
D_{\sigma_0}(x)=0
\quad\Longrightarrow\quad
R_{\zeta_p}(x)^m=1
\quad(p\in\mathcal P_x,\ |\mathcal P_x|=\infty).
$$

其中要求存在固定的 $m\ge1$ 和无限好素数集合 $\mathcal P_x$；$m$ 不随 $p$ 改变。排除整 Bloch 群挠部分的阶与 $m$ 的素因子，单射性迫使自由部分的固定坐标被无限多个不同素数整除，从而 $x$ 有理化后为零。反向由有理类为零立即得到。因此，在当前圆分 Bloch 空间中，这是一项等价重述；其价值在于给出可研究的有限模幂接口，尚未降低原命题的逻辑强度。

等价地，若 $u_p$ 代表该模幂类、$\alpha_p^p=u_p$，可尝试在周期为零的条件下证明 $\alpha_p^m\in F(\zeta_p)$。当 $(m,p)=1$，Bezout 等式会推出 $\alpha_p\in F(\zeta_p)$。真正缺的是迫使这种下降的独立结构；已有模幂单射定理没有提供它。

## 6. 路线筛选一：标准单位的高度至少线性增长

### 命题

采用仓库定义。对 $p>3$、$p\equiv1\pmod N$，令 $\eta=\zeta_p$、$E_p=\mathbb Q(\zeta_N,\eta)$，并置

$$
D_{p,a}=\prod_{k=1}^{p-1}(1-\zeta_N^a\eta^k)^k,
\quad U_{p,a}=\frac{D_{p,a}}{D_{p,-a}},
\quad B_a=(1-\zeta_N^a)(1-\zeta_N^{-a}),
$$

$$
V_p(q)=\left(\prod_aU_{p,a}^{q_a}\right)^{2N}
\prod_a B_a^{-(N-2a)pq_a}.
$$

设完整 Lobachevsky 评价矩阵 $M_N=(\Lambda(\pi ab/N))_{a,b\in I_N}$ 非奇异。则存在 $c_N>0$ 和阈值 $p_0(N)$，使全部允许的 $p\ge p_0(N)$ 及全部 $q\in\mathbb Z^r\setminus\{0\}$ 满足

$$
h(V_p(q))\ge c_N p\|q\|_2.
$$

$h$ 为绝对对数 Weil 高度。完整矩阵的非奇异性属于已有全部嵌入 regulator 结果，不需要假设单嵌入的 Milnor B。

### 证明

**第一步，正实对数。** 对本原 $N$ 次根 $x$，有 $\prod_{k=1}^{p-1}(1-x\eta^k)=(1-x^p)/(1-x)=1$。将 $k$ 换为 $p-k$，得 $D_{\eta^{-1}}(x)=D_\eta(x)^{-1}$，从而 $U_{p,a}=|D_{p,a}|^2>0$。

对 $0<x<1$、$x\in N^{-1}\mathbb Z$，因此有

$$
\log U_p(e^{2\pi ix})
=2p^2\frac1p\sum_{k=1}^{p-1}\frac{k}{p}
\log|1-e^{2\pi i(x+k/p)}|.
$$

被积函数只有一个对数奇点。由于 $p\equiv1\pmod N$，奇点到任一网格点的距离至少为 $1/(Np)$。分离包含奇点的网格区间，在其外用导数 $O_N(1+|t-(1-x)|^{-1})$ 控制求积误差；近奇点区间的积分与离散项都是 $O_N((\log p)/p)$。这给出上述 Riemann 和相对积分的误差 $O_N((\log p)/p)$。

用 Abel 阻尼后积分 Fourier 级数并取极限，可得

$$
\int_0^1 t\log|1-e^{2\pi i(x+t)}|\,dt
=-\frac1\pi\Lambda(\pi x).
$$

于是 $\log U_p(e^{2\pi ix})=-(2p^2/\pi)\Lambda(\pi x)+O_N(p\log p)$。

**第二步，所有固定 $N$ 方向的共轭。** 令 $\sigma_b$ 把 $\zeta_N$ 送到 $\zeta_N^b$ 并固定 $\eta$。由中国剩余定理，这确为 $E_p$ 的自同构。定义 $L_b(q)=\sum_aq_a\Lambda(\pi ab/N)$。归一化因子只贡献 $O_N(p\|q\|_2)$，所以一致地有

$$
\log|\sigma_b V_p(q)|
=-\frac{4N}{\pi}p^2L_b(q)+O_N(p\log p\,\|q\|_2).
$$

$M_N$ 非奇异，令其最小奇异值为 $s_N>0$，则某个 $b\in I_N$ 满足 $|L_b(q)|\ge s_N\|q\|_2/\sqrt r$。又 $L_{-b}(q)=-L_b(q)$，故在 $b,-b$ 中可选一个，使其主项为正。所有误差常数仅依赖 $N$，取充分大的 $p$，有

$$
\log^+|\sigma_bV_p(q)|
\ge\frac{2Ns_N}{\pi\sqrt r}p^2\|q\|_2.
$$

**第三步，高度公式。** $[E_p:\mathbb Q]=\varphi(N)(p-1)=2r(p-1)$。高度公式中各项非负，因此仅保留上述一个 Archimedean 项，就有

$$
h(V_p(q))\ge\frac{Ns_N}{\pi r^{3/2}}\frac{p^2}{p-1}\|q\|_2
\ge\frac{Ns_N}{\pi r^{3/2}}p\|q\|_2.
$$

命题得证。

### 意义与边界

即使反设某个固定 $L_N(q)=0$，全部共轭矩阵仍非退化，其余共轭足以使这个标准代表具有上述大高度。因而不能期待“该实周期为零直接使 $h(V_p(q))=o(p)$”作为便宜的中间结论。任何能在反设下证明这种高度上界的论证，本身已承担全部实质性突破。

这不否定标准单位上的更细分离不等式，也不否定固定次数域中的加性逼近 $\beta_p$ 有特殊分母消去。$V_p$ 与 $\beta_p$ 是两类对象，不能混用高度预算。

## 7. 路线筛选二：直接奇 q-乘积不能满足所需的模性

这是对“将圆分周期放入 q-级数，再照用 CGZ §7.3”的一个最直接构造的检验，不排除更复杂的量子模形式或向量值组合。

### 构造与渐近

设 $Q=e^{-t}$、$t>0$，取

$$
Z_q(t)=\prod_{a\in I_N}
\left(\frac{(\zeta_N^a Q;Q)_\infty}
{(\zeta_N^{-a} Q;Q)_\infty}\right)^{q_a},
\qquad (z;Q)_\infty=\prod_{j\ge0}(1-zQ^j).
$$

沿正实 $t$ 有 $|Z_q(t)|=1$。以逐因子连续对数定义 $\log Z_q$。对 $x\ne1$、$|x|=1$，Euler–Maclaurin 作用于 $f_x(u)=\log(1-xe^{-u})$，给出

$$
\log(xe^{-t};e^{-t})_\infty
=-\frac{\operatorname{Li}_2(x)}t
-\frac12\log(1-x)
-\frac{t}{12}\frac{x}{1-x}+O_x(t^3).
$$

为保证余项阶数，可将 Euler–Maclaurin 展开保留至三阶项后，把这一项并入 $O(t^3)$；所有所需导数在 $[0,\infty)$ 上可积。相减得到

$$
\log Z_q(t)
=-\frac{4i}{t}L_N(q)+\kappa_q
-\frac{it}{12}C_N(q)+O_{N,q}(t^3),
\qquad C_N(q)=\sum_aq_a\cot(\pi a/N).
$$

其中 $\kappa_q=-\frac12\sum_aq_a(\log(1-\zeta_N^a)-\log(1-\zeta_N^{-a}))$，且 $e^{\kappa_q}$ 为根单位。线性项来自 $(1+x)/(1-x)=i\cot(\pi a/N)$。

### 模性禁阻

将 $Q=e^{2\pi i\tau}$ 看作上半平面的参数。假设上述乘积是某个有限指标子群的权零模函数，且在尖点亚纯。在尖点 $0$、某个宽度 $w>0$ 下，它沿 $\tau=it/(2\pi)$ 具有关于 $e^{-4\pi^2/(wt)}$ 的 Laurent 展开。

其模长恒为 $1$，故首项次数只能是零，且它必须收敛到一个非零常数，误差为指数小量。上式首先迫使 $L_N(q)=0$，否则 $e^{-4iL_N(q)/t}$ 没有极限。接着必须有 $C_N(q)=0$，否则存在非零的一阶 $t$ 修正，不能是指数小量。

原始半周期余切值在 $\mathbb Q$ 上线性无关，故 $C_N(q)=0$ 迫使 $q=0$。这可由奇特征对余切评价矩阵的对角化及 $L(1,\chi)\ne0$ 得到；仓库角色报告 §5.1 也给出该代数论证。于是对任何非零整向量 $q$，这一直接奇乘积都不具有上述权零模性。

**这没有证明 $L_N(q)\ne0$。** 即使它等于零，非零余切修正仍可使乘积非模。结论只排除了最直接套用 CGZ 的那个函数候选。若加入有理实数次幂前因子 $Q^\lambda$，新增的一阶项是实数 $-\lambda t$，也不能抵消纯虚的非零余切项。

## 8. 研究目标的调整

值得主攻的对象是固定 Bloch 类在不同实现之间的约束：从一个复/实周期的消失，导出标准算术首项的固定幂下降、模幂类消失，或者加性逼近的分母理想净预算。应保留三个不同的验收条件：

1. 指定 Chebyshev 加性逼近：证明 $p\log\rho-H_{\mathrm{fin}}(\beta_p)\to+\infty$；这里必须计算全体有限处。
2. 模幂调节子：找到能迫使固定幂次下降的额外结构；不能只引用模幂单射性。
3. 更丰富的解析提升：必须解释如何处理上节暴露的余切及更高修正项。单个周期主项消失没有给出模性。

本轮得到的进展是定位一项真正成功过的跨实现收尾机制，并排除了两个具体的直接接法。未证核心依旧保留；Ramakrishnan [R] 和 Milnor [M] 的完整原件仍需补齐，尤其不可将本次间接定位写成“已完整核对原文”。

## 9. 可复核材料

`diagnostics.py` 仅作浮点数值诊断，`DIAGNOSTICS.json` 保存本次实际输出。它验证奇乘积展开误差与 $t^3$ 相容，并计算 $N=12$、$q=(1,-1)$ 的标准单位全部嵌入高度。所测向量没有被假定为实关系；数值不能证明任何无限量词。

核心数学结论及其证明均在 §§4、6、7，有限诊断不作为证明输入。

## 文献入口

- [NY] https://arxiv.org/pdf/math/9712225
- [G] https://arxiv.org/pdf/alg-geom/9601021
- [CGZ] https://arxiv.org/pdf/1712.04887
- [R] DOI: 10.1090/conm/083/991982
- [M] DOI: 10.5169/seals-52983
