# 真实大分歧的精确解析预算：能量不涨，target 访问退到边界

2026-10-03。独立推导；不修改冻结包。本文的 m 是 target ramification，不是 CDT 中独立函数的行数。

## 结论先行

对于一个固定有界 simply connected 目标域 Ω、基点 0 和 target t∈Ω，以下结论同时成立：

1. target 的 m 重分歧本身不强迫随 m 增长的 double logarithmic energy。显式 Blaschke 复合保持这个能量完全不变，基点导数只损失一个趋于正数的因子。
2. 真正不可忽略的成本是 target 在参数 disk 中距边界至多 O(1/m)。仅凭一个有界解析函数在基点的前 N jets，对该 target 的一般性恢复误差不能小于 M exp(−LN/m)。
3. 最佳单-target ramified map 的前 N jets 与删除 target 的 universal cover 相差 O_b(N³/m²)。所以 m=2P_N、log P_N=N/6+o(N) 时，该差异为 exp(−N/3+o(N))，不是一个固定的正容量增益。
4. 这些是可复用的严格模型与有限-jet 界，不是 H_S 已存在合法全局 lift 的证明，也不是移动筛必败定理。尤其不能把 degree m 当成本自动代入 CDT 能量。

所有用到的复杂分析事实均在文内作了短证明；Schwarz–Pick 及其反复除零形式另核验了 primary research paper [1] 的 Lemmas 1.1、1.3 和 Theorem 1.4。

## 1. 任意映射的 sharp target access 界

设 f:D→D 全纯，f(0)=0，f(a)=b，0<b<1，且 ord_a(f−b)≥m。通过旋转可把 target 化为实数 b。记

T_b(w)=(b−w)/(1−bw)，L=log(1/b)>0。

g=T_b∘f 映 D 入 D，在 a 至少 m 阶消失，且 g(0)=b。把 a 移到原点，反复使用 Schwarz 引理，得

|g(z)|≤|(a−z)/(1−āz)|^m。

因此

b≤|a|^m，  |a|≥b^(1/m)=e^(−L/m)，                 (1.1)
1−|a|≤1−e^(−L/m)≤L/m。                           (1.2)

在曲率 −1 的 disk hyperbolic metric 2|dz|/(1−|z|²) 下，

d_D(0,a)≥log[(1+e^(−L/m))/(1−e^(−L/m))]
         =log(2m/L)+O_b(m^−2)。                   (1.3)

这里仅需要一个指定的 m 重原像；不需要 f 的所有 target 原像都分歧。若还存在多个 target 原像 a_j、重数 m_j，同样逐个除去 Blaschke 因子给

Σ_j m_j log(1/|a_j|)≤L。                         (1.4)

先对任意有限子集证明，再取单调极限即可。该式是 target 原像的精确 Green-function 预算。

推广到 Ω：给定双全纯 ψ:D→Ω、ψ(0)=0，先旋转 ψ 使 ψ(b)=t、b∈(0,1)。对任何 φ:D→Ω，令 f=ψ^−1∘φ，以上结论原样适用。若 Ω 随 N 改变，必须保留 L_N=log(1/|ψ_N^−1(t)|)，不能未经证明把它当统一常数。

## 2. 所有 target 原像可去时的最佳基点导数

现在加上一个明确的全局条件：f−b 的每个零点重数都被 m 整除。这个条件足以在 simply connected disk 上全局取根：

T_b(f(z))=u(z)^m，u:D→D。

理由：把 (T_b f)'/[m(T_b f)] 积分后取指数；所有零点处留数为整数，故所得根绕任意闭路单值，且在零点全纯延拓。取根的相位使 u(0)=a=b^(1/m)。Schwarz–Pick 给 |u'(0)|≤1−a²，因此

|f'(0)|≤C_m(b):=m b^(1−1/m)(1−b^(2/m))/(1−b²)
              =2mb sinh(L/m)/(1−b²)。             (2.1)

这是 sharp 的，而不是粗上界。令

u_a(z)=(a−z)/(1−az)，a=e^(−L/m)，
B_m(z)=T_b(u_a(z)^m)。                            (2.2)

则 B_m 是 degree m 的有限 Blaschke product，满足

B_m(0)=0，B_m'(0)=C_m(b)>0，
B_m(a)=b，ord_a(B_m−b)=m。

而 b 在 D 中只有这一个原像。显式局部式为

B_m(z)−b=−(1−b²)u_a(z)^m/[1−b u_a(z)^m]。

故 (2.2) 同时达到 (1.1) 和 (2.1) 的等号。

注意：如果只规定一个原像 m 重，却允许其他简单 target 原像，(2.1) 一般不成立。显式地，令 a↑1、c=b/a^m，取 g_a=u_a^m T_c、f_a=T_b∘g_a。则 f_a(0)=0，a 是 m 重 target 原像，c 是额外简单 target 原像；而 g_a→T_b、f_a→id 在紧集上一致，故 f_a'(0)→1。于是不能省去本节的“所有零点重数被 m 整除”条件。

## 3. CDT double logarithmic energy：没有 degree 费用

令 μ 为单位圆上 normalized Haar measure，定义本文采用的真实能量

E(φ)=∫∫ log|φ(z)−φ(w)| dμ(z)dμ(w)。

若 B 为任意 finite Blaschke product 且 B(0)=0，则 B_*μ=μ。证明只需测试 Fourier 单项式：对 k≥1，均值公式给

∫ B(e^{iθ})^k dθ/(2π)=B(0)^k=0，

负 k 由共轭得到；三角多项式稠密性给出测度恒等式。因此，对于边界值和上述能量有意义的任何 ψ，

E(ψ∘B)=E(ψ)。                                    (3.1)

可先用截断 log kernel，再取极限处理 diagonal；不要求 ψ 单叶。特别对 (2.2)，

E(B_m)=0，
E(RB_m)=log R，
log|(RB_m)'(0)|=log R+log C_m(b)。                (3.2)

这里用到了 ∫ log|e^{iθ}−1|dθ/(2π)=0；也可直接由 log|1−re^{iθ}| 的零均值令 r↑1 得到。

因此固定 ψ 的 family φ_m=ψ∘B_m 满足

E(φ_m)=E(ψ)，  log|φ_m'(0)|=log|ψ'(0)|+log C_m(b)。 (3.3)

m→∞ 时损失 −log C_m(b) 收敛到有限常数，而不是 log m 或 m。degree m 对别的量（例如带 multiplicity 的 Dirichlet 面积）有成本，不能把那种成本混入这里的 E。

如果某个候选判据是 r·S−E，那么该复合相对 ψ 的预算变化严格为 r log C_m(b)。其中 r 是独立行数，与 ramification m 不同。

## 4. 删除 target 的极限及填回它的实际增益

记

v(z)=exp(−L(1+z)/(1−z))，
B_∞(z)=T_b(v(z))。                               (4.1)

Cayley transform 把 D 映到右半平面，指数把它覆盖到 D\{0}；所以 B_∞ 是 D\{b} 的 universal covering map，且 B_∞(0)=0。

B_∞'(0)=C_∞(b):=2bL/(1−b²)>0。

此导数也是 omit-b maps 的 sharp 上界：对任何 f:D→D\{b}，令 T_b f=exp(−h)，其中 Re h>0、h(0)=L（调整 log 的纯虚常数），半平面 Schwarz–Pick 给 |h'(0)|≤2L，再链式法则即可。

(2.1) 精确给出

C_m(b)/C_∞(b)=sinh(L/m)/(L/m)
            =1+L²/(6m²)+O_b(m^−4)。               (4.2)

B_∞ 也是 inner 且固定 0，故与第3节同样的 Fourier 论证给 E(ψ∘B_∞)=E(ψ)（满足同样边界条件时）。所以相对删除 target 的模型，填回具有 m 重分歧的 target 的导数/能量预算增益恰为

log(C_m/C_∞)=L²/(6m²)+O_b(m^−4)。                (4.3)

这是正增益，但会趋零。它不能被替换成一个与 m 无关的“填入 target”容量奖励。

## 5. 整个前 N jets 与 punctured cover 的定量比较

设 0<r<a，h=L/m，s=r e^h<1。采用在 0 取实值的 log，级数完全收敛：

m log u_a(z)=−L−2m Σ_{k≥1} z^k sinh(kh)/k，
log v(z)=−L−2L Σ_{k≥1}z^k。

由 sinh t−t≤t³e^t/6（t≥0）得到

sup_|z|≤r |m log u_a(z)−log v(z)|
 ≤δ_m(r):=L³/(3m²) · s(1+s)/(1−s)³。             (5.1)

两个 log 的实部都≤0，线段积分指数函数便得 |u_a^m−v|≤δ_m(r)。又 T_b 在 D 上的导数绝对值≤(1+b)/(1−b)，于是

sup_|z|≤r |B_m(z)−B_∞(z)|
 ≤(1+b)/(1−b) · δ_m(r)。                         (5.2)

Cauchy 公式现在给出全阶 coefficient bound，不需要对固定 j 的渐近展开。如果 N≥1 且 m≥2L(N+1)，取 r=1−1/(N+1)。由 e^h≤1/(1−h) 得 s≤1−1/[2(N+1)]，而 r^−N≤e。因此所有 0≤j≤N 同时满足

|[z^j](B_m−B_∞)|
 ≤(16e/3)·(1+b)/(1−b)·L³(N+1)³/m²。             (5.3)

特别对 log P_N=N/6+o(N)、m_N=2P_N，

max_{j≤N}|[z^j](B_{m_N}−B_∞)|
 ≤exp(−N/3+o(N))。                               (5.4)

这与半分母 D_N²=exp(N/3+o(N)) 的指数恰好相反。相乘只给 exp(o(N)) 级别，不能单凭这些两个渐近式获得严格指数余量。此处没有断言所有可能的算术表达式都等于该乘积；(5.4) 提供的是一个可核算的 finite-jet 接口。

## 6. 仅凭 N jets 访问 target 的 sharp 障碍

给定 ||F||_{H∞(D)}≤M，且 F^(j)(0)=0，0≤j≤N。反复 Schwarz 引理给

|F(a)|≤M|a|^(N+1)。                              (6.1)

函数 F(z)=M e^{iθ}z^(N+1) 达到所有相位的等号。所以仅从这些零 jets 重建 F(a) 的 minimax 不确定性半径，精确就是 M|a|^(N+1)。任何算法面对 ±Mz^(N+1) 得到相同输入，最坏误差至少为该值。

结合 (1.1)，任意可实现的 target a 均满足

minimax error ≥M exp(−L(N+1)/m)。                 (6.2)

要保证误差≤ε<M，必要条件为

N+1≥(m/L)log(M/ε)。                              (6.3)

m=2P_N 且 logP_N=N/6+o(N) 时，用同样的 N 个基点 jets，(6.2) 的下界趋于 M；target 在一般 H∞ 类中几乎不可辨识。即使 m 仅∼cN，N jets 也只给常数比例而非 exp(−c'N) 的 target 精度。

这不否定借助已知微分方程、特殊 arithmetic source、分布式多点 jets 或向量 module 的方法。它精确否定的只是“全局 H∞ 范数统一 + N 个基点 jets + 大分歧 target”自动给高精度 target evaluation 的推断。CDT 容量法未必以这种 point evaluation 为步骤，所以不能把本节升级为 CDT 不可能定理。

## 7. 冻结完整乘积筛在 target 的另一项 uniform bound

本节只适用于完整乘积筛 H_S，不自动适用于 large-prime additive sieve。冻结记号为

H_S(q)=A(q^P) Σ_{d|P}μ(d)χ(d)d^−1 C(q^{P/d})，
C(Q)=B(Q)/A(Q)，C(0)=h0，C'(0)=b1≠0，A(Q)=1+O(Q²)。

这里 q=q_*，χ=χ_{−4}，s_P=μ(P)χ(P)∈{±1}，c_S=H_S(0)。改用 e=P/d，得到精确式

J_S(q):=s_P P(H_S(q)−c_S)
 =s_P P c_S(A(q^P)−1)
  +A(q^P)Σ_{e|P}μ(e)χ(e)e(C(q^e)−h0)。            (7.1)

选任意固定 r>0，r<1 且闭 r-disk 包含在固定 germ A、C 的共同解析域内。令

M_A=sup_|Q|≤r|A(Q)|，
K_A=sup_|Q|≤r|(A(Q)−1)/Q²|，
K_C=sup_|Q|≤r|(C(Q)−h0)/Q|。

则 |c_S|≤|h0|Σ_{d|P}1/d≤|h0|(1+logP)，并且

||J_S||_r
 ≤|h0|K_A P(1+logP)r^{2P}
  +M_A K_C Σ_{e|P}e r^e
 ≤|h0|K_A sup_{u≥1}u(1+logu)r^{2u}
  +M_A K_C r/(1−r)²。                           (7.2)

右端与 S、P 无关，且 J_S'(0)=b1。

于是存在统一小盘 |q|<r0 和统一 ε0>0，使每个 J_S 在该小盘单叶并且其像包含 |J|<ε0。可用 Cauchy 估计选择 r0，使 ||J_S'−b1||≤|b1|/2；线段积分给单叶性，Rouché 给像盘包含关系。这也给统一逆函数 Lipschitz 常数 2/|b1|。

结论：原 H_S 的 target 值坐标有半径≍1/P 的可逆盘；按其自然幅度乘 P 后，target germ 有一致范数与一致逆函数盘。虽然 x−1/3 仍有阶 2P，这个真实大分歧并不使归一化 target germ 的局部解析范数自动爆炸。

重要限制：这里使用 period 消去后的指定 embedding/continuation。另一数域 embedding 不满足同一 period 消去关系时，不能声称同样 target 全纯性。加性筛没有 d=P 项，q_* 一次项一般消失，(7.1) 及统一逆函数结论不得移植。

## 8. 对半分母路线的严格判定范围

可保留的正向结论：

- 完整乘积筛的分母减半没有被“局部分歧 2P 必付指数 CDT 能量”这个说法推翻；该说法本身错误，(3.3) 是精确反例模型
- single-target 几何可以用保持能量的显式 rational maps 支付；其导数费用有有限极限
- 大分歧的成本可准确定位为 boundary access 与 punctured-limit degeneration，不必粗计 degree
- 其他 additive sparse-source / vector module 思路不由此被排除；它可能利用特殊线性结构避开一般 H∞ 的 target 恢复障碍

仍需证明的实际接口：

- H_S 在 φ_m 的整个参数 disk 上是单值全纯。局部 target 已可去并不充分；B_m 有多个其他 x=0 原像，绕 target 后到达的 sheets 在这些原像上可能出现坏 cusp / log
- 其他 target/branch value、bad cusp、所有数域 embeddings 的共同合法 map 及它们的 S、E、函数范数
- 随 N 移动的 source module/order 与 finite-jet determinant/zero estimate 的 uniform 常数；固定-family CDT 的 D→∞ 定理不能直接套到每个 N 更换的 family

因此本稿没有“已经保住完整正预算”或“已经否定半分母”的结论。它提供了精确的可用几何预算，并排除了将 local ramification 不加证明地转写成 exponential capacity cost 的捷径。

## 核验过的 primary sources

[1] K. H. Cho, S.-A. Kim, T. Sugawa, *On a multi-point Schwarz-Pick lemma*, arXiv:1102.0337，作者研究论文，Lemma 1.1 为 Schwarz–Pick，Lemma 1.3/Theorem 1.4 为反复 hyperbolic difference quotient；Theorem 2.4 给有限插值资料的精确值域。
https://arxiv.org/pdf/1102.0337

[2] J. Milne Anderson, A. Vasil'ev, *Lower Schwarz-Pick estimates and angular derivatives*, arXiv:math/0608531，作者研究论文，首页明确陈述所用 differential Schwarz–Pick inequality。
https://arxiv.org/pdf/math/0608531

[3] Y. Jiang, *Global graph of metric entropy on expanding Blaschke products*, Discrete and Continuous Dynamical Systems 41 (2021)，研究论文，DOI 10.3934/dcds.2020325。有关 B(0)=0 与 normalized Lebesgue measure 不变性的命题可与第3节的独立 Fourier 证明对照。本文能量结论直接来自文内证明，不借用任何 entropy 估计。
https://www.aimsciences.org/article/doi/10.3934/dcds.2020325

[4] F. Calegari, V. Dimitrov, Y. Tang, *The linear independence of 1, ζ(2), and L(2,χ−3)*。本文能量定义与冻结审计所用 §§7.3、8.2 的 double logarithmic energy 对齐，不使用 Dirichlet/area energy 替换。
https://www.math.uchicago.edu/~fcale/papers/L2chi.pdf
