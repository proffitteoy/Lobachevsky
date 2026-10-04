# 稀疏 stripe 的真实 Schur 族、精确参考像格与全素数 8k+2 阶接口

2026-10-04。新辅助数记 b_q^stripe；它与 full-box 主稿使用相同原 period、边界和正核，但更换内部空间，**不是声称同一个数值的 b_q**。原猜想未解决。本文给出全阶代数／格定理，并明确保留参考 Gram 的新分子素数；不以小例承担无限阶预算。

## 1. 空间与合法 trial

固定偶数 M≥4，h=M/2，k≥1，L=Mk，t=xy。令

V=span_Q{x^p y^q:0≤p,q≤L，p−q≡0 mod M}，
D=dim V=Mk²+2k+1，s=2k+1。

按 d=p−q=M j（−k≤j≤k）分解，有 2k+1 条 t-chain。第 d 条为

e_(d,r)=x^(max(d,0))y^(max(−d,0))t^r，0≤r≤m_d=L−|d|。

于是 D=Σ_d(m_d+1)。边界 B=(1,x^M,…,x^L,y^M,…,y^L) 是每条 chain 的首项，仍为共同 0/1 inclusion。

旧 half-step-even 空间的单项式是 x^(hu)y^(hv)，u+v 偶，因此 h(u−v) 是 M 倍数，全部落在 stripe 同余类。其 Jacobi trial 与相应边界 lift 的差为 (1+t^h)p。沿每条 t-chain 除以首一多项式 1+t^h 不改变 p−q，同样保留该同余类。原 trial 双次数≤L，故 p 的双次数≤L−h。

对原源 Q_i(t)=1−t_i t+t²，Q_i|(1+t^h)，所以

(1+t^h)p=Q_i[(1+t^h)/Q_i]p，
deg_x,deg_y([(1+t^h)/Q_i]p)≤L−2。

括号内多项式的每个单项式仍满足 p−q≡0 mod M，因而属于 V。原全部 Jacobi trial 在新内部 Q_i V 中合法，不只是一个次数上的类比。

原核 ρ_i=t^(a_i)/Q_i，a_i∈{0,h}，A_i=a_i+1。内部、交叉与参考分别为

D_i=∫∫t^(A_i−1)Q_i(t) vv^T dxdy，
E_i=H_(A_i) B，
H_A=(1/[(p+r+A)(q+s+A)])_(p,q),(r,s)∈V。

H_A 是正定的 **restricted Hilbert tensor**，不是两个小 Hilbert 矩阵的 tensor product。写 H_A^[j] 为分母中 A 同时替换为 A+j，则

S_j=H_A^(−1)H_A^[j]，
K_A(z)=I−zS_1+S_2，
D_i=H_(A_i)K_(A_i)(t_i)。

H_A^(−1)E_i=B 精确成立。继而照原主稿构造完整非对称 Schur block，得到新的 b_q^stripe=det(Σ_i w_i T_i^stripe)∈K。没有扩域，没有添加第二 period；指定关系下仍严格正。因为同一组 trial 合法，原解析主项 −(8log2+2π)k² 保留；其它实嵌入采用原合法 tail trial，仍只付 O_(M,q)(k)。这里只继承已证明的 trial 上界，不声称两个 Schur 补相等。

## 2. 两个容易混淆但不同的 edge 数

令 W=V+tV+t²V 的单项式 span。

- 每条 chain 向末端延长两项，所以 e=dim(W/V)=2(2k+1)=4k+2
- Q_z v 的列只有末两项会离开 V；最外两条 chain 原本只有一项，各只贡献一列。因此逃逸列数恰为 f=2(2k−1)+2=4k
- bulk I 的大小为 D−4k；其列 e_r−z e_(r+1)+e_(r+2) 完全在 V 中

按 chain 及 r 递增排序，bulk 的方形主块为 I−zT+T²，T nilpotent，det=1，逆属于 Mat(Z[z])。因此 K_A(z) 可在 Q(z) 上精确消成 4k 阶有理 edge 矩阵，det 不变。但是参考投影可能有任意大新 prime；这一步不能未经核查就在所有整数局部环上称为 unimodular 消元。

下面给一个不排除这些 prime 的全局整 presentation。

## 3. 同时清 S_1、S_2 的精确参考像格

令 X=W\V 的 e=4k+2 个外部单项式按固定次序排列。令 T_A 是 V 与 X 的交叉 Gram。定义

P_A=[I_D | H_A^(−1)T_A]，
Λ_A=P_A Z^(D+e)⊂Q^D。

这是投影 Π_A(W_Z) 的像格，包含 Z^D。其指数记 δ_A=[Λ_A:Z^D]。这一定义直接针对所需两个乘法，既没有给所有 D 列同乘一个粗分母，也没有丢弃 H_A 的 numerator primes。

给出可计算的全阶公式。置

c_A=2L+A+2，d_A=lcm(1,…,c_A)²，
G_A=d_A H_A，F_A=d_A T_A。

G_A、F_A 都是整矩阵：W 的每变量次数最多 L+2，故积分分母的每一因子不超过 c_A。令

g_A=gcd{[G_A,F_A] 的全部 D×D minors}>0。

则精确有

δ_A=det G_A/g_A=d_A^D det H_A/g_A。                 (1)

证明：J_A=[G_A,F_A] 的整数列格的 covolume 就是 g_A，而 Λ_A=G_A^(−1)im_Z J_A。由于 H_A 正定，det G_A>0，故 covol(Λ_A)=g_A/detG_A=1/δ_A。

令 ℋ_A 为 J_A 的列 Hermite 正规形整基，detℋ_A=g_A。取

C_A=ℋ_A^(−1)G_A。

因为 G_A 的列已在 im_Z J_A 内，C_A 是整数矩阵；进一步

C_A P_A=ℋ_A^(−1)[G_A,F_A]∈Mat(Z)，det C_A=δ_A。

所以同时有

C_A S_1， C_A S_2， C_A K_A(z)∈Mat(Z[z])。         (2)

这里 C_A 只依赖 M,k,A，不依赖 z、关系方向 q 或原 period。它是实际投影像格的整坐标变换，而不是假定 H_A^(−1) 整。

## 4. 完整辅助数的分母接口与参考 prime 的正确抵扣

设 a_top=lcm(1,…,2L+h+1)²，沿用原有限边界矩清分母。对每个 source 定义

U_i=det(C_(A_i)K_(A_i)(t_i))∈O_K\{0}。

完整 block 的第 i 个内部行先左乘 H_(A_i)^(−1)，再左乘 C_(A_i)；顶部 s 行乘 a_top。其四块分别是整数的顶部边界、顶部交叉、C_(A_i)B、C_(A_i)K_i。因此

b_q^stripe=Z_q^stripe/[a_top^s ∏_i U_i]，
Z_q^stripe∈O_K，且关于 q 齐次 s 次。              (3)

U_i 与 q 大小无关。更具体地，由 (1) 得到全阶精确恒等式

U_i=δ_(A_i) det D_i/det H_(A_i)
   =(d_(A_i)^D/g_(A_i)) det D_i。                 (4)

这解释为什么参考新 prime 不应重复计费。对任何 residue characteristic p>c_A 的素理想，d_A 是 unit，H_A、T_A、D_i 都整。令 ν 为该 DVR 的赋值，则

ν(δ_A)=ν(detH_A)−ν(g_A)，
ν(U_i)=ν(detD_i)−ν(g_A)，                        (5)

其中 0≤ν(g_A)≤ν(detH_A)。因此在 detH_A 的一个新 prime 处，投影坐标确实可能有极点，但只要 detD_i 是 unit，ν(U_i)=0；参考 prime 本身不自动成为真实 b 的极点。公式 (3) 仍只是完整分母的上界，Z_q^stripe 与分母还可继续约消。

同一 q-independent 底行 joint-Fitting 改善可照旧作用于整数块 C_A K_A、C_A B；本文没有把各 source 可见模先拆成彼此独立之和。

Archimedean 上，0<Q_i,σ(t)≤4，故 detK_i,σ≤4^D。于是得到完全明确的预算接口

log N d_K(b_q^stripe)
 ≤2rs ψ(2L+h+1)+r Σ_i logδ_(A_i)+rℓD log4。      (6)

D=Mk²+2k+1 把最后一项从 full-box 的 O(M²k²) 降为 O(Mk²)。但是目前没有证明 logδ_A 的所需尖锐 O_M(k²) 常数；不能把“只有 4k 逃逸列”当成这种估计。一般式 (1) 是精确费用接口，不是已经完成的预算胜利。

## 5. 不排除任何参考 prime 的 8k+2 阶 presentation

这比只在参考-good prime 处取 4k 阶矩阵更稳妥。

取投影的饱和整数核

R_A=ker(P_A:Z^(D+e)→Λ_A)，rank R_A=e。

因为 Λ_A 为自由 abelian group，R_A 是 primitive 子格；任选一个整数基矩阵 N_A∈Mat_((D+e)×e)(Z)。由 exact sequence

0→R_A→Z^(D+e)→Λ_A→0

可把 N_A 补成一个 unimodular 整矩阵。无需设参考 determinant 的任何 prime 为 unit。

令 M_Q(z)∈Mat_((D+e)×D)(Z[z]) 是 Q_z(t)V 在 W 单项式基中的真实乘法系数矩阵。显然

P_A M_Q(z)=K_A(z)。

因此方阵 [N_A | M_Q(z)] 精确 presentation

Λ_A⊗Z[z] / K_A(z) Z[z]^D。                      (7)

在一组 Λ_A 整基中，其 determinant 为 ±det(C_A K_A(z))。这个等式也可由把 N_A 补成 unimodular 矩阵后做块消元直接得到。

现在把 D−4k 个 bulk Q-columns 排到最前，把相应 V-bulk rows 排到最前。左上块恰为 I−zT+T²，det=1，逆整。用整初等块消元全部删去，得到

Rhat_A(z)∈Mat_((8k+2)×(8k+2))(Z[z])，
det Rhat_A(z)=±det(C_A K_A(z))，
coker Rhat_A(z)≅Λ_A[z]/K_A(z)Z[z]^D。            (8)

计数为 (D+e)−(D−4k)=e+4k=8k+2。两个消元侧矩阵都在 GL_(D+e)(Z[z]) 中；这是**所有 prime 同时成立**的整数 presentation。它不需要把 Λ_A 当成原 monomial 格，也不删除 reference-prime torsion。

更明确的构造法：按 bulk I、剩余 monomial E、外部 X 排行，按 bulk Q、核 N_A、剩余 Q 排列，则

[N_A,M_Q]（重排后）=[A_0,B_0;C_0,D_0]，
Rhat_A=D_0−C_0 A_0^(−1)B_0。

这足以逐阶直接生成小矩阵，不需要求逆 K_A。

在 p>c_A 且 detH_A 为 unit 的参考-good prime 处，P_A 整，Λ_A=V_Z 局部化，核关系可单位消去外部 e 个生成元；(8) 再降回 §2 的 4k 阶有理 edge presentation。对 H_A 的新 prime 则必须保留 (8)，或者另外证明相应饱和关系可抵扣；不能沿用 full-box 的仅按数值 cutoff 定义的 good-prime 范围。

### 5.1 共同边界没有被整格改变弄丢

在 (7) 的 W 生成元中，边界就是 V 中的各 chain 首项。消 bulk 只用原 Q recurrence。因此在 z=t_i=ζ_i+ζ_i^(−1)、ζ_i^M=1、ζ_i≠±1 时，长度 m_d=M(k−|j|) 为 M 倍数，Chebyshev recurrence 的 M 周期性给

[e_(d,0)]=[e_(d,m_d)]。

每个边界列均化到该 chain 的最后一个 monomial 生成元，外部 X 坐标全0。不同边界列的 terminal 互不相同，故 (8) 中仍是独立于 i、A_i 的共同 0/1 inclusion。这个同构是全素数整关系，不只在参考-good prime 成立。

由此，把 Rhat_(A_i)(t_i) 直和后的共同 terminal image 作为 Vhat，则真正的 joint Fitting bound 为

d_K(b_q^stripe) | (a_top)^s Fitt_0(Vhat)。          (9)

它与 (3) 的同一个真实 b_q^stripe 相容，而不是改用另一个低维 trial determinant。

### 5.2 未证明的高度不能从“小阶”消失

bulk 消元逆的系数是 U_j(z/2)。在实际 z=t_i 上它们有 M 周期，各嵌入有只依赖 M 的界；这一步没有隐藏的指数系数增长。然而核基 N_A、或等价的投影格 C_A，可能含参考 Gram 的大 numerator primes 和高系数。式 (8) 的阶仅 O(k)，不意味着条目高度 O(log k)，也不自动给 (6)/(9) 所需常数。

### 5.3 饱和核的 Plücker 坐标与共体积：明确未控 height 在哪里

以下 N_A 量词始终是“整个饱和整数核 R_A 的一个 Z-基”，不是任意有理 nullspace basis，也不是把分母逐列乘掉后未检查指数的子格。

仍写 J_A=[G_A,F_A]，g_A 为其 maximal-minor gcd。对任意 e 行子集 I，primitive wedge 的互补 minors 公式给

 det(N_A)_I = ε_I det(J_A)_(I^c)/g_A，                (10)

符号可由共同 orientation 一次固定。证明：两组 minors 均给同一个有理 orthogonal-complement Plücker 点；N_A 的 wedge 因饱和性而 primitive，J_A 的全部 maximal minors 除以 g_A 后也 primitive，因此比例仅 ±1。

特别取 I 为最后 e 个外部坐标行，得到

|det(N_A)_X|=detG_A/g_A=δ_A。

所以核基的 Plücker height 至少 δ_A。参考大 numerator primes 并未因选用了饱和核而消失。

Cauchy–Binet 进一步给出完全精确的 Euclidean 共体积公式，令 X_A=H_A^(−1)T_A：

covol(R_A)=sqrt(det(N_AᵀN_A))
          =sqrt(det(J_AJ_Aᵀ))/g_A
          =δ_A sqrt(det(I_e+X_AᵀX_A))。              (11)

最后一个式子只用 J_A=G_A[I_D,X_A] 和 Sylvester determinant identity。

实条件数确实只能估 (11) 的第二因子：H_A 是 (L+1)² 阶 full Hilbert tensor 的主子矩阵。由 shifted Jacobi 的整系数展开及 norm²=1/(2j+A)，full 一变量 inverse 的 norm 为 exp(O_A(L))；tensor 后仍是 exp(O_A(L))。主子矩阵的最小特征值不低于 full 矩阵的最小特征值，因此 ||H_A^(-1)||≤exp(O_A(L))。T_A 的元素绝对值≤1/A²，故 ||X_A||≤poly(D,e)exp(O_A(L))。

因 e=O(k)、L=Mk，得到

0≤log covol(R_A)−logδ_A=O_M(k²)。                  (12)

这不界定 δ_A，也不允许写“存在系数 exp(O(k)) 的饱和核基”。目前关于核整 height 的可用结论是 (10)–(12) 的精确 minor/共体积接口；取得某种小 height 基及其最优费用仍需要新的算术估计。实投影系数的 exp(O_M(k)) 界与共同整数分母是不同对象。

## 6. 一个最小、精确诊断证书

只取 (M,k,A)=(4,1,1)，V 的顺序为

1，y⁴，xy，x²y²，x³y³，x⁴，x⁴y⁴。

精确计算得到

det H=24673043/57892131675000000000000，
24673043=23·37·79·367。

其中 moment cutoff c_A=11。乘 t 压缩的一项已是

(S_1)_(1,y⁴)=−111742261565/12087027689184，
12087027689184=2⁵·3⁷·7·23·37·79·367。

所以 cutoff 外的四个参考 numerator primes 都在一个实际压缩 entry 中可见；“restricted H 的逆仍只含旧 Hilbert 小 prime”是错误的。

本例精确投影像格指数为

δ_A=2¹⁴·3¹¹·7⁸·11⁴·23·37·79·367。

该例也核验饱和整数投影核、完整 polynomial pencil 的 lift、全素数 10×10 整 presentation，以及实际 M=4 源 z=0 处 detRhat=±U 的精确式。脚本与结果：check_stripe_minimal_certificate.py、minimal_certificate.json。只是一例；全阶结论来自 §§1–5 的证明。

## 7. 本次得到的选择依据

1. 新 stripe 家族合法，原 CJ trial 与共同边界完整保留；每 source 内部维数为 Mk²+2k+1
2. 两个 edge 数明确不同：pencil 逃逸列4k，参考投影额外单项式4k+2
3. δ_A、C_A 与全部真实 U_i 都有全阶精确整数格／maximal-minor公式；无遗漏任何 numerator prime
4. 有全 prime 的 8k+2 阶整 presentation，和参考-good prime 下的4k阶版本；共同终端边界仍是0/1
5. 参考新 prime 破坏 full-box 的小-prime-only 参考优势，但通过 (4)–(5) 可见它们并非自动增加真实辅助数分母。还不能据此宣称 stripe 不可能，也不能据此声称预算胜出
6. 下一步具体对象是 Rhat 的 joint terminal-visible torsion 或 δ_A 的真实渐近费用；低维化本身没有给出该估计

## 8. N12 特例：内部 determinant 的范数只付 O(k)，剩余费用精确落在 δ

本节接入另一条独立推导的有限秩压缩估计，并在本 stripe 上给出直接证明。限定 M=12、K=Q(√3)、z 的两个实共轭为 ±√3；A 可以是本族实际需要的1或7。不能把下面 Q_+Q_- 的特殊恒等式无说明地用于任意 conductor。

在参考 L²(t^(A−1)dxdy) 中，令 P 是到 V 的正交投影，

T=P t|_V，D_def=P t²|_V−T²。

这与前文实际内部 Gram D_i 的记号不同。由乘法 t 为 [0,1] 上的正 contraction，

0≤T≤I，
D_def=((I−P)t|_V)^*((I−P)t|_V)≥0，
D_def≤T−T²≤(1/4)I。                                (13)

每条 stripe 的 t-chain 恰有一个末项乘 t 后离开 V；这些新单项式在多项式商空间中线性独立。正定内积下 (I−P) 的核就是 V，所以

rank D_def=2k+1=:r_e。                              (14)

以任意 orthonormal 参考基表示，两个共轭 pencil 为

K_+=Q_+(T)+D_def，Q_+(u)=1−√3u+u²≥1/4，
K_−=Q_−(T)+D_def，Q_−(u)=1+√3u+u²≥1。

因此 Q_+^(−1/2)D_defQ_+^(−1/2) 的非零特征值至多1，另一共轭对应特征值至多1/4，两者 rank 都是 r_e。于是

detK_+≤2^(r_e)detQ_+(T)，
detK_−≤(5/4)^(r_e)detQ_−(T)。

Q_+(T)、Q_−(T) 都是同一 T 的多项式，且

Q_+(T)Q_−(T)=I−T²+T⁴≤I。

相乘得到全阶精确上界

0<Norm_(K/Q)detK_A(√3)≤(5/2)^(2k+1)。               (15)

这不是从 full-box 移植某个负的 k² 常数，也没有给 stripe 谱测度添加未经证明的渐近假设。

真实整数 U=δ_A detK_A(√3)，所以

0<Norm_(K/Q)U≤δ_A²(5/2)^(2k+1)，
log Norm U≤2logδ_A+(2k+1)log(5/2)。                  (16)

因此在 N12 中，式 (6) 的内部正维数费用 rℓDlog4 可完全换成 ℓ(2k+1)log(5/2)，留下

log N d_K(b_q^stripe)
 ≤4s ψ(2L+7)+2Σ_i logδ_(A_i)+ℓ(2k+1)log(5/2)。     (17)

全部 projection／reference 的有限处费用仍由真实指数 δ_(A_i) 保留。式 (17) 本身没有证明它小，也没有取消顶部 finite-moment 费用；它把内部范数的困难准确转化成参考投影像格的算术大小或进一步的 joint ideal 抵扣。
