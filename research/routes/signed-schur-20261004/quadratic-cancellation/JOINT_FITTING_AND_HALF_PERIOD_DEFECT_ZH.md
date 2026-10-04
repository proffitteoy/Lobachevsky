# 同一 b 的 joint Fitting 因子与半周期的精确残留

2026-10-03。接 EXACT_PROJECTION_LATTICE_FACTOR_ZH.md。这里给一个真正包含所有素理想的 joint ideal 上界，并把 B_0/B_a 的半周期极点抵扣定位到一个明确可检验的剩余模；不声称已经估出赢过 CJ 的 norm。

## 1. 完整 numerator 的第二个普适共同理想

采用前稿的新整数基。把全部内部块合为 N=ℓn² 阶整数矩阵

A=diag(A_i)， A_i=(C_i⊗C_i)K_i，
G=纵叠 G_i， G_i=(C_i⊗C_i)B_i。

完整整数 block 为

M_q=[ C_top(q) , F_top(q) ; G , A ]，
Z'_q=det M_q， det A=∏U'_i。

此处 C_top=a Σw_i B_i^0，F_top 的第 i 块为 a w_i E_i^T。所有 entries 在 O_K；只有顶部 s 行依赖 q，G 与 A 固定。

定义一个真正的共同理想

c=由 [G,A] 的全部 N×N minors 生成的 O_K 理想。

按顶部 s 行做 Laplace 展开，立刻有

Z'_q∈c，对全部 q 同时成立。

又 det A 是这些 minors 之一，所以 c|(det A)（理想包含方向为 (det A)⊂c）。从而同一个 b_q 满足

d_K(b_q) | (a)^s (det A)c^(−1)。                         (1)

这是可用的全素理想 denominator 上界，没有丢掉 U'_i 的新分子素数，也没有把非对称完整 block 当成正矩阵。

## 2. c 抵扣的对象及剩余对象

令

F=coker(A:O_K^N→O_K^N)，
V=im(O_K^s --G--> F)。

因为 det A≠0，F、V 都是有限 torsion 模。精确序列

0→V→F→coker[G,A]→0

给出

c=Fitt_0(F/V)，
(det A)c^(−1)=Fitt_0(V)。

因此 (1) 等价于

boxed: d_K(b_q) | (a)^s Fitt_0(V)。                    (2)

V 是**共同边界在所有 source 内部 cokernel 中的对角像**。它不是各 source 的 V_i 的任意直和；这一点保留了 joint cancellation 的可能性。B_i 可以全是共同 B，也可以是两类 B_0/B_a。这里没有把不同 source 的可达模分别估计后相加而提前丢掉共同结构。

在素理想 p 的 DVR 上，若 A 的 Smith 指数为 α_1≤…≤α_N，则

v_p d(b_q) ≤ s v_p(a)+length(V_p)
              ≤s v_p(a)+Σ_(j=N−min(s,N)+1)^N α_j。     (3)

第二个不等式来自 V_p 可由 s 个元素生成，是 F_p 的子模。故相比粗的 Σ全部α_j，至少可以无条件抵扣最小 N−s 个 Smith 指数；更强的实际抵扣由固定矩阵 [G,A] 的 maximal minors 精确给出。

注意 (2) 只是上界：顶部的具体双线性结构仍可使真实 b 进一步约消。不能把 Fitt_0(V) 误称为 b 的精确 denominator。

## 3. cutoff 外 prime 的精确可观测判据

统一采用扩大的已知有理素数 cutoff

C_known=max{2n+h−1, 2n+max_i A_i+2, M}。

它覆盖 a、δ_i、全部 projection/monic-Jacobi 参考格分母以及固定 cyclotomic 坏素数。特别在有理素数 p>C_known 上方的所有素理想处，可以使用原 monomial/monic-Jacobi 格，H_i 为 unit Gram matrix，A_i 与 K_i 等价格变换。也可包含任意经直接核实不整除上述因子的较小好素理想。本文“cutoff 外”均指这个扩大 cutoff，不仅指 a 的上界。

若仅一个 K_i 非可逆，且 v_p(det K_i)=1，则 F_p≈κ(p)。令 v 是其非零右 nullvector。自伴性给左 nullvector v^T H_i。于是

V_p=0 ⇔ v^T H_i B_i=0；
V_p=F_p ⇔ v^T H_i B_i≠0。

前一种情形，c 的确消去该新 prime；后一种情形，这个 universal bottom-row factor 完全不能消它。对多个 corank-one 块共同退化的 prime，若每个退化块均满足 v_p(det K_i)=1，则把各块的 v_i^T H_i B_i 纵叠后求 rank，得到 V_p 的长度（此时所有块都被 p 杀死）；不是逐 source 简单重复计费。若某块长度高于1，mod-p rank 只描述首层，必须保留完整 DVR Smith filtration，不能当作总长度。

这是精确的残留位置：需要证明 large-prime 极点模中的边界像很小，或再利用其受顶部约束的双线性配对退化。低秩 edge 本身没有完成这件事。

更精细、仍然全 prime 的可用上界如下。F_top A^(−1) 定义

ψ_q:F→K^s/O_K^s， [x]↦F_top(q)A^(−1)x mod O_K^s。

它 well-defined，因为 F_top 整。令 W_q=ψ_q(V)。矩阵 C_top−F_top A^(−1)G 的列落在某个扩格 L_q⊃O_K^s，且 L_q/O_K^s=W_q。因此

d_K(b_q)|(a)^s Fitt_0(W_q)， Fitt_0(W_q)|Fitt_0(V)。    (4)

(4) 把剩余问题进一步压到实际转移矩阵的有限双线性可见模；它不自动提供 norm 小界，也不能代替算术证明。

## 4. B_0/B_a 的 exact edge-resolvent identity

本节用 4|M、h=M/2=2a 的同 A=1 版本，n=L+a+1，L=Mk。采用 monic shifted Legendre 基，不需引入平方根或扩大 K。以下 H 是该 monic Jacobi tensor 基下的 Gram 矩阵，B_0、B_a 都表示该同一基下的边界坐标；不与前节 monomial 基的 Hilbert 矩阵混用。检查程序使用 monomial 基，所核的 resolvent 恒等式与双侧压缩恒等式在换基下不变。

令 J_1 是 n 阶压缩乘 x 矩阵，P 是投影到最后一个 monic Jacobi 基向量的对角矩阵，

τ=n²/[4(4n²−1)]， S_2=J_1²+τP， J=J_1⊗J_1。

二次 pencil 精确分解为

K_i=Q_i(J)+R，
R=τ(P⊗J_1²+J_1²⊗P)+τ² P⊗P。                       (5)

R 的像包含于且在特征零等于

E=span{p_(n−1)⊗p_j, p_j⊗p_(n−1):0≤j<n}， dim E=2n−1。

rank 等式可在相似到正交 Jacobi 基后证明：J_1 是严格正且可逆的实对称矩阵，(5) 的三个加项均半正定，而前两项的共同 kernel 为 ker P⊗ker P。因此 R 的 kernel 维数 (n−1)²，rank=2n−1。此证明只用于特征零 rank；模 prime 可能降秩，不能照抄。

这个 edge 不是可直接删去的分母。

置 Z=J^a，f_i(t)=(1+t^(2a))/Q_i(t)，P_i=f_i(J)。则

I+Z²=P_i Q_i(J)。

因为 B_0 中每个单项式在各变量次数至多 L，而 L+a=n−1，有

B_a=Z B_0。                                           (6)

直接 resolvent 代数给出全矩阵恒等式

P_i−K_i^(−1)−Z K_i^(−1) Z
=K_i^(−1)[R P_i+(Z R−R Z)K_i^(−1) Z]。                (7)

证明只需 K_i=Q_i(J)+R：先得
K_i^(−1)(I+Z²)=P_i−K_i^(−1)R P_i，
再用 [Z,K_i^(−1)]=−K_i^(−1)[Z,R]K_i^(−1)。

对 B_0 做双侧压缩后，P_i 的多项式项正好是正负源原始边界矩之和：因为 (1+t^h)/Q_i=f_i，且 tensor Gauss 精度保证

B_0^T H P_i B_0=∫∫ f_i(xy) B_0 B_0^T dxdy。

这里最高单变量次数 ≤2L+(h−2)=2n−4<2n−1，故没有遗漏末行 quadrature defect。于是去 period 的两个 Schur 矩阵满足精确式

T_0+T_a
=B_0^T H K_i^(−1)[R P_i+(Z R−R Z)K_i^(−1)Z]B_0。     (8)

(8) 把半周期“本来会取消的项”全部定位在 E 及其 resolvent 传播。它不是零，也不由 rank R≤2n−1 推出小 denominator；K_i^(−1) 的所有新 prime 仍可能留在这项中。

## 5. 双 chirality 的精确剩余，及为什么半周期不足够

在 good residue field（特征非2且 Q_i 无重根），设 K_i 有 corank-one nullvector v。对边界矩设

m_j=v^T H (t^j B_0)。

只要测试 t^jB_0 仍在内部 box，nullvector 方程给

m_(j+2)=t_i m_(j+1)−m_j。

n=L+a+1 足以覆盖推导 m_a 所需的全部测试。令 ζ,ζ^(−1) 为 Q_i 的根，在至多二次 residue extension 中写

m_j=ζ^j u_+ + ζ^(−j)u_-。

ζ^(2a)=−1 给 ζ^a=ε sqrt(−1)，于是

m_0=u_++u_-， m_a=ε sqrt(−1)(u_+−u_-)，
m_0^T m_0+m_a^T m_a
=2(u_+^T u_-+u_-^T u_+)。                           (9)

对 simple pole，(9) 正是 T_0+T_a 的 residue，差一个共同非零标量。特征非2时，这个对称 outer-product 和为零，当且仅当 u_+=0 或 u_-=0（允许两个都为零）。所以需要**单 chirality 或边界不可见**；t^(2a)≡−1 本身不提供它。

特别，若 residue field 中 −1 非平方，则非零可见的 simple pole 不能藉此相消：若相消且 m_0≠0，就要求 m_a=±sqrt(−1)m_0，而两向量原本定义在 residue field 中；若 m_0=0，则 (9) 为零又迫使 m_a=0。

此判据只否定“自动互负”，不排除某些实际 prime 有额外单 chirality，更不排除真实 q 的 determinant 有额外抵扣。

## 6. 当前真正已得到的结果

1. 前稿 G_(n,A) 是完整 numerator 的显式普适整因子，费用改善 O(n log n)，只涉及已知小素数
2. 本稿 c=Fitt_0(F/V) 是包含所有新 prime 的真实 joint ideal 因子，并给 (2)–(4) 的可用 Smith 上界
3. 同 A=1 半周期版的未消项精确等于 (8)，simple-pole 上精确等于双 chirality 交叉项 (9)
4. 尚未证明 log N Fitt_0(V) 或 W_q 有足够小的 k² 常数；因此原猜想仍未解决

固定精确检查：check_exact_cancellation.py、exact_checks.json，core3；包括 n=4,z=0,h=6 的 16×16 rational resolvent 恒等式、rank R=7 及 paired Schur 和严格正。不是 finite-q 扫描，也不是原 n=Mk+a+1 解析族预算的数值证据。

## 7. 将新素数的实际剩余模降到 4n−4 阶（n≥2）

下面在好素理想处工作：使正交投影所有分母、a、δ_i 都为 unit。特别 cutoff 外的 U'_i 新 prime 均包括在内。被排除的小 prime 仍由 §§1–2 的全 prime 公式覆盖，不能删去。

回到单项式 box V_n，令

I={(p,q):0≤p,q≤n−3}， E={(p,q):0≤p,q<n}\I。

|I|=(n−2)²，|E|=4n−4。对 I 中的列，Q_i(xy)x^p y^q 全部仍在 box 内，因此 K_i 的这些列恰好是

e_(p,q)−t_i e_(p+1,q+1)+e_(p+2,q+2)。

K_(I,I)=I−t_i T+T²，其中 T 是在 I box 内沿 (1,1) 前移的 nilpotent 整矩阵。按总次数排序，这是 diagonal 全1的三角矩阵，逆也整，det=1。

定义精确的剩余矩阵与边界

R_i^edge=K_(E,E)−K_(E,I)K_(I,I)^(−1)K_(I,E)，
B_i^edge=(B_i)_E−K_(E,I)K_(I,I)^(−1)(B_i)_I。

全矩阵恒等式可以无歧义地写出。按 I,E 排序，记 K=[A_0,B_0';C_0,D_0]（此处 B_0' 是内部矩阵子块，不是边界）。置

L=[A_0^(−1),0;−C_0 A_0^(−1),I]，
U=[I,−A_0^(−1)B_0';0,I]。

则精确有

L K U=diag(I,R_i^edge)，
L B_i=[A_0^(−1)(B_i)_I ; B_i^edge]。

这些首先是 K 上的精确有理矩阵恒等式，det L=det U=1。A_0 及其逆虽整，但 K 的 edge columns 可能有已知小素数分母；因此仅在本节指定的好 prime 处，L、U 才都属于 GL_(n²)(O_(K,p))，并得到**局部 torsion 模**的 unimodular 等价：

det K_i=det R_i^edge（全局精确等式），
coker_(O_(K,p)) K_i ≅ coker_(O_(K,p)) R_i^edge，
[B_i] 对应 [B_i^edge]。

不把这个陈述写成无条件全球 O_K 列消元。

故本稿 joint Fitting 模 V 在这些 primes 上精确等同于

im(O_(K,p)^s → ⊕_i coker R_i^edge)，

映射由 B_i^edge 纵叠给出。这不是只说“存在低秩修正”，而是明确保留 determinant、新 prime 及共同 border 的小阶 presentation。

### 7.1 消元系数没有隐蔽指数增高

K_(I,I)^(−1)=Σ_(j≥0) U_j(t_i/2) T^j（有限和），其中

U_0=1，U_1=t_i，U_(j+2)=t_i U_(j+1)−U_j。

由于 t_i=ζ+ζ^(−1)，ζ^M=1 且 ζ≠±1，U_j 在 j 上 M 周期，且每个实嵌入下绝对值由只依赖 M 的常数界住。因此这一步消元本身没有额外的指数高度费用。R_i^edge 仍含原投影尾列，故这不等于最终 determinant 的高度只有 O(n log n)。

### 7.2 共同边界变成明确的双通道稀疏 border

每条固定 d=p−q 的对角线，relation

e_j−t_i e_(j+1)+e_(j+2)=0

只留下最靠右上的两个终端基向量；长度1的最外两条对角线各留一个。这精确给 4n−4 个 edge 坐标。

边界 x^(Mj)、y^(Mj) 分别落在 d=Mj、−Mj，常数落在 d=0，不同边界列的终端对角线互不重合。若该对角线从 e_0 到 e_m，保留 e_(m−1),e_m，则

[e_(m−r)]=(U_(r−1),−U_(r−2))，r≥1；[e_m]=(0,1)，其中 U_(−1)=0。

连续 U 满足 U_j²−U_(j−1)U_(j+1)=1，故每个二元向量 primitive。对于 n=L+a+1，所选每条边界对角线长度≥a+1，B_a 只是同一双通道中的 a-step 变换。

对 nullvector 的双通道 moment state [m_j,m_(j+1)]^T，变换矩阵是

R(t_i)=[0,1;−1,t_i]，det R=1， R^(2a)=−I。

N12 的 a=3、t_i²=3 给精确式

R(t_i)^3=[−t_i,2;−2,t_i]，(R(t_i)^3)²=−I。

所以剩余问题已经是：这个 4n−4 阶 edge presentation 的 cokernel，经过 s 个互不重合的 primitive 二通道 border 后，是否有足够小的可见 torsion norm。双 chirality 正是每个二通道中仍未证明消失的交叉项；只取模 Q_i 并不能把它们抹掉。


### 7.3 利用 M-step 后，所有边界列只剩同一个固定二元向量

对选定对角线 d=±Mj（常数为 d=0），从其左下初始点编号 e_0,…,e_m，其中

m=n−1−|d|=M(k−j)+a。

原 B_0 的该列是 e_0，B_a 的该列是 e_a。由上一节的终端公式及 U_j 的 M 周期性，**每个 j 都精确得到**

B_0^edge=(U_(a−1)(t_i/2),−U_(a−2)(t_i/2))，
B_a^edge=(0,1)。                                      (10)

两个坐标按 e_(m−1),e_m 排序，并放在各自 d 对角线的独立坐标对中。这里沿负指标延拓 U_(−1)=0、U_(−2)=−1，故末端 e_m 的公式也一致。

N12 的 a=3、t_i²=3 因而是特别简单的

boxed: B_0^edge=(2,−t_i)， B_3^edge=(0,1)。             (11)

无 k 或 j 的系数增长。

进一步，u=U_(a−1)(t_i/2) 满足

(4−t_i²)u²=4，

因为 ζ^a=±sqrt(−1)，等价于 sin²(a iθ)=1。u、4−t_i² 都是代数整数，因此 u 在所有不在2上方的素理想处是 unit。故 (10) 的两类 sign border，在每条选定对角线的两个终端坐标上，于所有奇好 prime 处构成一个完整局部基。

这精确说明：正、负 boundary 选择的是同一二维终端空间中的两个独立方向。半周期平方−1没有把这两个方向变成同一个方向；要在真实 b_q 中消掉新 prime，仍须证明实际 edge cokernel/双线性配对对这些方向有额外退化。


### 7.4 原稿 n=Mk+1、两个 offset 的共同 inclusion 也完整保留

上述 bulk 列关系与 A 无关。因此直接用于原 MONOMIAL_SIGNED_KERNEL 的 n=Mk+1、A_i∈{1,h+1} 时，仍精确得到各 source 的 4n−4 阶 edge presentation。

此时每条选中 d=±Mj 对角线的 m=M(k−j)。周期性给原 B 的每一列都恰为该对角线的**最后一个终端坐标** e_m：对长度≥2的对角线写成 (0,1)；最外两条长度1的对角线（j=k）只有该一个坐标，系数为1。故缩减后的 B^edge 仍是独立于 i、A_i 的共同 0/1 inclusion。

于是原族在 cutoff 外的真正剩余模块可明确写为

F^edge=⊕_i coker_(O_(K,p)) R_(n,A_i)^edge(t_i)，
V^edge=im(O_(K,p)^s --共同终端 inclusion--> F^edge)。

它与 §§1–2 的原 V_p 精确同构。缩减只去掉 unimodular bulk，没有删掉任何新 prime；大 prime 的 joint Fitting 问题已定位为这些 4n−4 阶矩阵的共同终端可见 torsion。
