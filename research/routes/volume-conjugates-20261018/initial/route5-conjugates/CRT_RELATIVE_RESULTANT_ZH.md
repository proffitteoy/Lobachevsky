# 同域位移滤波：实际差值的 CRT 相对结果式

日期：2026-10-18。独立推导，依据项目 c1415b6 的体积报告第 3.2、4.4 节。本文不把指定实周期的零关系运输到其他嵌入，不主张已经证明 Milnor 猜想。

## 1. 固定对象和合法子列

固定偶数 \(N\)、\(n=2^s\ge2\)、整数方向 \(q\ne0\)。令 \(e_a=aq_a\)，\(w_r\) 为原报告的本原整权，\(t_r=r/(2n)\)，\(M=2nN\)。考虑原报告合法子列中的更强同余子列

\[
p>\max I_N,\qquad p\equiv1\pmod M.
\]

定义

\[
K=\mathbb Q(\zeta_M)^+,\quad L=\mathbb Q(\zeta_{Mp})^+,
\quad \gamma_p=\Gamma_{n-1,p},\quad\gamma_0=\Gamma_{n-1,1}.
\]

那么 \([L:K]=p-1\)。本节所有范数均为实际数域范数；扩域次数仍须计入。

## 2. 每个节点的非中央单位都有相对范数一

设 \(\xi=\zeta_{Mp}\)、\(\eta=\xi^p=\zeta_M\)。为每个 \(a,r\) 定义带重数的指数集合

\[
T_r=\{2nk+r:0\le k<p\}\sqcup
\{2nk+2n-r:0\le k<p\}.
\]

恰有两个中央指数被 \(p\) 整除，分别为 \(pr,p(2n-r)\)。当 \(r=n\) 时两个中央指数相同，重数为二。删去它们得到 \(T'_r\)。原来的正弦公式给出精确身份

\[
u_{a,r}:=\frac{F_{p,a}(t_r)}{F_{1,a}(t_r)}
=\prod_{t\in T'_r}(1-\xi^{at}). \tag{1}
\]

这里相位确实为一：正弦乘积的相位比为

\[
(-1)^{p-1}\exp(-i\pi a(p-1)/N)=1,
\]

因为 \(p-1\) 是 \(2nN\) 的倍数。等式 (1) 因此在实域 \(L\) 中成立，而非仅在绝对值意义下成立。

对任意 \(t\in T'_r\)，有 \(p\nmid at\)、\(M\nmid at\)。第二点来自 \((a,M)=1\) 及 \(t\equiv\pm r\pmod{2n}\)。在完整圆分域之间取相对范数，直接乘过全部 \(p\)-共轭：

\[
N_{\mathbb Q(\xi)/\mathbb Q(\eta)}(1-\xi^{at})
=\frac{1-\eta^{at}}{1-\eta^{p^{-1}at}}=1. \tag{2}
\]

其中 \(p^{-1}\equiv1\pmod M\)。各弦都是单位。完整圆分域的相对自同构限制到 \(L\) 后，恰好给出 \(L/K\) 的全部相对自同构，故

\[
u_{a,r}\in\mathcal O_L^\times,\qquad
N_{L/K}(u_{a,r})=1. \tag{3}
\]

因此不仅总体的单位比值具有相对范数一，每个节点的实际非中央单位也具有这一性质。

## 3. 真正作用于 \(\gamma_p-1\) 的固定域下降

选取原报告给出的 \(\varepsilon\in\{1,-1\}\)，使

\[
Z_p=\gamma_p^\varepsilon\in\mathcal O_L,
\qquad Z_0=\gamma_0^\varepsilon\in\mathcal O_K.
\]

记 \(E_{a,r}=\varepsilon e_aw_r\)，并定义

\[
A_p=\prod_{a,r}u_{a,r}^{\max(E_{a,r},0)},
\qquad B_p=\prod_{a,r}u_{a,r}^{\max(-E_{a,r},0)}.
\]

于是 \(A_p,B_p\in\mathcal O_L^\times\)，两者的相对范数均为一，且

\[
Z_p=Z_0\frac{A_p}{B_p},\qquad
\boxed{N_{L/K}(Z_p-1)=N_{L/K}(Z_0A_p-B_p).} \tag{4}
\]

右侧被取范数的元素已是代数整数。公式 (4) 实际处理了减一之后的对象；它没有把 \(N(Z_p-1)\) 错写成 \(NZ_p-1\)。不过它也说明，原来的相对范数一关系只决定了两端的乘积，尚未决定两端之差的全部相对共轭。

## 4. 显式 CRT 多项式和结果式

令 \(\rho=\zeta_p=\xi^M\)、\(d=(1-p)/M\)，则 \(\xi=\eta\rho^d\)。定义

\[
U_{a,r,p}(X)=\prod_{t\in T'_r}
\left(1-\eta^{at}X^{[dat]_p}\right)\in\mathcal O_{\mathbb Q(\eta)}[X], \tag{5}
\]

其中 \([dat]_p\in\{1,\ldots,p-1\}\) 为最小正剩余。于是 \(U_{a,r,p}(\rho)=u_{a,r}\)。按第 3 节的正负指数分别相乘，得到 \(A_p(X),B_p(X)\)，并置

\[
G_p(X)=Z_0A_p(X)-B_p(X).
\]

每一个非中央因子的相对范数都为一，所以

\[
\operatorname{Res}(\Phi_p,A_p)=
\operatorname{Res}(\Phi_p,B_p)=1.
\]

最终得到可直接精算的差值身份

\[
\boxed{
R_p:=N_{L/K}(Z_p-1)
=\operatorname{Res}_X(\Phi_p(X),G_p(X))\in\mathcal O_K.
} \tag{6}
\]

结果式虽然用完整基准圆分域的系数书写，值确实位于实子域 \(K\)。全范数为 \(N_{K/\mathbb Q}(R_p)\)。这给出了实际的 CRT 纤维算法；没有得到 \(R_p\) 的小量上界。

## 5. 实际结果式的模 \(p\) 约束

设 \(C=(p-1)/N\)，并定义固定的圆分整数

\[
\Delta_{a,r}=2-\zeta_{2n}^{ar}-\zeta_{2n}^{-ar},\qquad
V_\pm=\prod_{a,r}\Delta_{a,r}^{\max(\pm E_{a,r},0)}.
\]

则有精确的多项式评价

\[
\boxed{U_{a,r,p}(1)=\Delta_{a,r}^{C},\qquad
G_p(1)=Z_0V_+^{C}-V_-^{C}.} \tag{7}
\]

证明时按 \(k\pmod N\) 分组。每条长度 \(p\) 的序列中，零剩余类多出现一次；被删除的中央下标满足 \(k_c\equiv0\pmod N\)，恰好删去这一次。其余每个剩余类出现 \(C\) 次。随后使用 \(N\) 次根的完整乘积恒等式即可。

在特征 \(p\) 中 \(\Phi_p(X)=(X-1)^{p-1}\)，从而

\[
R_p\equiv (Z_0V_+^C-V_-^C)^{p-1}\pmod{p\mathcal O_{\mathbb Q(\eta)}}. \tag{8}
\]

由于 \(p\equiv1\pmod M\)，\(p\) 在基准圆分域完全分裂。所有 \(\Delta_{a,r}\) 都是 \(p\)-单位。若

\[
p\nmid N_{K/\mathbb Q}(Z_0^N-1), \tag{9}
\]

那么 (8) 的括号在每个 \(p\)-剩余域中均非零：如果括号为零，令 \(V=V_+/V_-\)，则 \(Z_0V^C=1\)，取 \(N\) 次方并用 \(V^{p-1}=1\) 就会推出 \(Z_0^N=1\)，与 (9) 矛盾。因此

\[
\boxed{R_p\equiv1\pmod{p\mathcal O_K},\qquad
N_{L/\mathbb Q}(Z_p-1)\equiv1\pmod p.} \tag{10}
\]

若 \(Z_0\ne1\)，则 \(Z_0>0\) 保证 \(Z_0^N-1\ne0\)，对固定 \(n,q\) 条件 (9) 只排除有限多个素数。在原报告的关系假设、\(n\ge L_0\) 下，\(Z_0\ne1\) 已由增长阶非零定理在 \(m=1\) 给出。

特别地，对这些素数，实际的有符号整数范数或等于 \(1\)，或绝对值至少为 \(p-1\)。这是一条实际算术约束，不是所需的上界。它没有排除范数恰为 \(1\) 的可能性，也不证明原猜想。

## 6. 倒数配对本身仍不够：可完全计算的对照

取整数 \(s\ge2\)、\(t=s+1\)，令

\[
a=s+\sqrt{s^2-1},\quad b=t+\sqrt{t^2-1},\quad u=a/b.
\]

\(u\) 是双二次数域内的全正单位。该域确有次数四，因为两个根号各自非平方，且

\[
(s^2-1)(t^2-1)=(s^2+s-1)^2-1
\]

严格位于相邻平方数之间。全部共轭为

\[
u,\quad u^{-1},\quad ab,\quad (ab)^{-1}.
\]

指定嵌入中 \(u-1\sim-1/s\)，倒数配对给相对范数一。但直接计算得到

\[
\begin{aligned}
N(u-1)
&=(2-u-u^{-1})(2-ab-(ab)^{-1})\\
&=(2-2st)^2-4(s^2-1)(t^2-1)\\
&=4(s-t)^2=4.
\end{aligned}
\]

这一例子没有被用作实际 \(\Gamma\) 的反例。它只精确表明，全正、单位、指定嵌入趋于一、相对范数一、甚至精确倒数配对这些条件，合在一起仍不蕴含差值的全共轭乘积小于一。

## 7. 数学结论的范围

已得到：每节点的相对范数一；真正差值的固定域结果式；全部有限处继续合法；该结果式的实际模 \(p\) 约束。

尚未得到：式 (6) 在每个基准嵌入上的联合上界，或在关系假设下足以令完整范数小于一的估计。这里没有把“用结果式重写难点”登记成已闭合证明。真正新增的可复用内容是可逐个有限域、逐个 CRT 纤维精算的显式对象，以及 (7)—(10) 的额外约束。

## 8. 与新平方根辅助数合并

算术审查另已证明本原权的非中央项被四整除，并构造同域整数 \(Y_p\)，满足 \(Y_p^2=Z_p\) 且指定嵌入中 \(Y_p>0\)。沿用该构造的记号

\[
C_m=(\sqrt2)^{-S}\prod_aP_m(\theta_a)^{e_a},\qquad
Y_m=\left(C_m^{w_n}\prod_{r<n}\alpha_m(t_r)^{w_r/2}\right)^\varepsilon.
\]

这里 \(Y_0\) 表示 \(m=1\) 的基准值，因而 \(Y_0^2=Z_0\)。并不假设 \(Y_m\) 在其它嵌入为正。

基准值确实满足 \(Y_0\in\mathcal O_K\)：\(4N\mid M\)、\(8\mid M\) 保证所有中点正弦及 \(\sqrt2\) 属于 \(K\)，非中央半权为整数，故 \(Y_0\in K\)；再由 \(Y_0^2=Z_0\in\mathcal O_K\) 得整性。

在本节更强同余 \(p\equiv1\pmod M\) 下，单个中点乘积也有精确无相位单位身份

\[
v_{a,p}:=\frac{P_p(\theta_a)}{P_1(\theta_a)}
=\prod_{\substack{1\le k\le p\\2k-1\ne p}}
(1-\xi^{na(2k-1)}),\qquad N_{L/K}(v_{a,p})=1. \tag{11}
\]

相位比为 \(i^{p-1}\exp(-i\pi a(p-1)/(2N))=1\)，因为 \(n\ge2\) 为二次幂且 \(N\) 偶。单弦的基准根阶含二因子，且非中央根阶另含 \(p\)，所以它们都是单位。其相对范数再次由 \(p\equiv1\pmod M\) 直接给出一。

定义中点 CRT 多项式

\[
H_{a,p}(X)=\prod_{\substack{1\le k\le p\\2k-1\ne p}}
\left(1-\eta^{na(2k-1)}X^{[dna(2k-1)]_p}\right). \tag{12}
\]

它满足 \(H_{a,p}(\rho)=v_{a,p}\)、\(\operatorname{Res}(\Phi_p,H_{a,p})=1\)，并且

\[
\boxed{H_{a,p}(1)=2^{(p-1)/N}.} \tag{13}
\]

式 (13) 同样按 \(k\pmod N\) 分组，利用
\(\prod_{j=0}^{N-1}(1-\zeta_{2N}^{a(2j+1)})=2\)。

按整数指数

\[
\varepsilon e_aw_n\quad\hbox{作用于 }H_{a,p},
\qquad
\varepsilon e_aw_r/2\quad\hbox{作用于 }U_{a,r,p}\ (r<n)
\]

分成正负两部分，得到显式多项式 \(A_{Y,p},B_{Y,p}\)。两者在 \(\rho\) 的值都是相对范数一的单位，且

\[
Y_p=Y_0\frac{A_{Y,p}(\rho)}{B_{Y,p}(\rho)},\qquad
\boxed{
N_{L/K}(Y_p\mp1)
=\operatorname{Res}\bigl(\Phi_p,Y_0A_{Y,p}\mp B_{Y,p}\bigr).
} \tag{14}
\]

两个结果式均无遗漏分母。由 (7)、(13)，\(A_{Y,p}(1)/B_{Y,p}(1)\) 是某个固定基准圆分数的 \(C=(p-1)/N\) 次幂。由于 \(N\) 为偶数，同第 5 节的推导还给：

\[
\boxed{
p\nmid N_{K/\mathbb Q}(Y_0^N-1)
\quad\Longrightarrow\quad
N_{L/\mathbb Q}(Y_p-1)\equiv
N_{L/\mathbb Q}(Y_p+1)\equiv1\pmod p.
} \tag{15}
\]

因 \(Y_0^N=Z_0^{N/2}\)，这里的有限排除集可用已经给定的 \(Z_0\) 精算。当原关系假设和非零阈值成立时，\(Y_0>0\)、\(Y_0\ne1\)，所以对固定 \(n,q\) 仍只排除有限多个素数。

式 (14) 把新增的半高度辅助数接入了实际的固定域差值结果式；没有将其变号共轭当作正数处理。剩余待证对象可以相应收紧为 \(N_{K/\mathbb Q}\operatorname{Res}(\Phi_p,Y_0A_{Y,p}-B_{Y,p})\) 的严格小量界。

“只排除有限素数”在本节始终要求先固定 \(n,q\)；当 \(n=n(p)\) 增长时，不能将这些有限排除集合未经证明地统一。

## 9. 一个真实的全轨道签名定理

本节恢复原报告的全部合法采样条件，不要求 \(p\equiv1\pmod{2nN}\)。设 \(4\mid N\) 且 \(S=\sum_a aq_a\) 为奇数，仍取 \(n=2^s\ge2\) 和合法奇素数 \(p\)。记

\[
\mathcal M=2nNp,\qquad d_L=[\mathbb Q(\zeta_{\mathcal M})^+:\mathbb Q].
\]

那么平方根辅助数 \(Y=Y_{n,p}\) 的正、负实共轭各有恰好 \(d_L/2\) 个。

**证明。** 整数 \(b_0=1+2Np\) 与 \(\mathcal M\) 互素，定义了自同构 \(\tau\)。在子域 \(\mathbb Q(\zeta_{4Np})\) 中，它将 \(\zeta_{4Np}\) 送到 \(-\zeta_{4Np}\)，固定 \(i\)，因而将每个中点正弦变号。由于 \(4\mid N\)，\(b_0\equiv1\pmod8\)，所以它固定 \(\sqrt2\)。由 \(p\) 奇数和 \(S\) 奇数，得到

\[
\tau(C_p)=(-1)^{pS}C_p=-C_p.
\]

非中央半权 \(w_r/2\) 仍为偶数，因此每个实嵌入 \(\sigma\) 下均有

\[
\operatorname{sgn}\sigma(Y)=\operatorname{sgn}\sigma(C_p),
\qquad
\operatorname{sgn}(\sigma\tau)(Y)=-\operatorname{sgn}\sigma(Y).
\]

右乘 \(\tau\) 是全部嵌入集合的一个置换，故正负数目相等。这并未假设 \(\tau(Y)=-Y\)；一般的非中央因子仍会改变绝对值。

### 9.1 全部签名可用整数取整公式精算

对任意 \((b,\mathcal M)=1\)，令

\[
E_b=
S\left(\frac{b^2-1}{8}+\frac{p(b-1)}2\right)
+\sum_a aq_a\sum_{k=1}^p
\left\lfloor\frac{ba(2k-1)}{2Np}\right\rfloor.
\]

则有全参数精确公式

\[
\boxed{\operatorname{sgn}\sigma_b(Y)=(-1)^{E_b}.} \tag{16}
\]

理由是 \(\sigma_b(\sqrt2)/\sqrt2=(-1)^{(b^2-1)/8}\)，每个正弦的共轭为 \((-1)^{(b-1)/2}\) 乘以通常的 \(2\sin(b\theta)\)，而 \(\sin(\pi x)\) 在非整数 \(x\) 处的符号为 \((-1)^{\lfloor x\rfloor}\)。网格指数为奇数，分母为偶数，因此不会撞到整数根。

### 9.2 签名强制支付的共轭费用

写 \(t_\sigma=\log|\sigma(Y)|\)。若 \(Y\ne1\)，精确恒等式为

\[
\begin{aligned}
\log|N(Y-1)|
={}&\frac12\log|N(Y)|
+\sum_{\sigma(Y)>0}\log\!\left(2|\sinh(t_\sigma/2)|\right)\\
&+\sum_{\sigma(Y)<0}\log\!\left(2\cosh(t_\sigma/2)\right).
\end{aligned} \tag{17}
\]

每个负共轭在最后一项中至少贡献 \(\log2\)。在本节 \(4\mid N,S\) 奇数的范围内，这一费用至少为 \(d_L\log2/2\)。因此需要取得充分收缩的因子必须来自正共轭中接近一的那些项；变号的平方根并未免费取消其它嵌入的增长。

这是真实签名及真实范数的等式与下界。它并不自动排除全部正共轭的集体收缩，因而不能被误写为整条体积路线的不可能性定理。

## 10. 有限核验和边界

本目录的三个程序均使用 Python 3.12.14 标准库整数及 Fraction；没有浮点精度、PSLQ 或人为减去体积主项。

| 程序 | 输出 | 确切核验范围 |
|---|---|---|
| verify_crt.py | crt-results.json | 五组 \(N=4,6,10,12\)、\(n=2,4\)、\(p=17,\ldots,193\)；416 个相对嵌入；2256 次节点相位/单位、60 次 CRT 多项式、416 次 \(X=1\) 评价 |
| verify_y_crt.py | crt-square-root-results.json | 同五组、同 416 个相对嵌入；744 次中点相位/单位、24 次中点 CRT、144 次中点 \(X=1\) 评价；正负差值的相对范数身份 |
| verify_signatures.py | signature-results.json | 九组参数、3512 个实嵌入；最大组 \(N=12,n=4,p=193\) 有 3072 个实嵌入；整数签名、共轭对称和指定范围的半负定理 |

前两个程序在另选的完全分裂有限域内核对全部相对嵌入，并在特征 \(p\) 中核对结果式所需的 \(X=1\) 评价。它们没有重构全部有理整数范数；输出对此显式记为 false。九个签名实例也不假定体积关系为零。一般命题由正文证明，有限计算只用于核对相位、指数、取整、域次数与实现。

独立算术审查者已复核本文件 §§1–8 的数学公式，特别指出并已补齐 \(Y_0\in\mathcal O_K\) 的域说明以及“固定 \(n,q\)”的有限排除量词。全部文件保存在隔离研究目录，没有覆盖项目既有证据。
