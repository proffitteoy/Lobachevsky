# 完整分布耦合的统一稳定性：两奇素因子偶导子的局部单射性

2026-10-04。本稿基于提交 `dafa42d3ed6d757fada98ab9fddf386875eb5b3b` 的研究接口。它给出完整推导及符号恒等式核验；尚无外部独立审稿，不声称文献优先权。**一般 Milnor/Lobachevsky 猜想仍未证明。**

本稿没有增加任何逼近阶数，没有扩大模数或矩阵秩扫描。结论直接覆盖任意素数指数。本文中的素数指数描述固定导子，与 Rodrigues、Mellin、tensor 的逼近阶数无关。

## 1. 得到的全参数结论

**定理 A。** 设 p、r 是不同的奇素数，p,r≥5，并满足

$$
(p-8)(r-8)>56.
\tag{1}
$$

对任意 e,a,b≥1，令 M=2^e p^a r^b，以及 I_M={j:0<j<M/2, gcd(j,M)=1}。则数族

$$
T_M(e_j)=\sum_{v=1}^{M-1}\sin(2\pi jv/M)\sin^4(\pi v/M)\cos(\pi v/M),
\qquad j\in I_M,
\tag{2}
$$

在 Q 上线性无关。换言之，对原允许的有理方向 q，T_M(q)=0 蕴含 q=0。

因此，仓库已经计算出的原 Taylor approach、d=2 的完整 source 局部系数

$$
B_2(0)=\frac{8\sqrt2 M^4}{3\pi^4\sin(2\pi/M)}T_M(q)
\tag{3}
$$

对这些导子及每个非零原有理方向均非零。式 (3) 的完整恢复和归一化是继承输入 [S3]；本稿新证明的是其 T_M(q) 的上述单射性。

例如，(p,r)=(11,29)、(13,23)、(17,19) 的所有 e,a,b 均被同时覆盖。若两个奇素因子均不小于 17，则条件自动成立。将 p<r 排序，在 p≥11 的范围中，仅以下六对不被本判据覆盖：

(11,13)、(11,17)、(11,19)、(11,23)、(13,17)、(13,19)。

这六对以及含 3、5、7 的双奇素因子家族仍需别的论证。未通过判据不意味着其实际系数存在关系。本定理只断言偶 M；它没有自动证明对应奇导子的结论。

## 2. 同一个原对象及完整分布条件

记 m=M/2、N=2M=4m。对原有理方向 q，置

$$
\mathcal Q(X)=\sum_{j\in I_M}q_j(X^{2j}-X^{-2j})
\quad\bmod (X^N-1),
$$

并令

$$
w(X)=2(X+X^{-1})-3(X^3+X^{-3})+(X^5+X^{-5}),\qquad H=w\mathcal Q.
$$

M 为偶数，所以所有 j∈I_M 均为奇数。于是 Q 只在 2 mod 4 的位置有系数，H 只在奇数位置有系数，而且二者关于指标取负都是奇函数。

令 f(c)=Q_{4c+2}，c∈Z/mZ。指标反射给 f(-c-1)=-f(c)。设

H_1(c)=H_{4c+1}，H_3(c)=H_{4c+3}，d(c)=f(c)-f(c-1)。

原 Laurent 乘法直接给出两通道恒等式

$$
H_1(c)=d(c+1)+3d(c),\qquad
H_3(c)=-3d(c+1)-d(c).
\tag{4}
$$

它们正是旧矩形引理的实际系数，没有换用新的辅助矩阵。[S1]、[S2] 给出

$$
64T_M(q)=\sum_{u\bmod N}H_u\cot(\pi u/N),\qquad
T_M(q)=0\iff \pi_U R_NH=0,
\tag{5}
$$

其中零指标的余切取值按原稿置零，且

$$
R_N=\prod_{\ell\mid N,\ \ell\ \mathrm{prime}}(I-P_\ell/\ell)^{-1},
\qquad (P_\ell H)(u)=H(\ell u).
$$

式 (5) 的核等价要求 H 为有理奇函数；它是本稿继承的完整余切分布核定理。之后的范数估计允许复系数，但没有将多个标量值声称为 C 线性无关。

H 只有奇数支撑，因此 P_2H=0。其余乘奇素数的算子保持这一支撑，故本对象上严格有

$$
R_NH=(I-P_p/p)^{-1}(I-P_r/r)^{-1}H.
\tag{6}
$$

这里仅去掉确实作用为恒等的 2 因子；两个奇素数的所有幂次贡献都保留。

## 3. 关键新引理：单位输出控制完整输出，常数为 7

**引理 B。** 设 m 的不同奇素因子恰为 p、r，且 p,r≥5；允许任意 dyadic 部分及任意素数指数。对任意复函数 f:Z/mZ→C，由 (4) 构造 H_1,H_3。令

$$
\varepsilon=\max\{ |H_1(c)|:\gcd(4c+1,m)=1;\quad |H_3(c)|:\gcd(4c+3,m)=1\},\qquad
h=\max_c\max(|H_1(c)|,|H_3(c)|).
$$

则

$$
\|d\|_\infty\le\frac52\varepsilon,\qquad h\le7\varepsilon.
\tag{7}
$$

常数与 m、素数指数、函数 f 无关。不要求 f 具有 primitive 支撑，也不要求它是奇函数。

### 3.1 双单位边

如果 c 的两个输出位置都是单位，由 (4) 精确反解

$$
d(c)=\frac{3H_1(c)+H_3(c)}8,\qquad
 d(c+1)=-\frac{H_1(c)+3H_3(c)}8.
\tag{8}
$$

因此两个端点的绝对值都至多 ε/2。

### 3.2 真正的坏节点及其邻域

称节点 c 为坏节点，当且仅当 4c-1 和 4c+1 都不是模 m 的单位。二者相差 2，且仅有 p、r 两个奇素因子，所以 p、r 必须分别整除它们。

记 x=4c。则 x±3、x±5、x±7 都是单位。理由是：这些数与 x-1、x+1 的相关差的绝对值仅为 2、4、6、8；p,r≥5 不可能整除任何这些差。因此 c-2 与 c+1 两条边都是双单位边，得到

$$
|d(c-2)|,|d(c-1)|,|d(c+1)|,|d(c+2)|\le\varepsilon/2.
\tag{9}
$$

尤其坏节点不相邻。H_1(c-1) 与 H_3(c) 两条单单位约束也都存在。

### 3.3 所有好节点的统一控制

在好节点上取 |d| 的最大值 G，并在节点 c 达到它。如果 c 与坏节点相邻，则 (9) 已给 G≤ε/2。

否则，因 c 不是坏节点，H_1(c) 或 H_3(c-1) 至少一个是单位位置输出。在这条方程中，d(c) 的系数绝对值为 3，另一梯度位于好节点，故

3G≤ε+G，因而 G≤ε/2。

上述最大值一定有定义：坏节点不可能覆盖循环图。若没有坏节点，同样的最大值论证直接适用。

对坏节点 c，再由单位行 H_3(c)=-3d(c+1)-d(c) 及邻点界，得到 |d(c)|≤ε+3ε/2=5ε/2。这证明 (7) 的梯度界。

### 3.4 完整输出的 7 倍界

若一条边的两端都好，(4) 给其两个输出均至多 2ε。若左端 c 坏，则右端好，H_3(c) 是单位行，而且

$$
H_1(c)=-3H_3(c)-8d(c+1).
\tag{10}
$$

所以 |H_1(c)|≤3ε+8(ε/2)=7ε。若右端 c+1 坏，对称地 H_1(c) 是单位行，且

H_3(c)=-3H_1(c)+8d(c)，同样得到 7ε。

坏节点不相邻，故情况已经穷尽。这证明引理 B。

## 4. 完整修正的有界扰动：真正接回原系数

对有限循环函数采用 sup 范数，则 ||P_p||≤1、||P_r||≤1。Neumann 级数绝对收敛，两因子可交换，所以 (6) 给出

$$
R_NH(u)=\sum_{i,j\ge0}\frac{H(p^i r^j u)}{p^i r^j}.
$$

特别有一个与导子指数无关的完整界

$$
\|(R_N-I)H\|_\infty\le\delta_{p,r}\|H\|_\infty,
\qquad
\delta_{p,r}=\frac{pr}{(p-1)(r-1)}-1
=\frac{p+r-1}{(p-1)(r-1)}.
\tag{11}
$$

级数没有截断。所有非单位反馈、高素数幂层和混合 p^i r^j 项都已经计入 δ。

所有实际输出指标 u 都是奇数，所以 gcd(u,N)=1 与 gcd(u,m)=1 等价；引理中的 ε 正是 ||π_U H||∞。

更一般地，记 η=||π_U R_NH||∞。单位位置上，H=R_NH-(R_N-I)H，因而 ε≤η+δh。引理 B 给 h≤7ε。只要 7δ<1，即可得到

$$
\varepsilon\le\frac{\eta}{1-7\delta},\qquad
h\le\frac{7\eta}{1-7\delta},\qquad
\|d\|_\infty\le\frac{5\eta}{2(1-7\delta)}.
\tag{12}
$$

这是对同一实际完整修正算子的定量稳定性，不需要自伴性、正特征值或矩阵行列式扫描。

现在若原局部系数 T_M(q)=0，则由 (5) 得 η=0。式 (12) 迫使 d=0，所以 f 是常数。原输入还满足 f(-c-1)=-f(c)，在特征零下常数只能为零。Q 的原坐标嵌入是单射，因此 q=0。

最后，严格门槛恰好是

$$
1-7\delta_{p,r}
=\frac{(p-8)(r-8)-56}{(p-1)(r-1)}>0.
\tag{13}
$$

这就证明了定理 A。证明从未把原关系传到别的实嵌入，也从未假设新的周期关系；它仅通过已证完整分布核检验这个实际局部代数系数。

上述三组例子的稳定性余量分别为 1/40、19/264、43/288。它们是整个相应素数幂家族共同的精确常数，非有限阶拟合值。

## 5. 常数 7 的全参数取等构造

**命题 C。** 若 m 为偶数且不同奇素因子恰为 p,r≥5，则引理 B 中完整输出对单位输出的常数 7 最优；取等输入可以满足 f(-c-1)=-f(c)。这里不要求取等输入具有原 primitive 支撑，因而没有宣称 primitive 子空间上的常数也最优。

令 B 为第 3.2 节的坏节点集合，取

$$
d(c)=(-1)^c(1+4\mathbf 1_B(c)).
\tag{14}
$$

B 非空：用中国剩余定理同时安排 4c-1≡0 mod p、4c+1≡0 mod r 即可。B 只依赖模 pr 的剩余类，且 B 关于 c→-c 对称。

设 l 为 m 的奇数部分。则 B(c+l)=B(c)，而 (-1)^(c+l)=-(-1)^c，所以 d(c+l)=-d(c)。由于 m 是 2l 的倍数，Σ_c d(c)=0，存在有理周期函数 f，其差分为 d。又有 d(-c)=d(c)，于是 f(c)+f(-c-1) 是常数。减去该常数的一半后，f 满足要求的奇反射式。

坏节点不相邻。除去每条边的公共符号 (-1)^c，其两个梯度和输出只有三种情况：

| 端点类型 | (d(c),d(c+1)) | (H_1(c),H_3(c)) |
|---|---|---|
| 好、好 | (1,-1) | (2,2) |
| 坏、好 | (5,-1) | (14,-2) |
| 好、坏 | (1,-5) | (-2,14) |

后两种情况中，绝对值 14 的行正是缺失的非单位行，绝对值 2 的行是单位行。故 ε=2、h=14，达到 h=7ε。

这个结论只说明未加入额外结构的矩形 sup 稳定性常数不能继续压低。门槛 (1) 仍只是完整修正单射性的充分条件；δ 的粗范数界未必取等，取等输入也未必位于 primitive 子空间，所以不能把 7δ≥1 登记为实际方法失败。

## 6. 与主证明的关系及未解决事项

此前两奇素数矩形唯一性没有接入完整 R_N；自由 periodic-plus-nonunit 分解会丢失必要耦合。本稿通过 (11) 把所有耦合项同时保留，再用严格稳定性余量闭合，因此确实补出了定理 A 范围内的原 d=2 系数单射性。

本稿证明的是原 approach 的局部 B_2(0) 非零。它没有计算跨鞍点配对 c_i(q)，没有构造同时整数 continuation word，也没有支付共同可用叶和全部 CDT 算术/能量费用。原周期 ξ_q=0 与本稿的局部系数 T_M(q)=0 是不同的条件；本稿没有声称前者蕴含后者。局部非零性可用于以后处理原规范 source 的连接问题，但不能直接代替该连接。

N=12 本来已属于单奇素因子范围；本稿没有给出它的新的周期无关性证明，也没有改善其 Rodrigues、Mellin 或 tensor 的完整分母预算。`proof/MAIN.md` 和 `proof/BLOCKER.md` 保持原状。

## 7. 核验范围与来源

`check_symbolic_identities.py` 实际通过 34 项精确符号断言：两输出陪集卷积、梯度变换、锚定边逆式、坏节点邻域的素因子限制、两个缺失行消去式、三个取等局部型、完整 Neumann 尾质量和严格门槛恒等式。环境为 Python 3.13.5、SymPy 1.14.0。结果保存在 `symbolic_certificate.json`。

这些检查核对公式转录；第 3 节的最大值论证、第 4 节的无穷级数估计和第 5 节的周期取等构造由正文证明承担。没有计算新的逼近阶数、扫描模数/秩、或数值评估周期。

S1. [完整余切分布核](https://github.com/proffitteoy/Lobachevsky/blob/dafa42d3ed6d757fada98ab9fddf386875eb5b3b/research/structural-period/leading-coefficient-cotangent-20261002/lobachevsky-cotangent-uniform-families-20261002/FULL_DISTRIBUTION_KERNEL.md)：使用完整核等价、smooth-part 展开以及必须保留全部奇素数因子的边界。

S2. [原偶导子单奇素因子系数定理](https://github.com/proffitteoy/Lobachevsky/blob/dafa42d3ed6d757fada98ab9fddf386875eb5b3b/research/structural-period/even-single-odd-prime-20261002/lobachevsky-even-primepower-part-20261002/EVEN_SINGLE_ODD_PRIME_THEOREM.md)：使用原输入坐标和两通道 Laurent 恒等式；不挪用其单素数分解来处理双素数。

S3. [完整恢复的原 leading coefficient](https://github.com/proffitteoy/Lobachevsky/blob/dafa42d3ed6d757fada98ab9fddf386875eb5b3b/research/structural-period/leading-coefficient-cotangent-20261002/lobachevsky-actual-half-coefficient-20261002/ACTUAL_LEADING_HALF_COEFFICIENT.md)：使用原 d=2 系数及精确归一化。对 d≥3 的消失及更后半整数系数不作新断言。

S4. [两素数矩形引理及耦合障碍](https://github.com/proffitteoy/Lobachevsky/blob/dafa42d3ed6d757fada98ab9fddf386875eb5b3b/research/structural-period/two-prime-rectangular-20261002/lobachevsky-multiple-odd-prime-research-20261002/TWO_PRIME_RECTANGULAR_LEMMA_AND_COUPLING_OBSTRUCTION.md)：提供原辅助系统和禁止遗漏耦合的反例。

S5. [上一份完整矩形核分类](https://github.com/proffitteoy/Lobachevsky/blob/dafa42d3ed6d757fada98ab9fddf386875eb5b3b/research/routes/exact-continuation-20261004/README.md)：本稿将其零核分析推进为定量稳定性，并接回原实际系数。没有重写上一份冻结证据。

以上来源的固定 Git blob 记录见 `SOURCE_PROVENANCE.json`。本轮仅在线核对了 Okada 1981 的出版者书目信息，没有新增外部数学定理，也没有声称新审读了外部 PDF；既有文献核查范围和引用数据库不作升级。
