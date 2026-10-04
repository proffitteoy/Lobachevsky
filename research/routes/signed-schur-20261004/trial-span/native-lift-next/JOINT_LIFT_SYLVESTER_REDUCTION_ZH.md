# Native resonance：完整高高 lift 可被真实高列吸收，但下一层 joint 仍剩 regular block

2026-10-04。只处理 alpha=1/6、p=6n+1、N=2k、n=2N-r、0<=r<k 的 native plus；记 D=N-r-1、L=floor(D/2)+1、h=floor(r/2)+1。当前已证的 p^(2L) 不重复计费。本稿给出一项无 H0 逆的真实 lift 消元；它本身不声称新增共同因子。

## 1. 参数差商是精确 Jordan lift

临时把 alpha 记为变量 a，a0=-n、delta=a+n，最终 a=1/6、delta=p/6。对 j<L 置 m=N-2j、m'=D-2j，定义

c_j(a)=(-1)^(m-m') (a)_m m'!/[(a)_(m') m!]。

该函数在 a0 及实际 a 的相关 p-adic 邻域无极点，且 c_j(a0)=binom(n,m)/binom(n,m') 为单位。完整反射身份在特征零专门化 a=a0 时已成立，因此

H_j(a)=[P_(N,j)(a)-c_j(a)P_(D,j)(a)]/(a+n)

在 a0 正则，系数属于 Z_(p) 的相应局部参数环。它不是任意选取的模 p lift。精确有

(L_a+lambda_N(a))H_j=-(r+1)c_j(a)P_(D,j)(a)。                  (1)

原因是 lambda_N-lambda_D=(r+1)(a+n)。实际 correction 映射 q(P)=(B(P)-P)/(1+XY) 是整线性的，故同一差商身份逐项传到真实 quotient。

## 2. 真实高商与对称 Sylvester 核

一变量 J_a X^i=i(i-1+a)X^(i-1)+(N-i)(N+i+a+1)X^(i+1)。在 a0，V_D=span(1,...,X^D) 是 J_a0 的不变子空间。令 Jbar 为 V_N/V_D 上的矩阵，按 X^(D+1),...,X^N 排序，维数 d=r+1。

Jbar 对角为零，相邻两个方向的系数全非零：lower 为 i(i-1-n)，raising 为 (N-i)(i-D)。上述整数因子的绝对值均小于 p。因而 Jbar 是不可约三对角矩阵，循环，最小多项式次数恰为 d。

记 rho(P)=[X^aY^b]P 的高高系数矩阵，a,b=D+1,...,N。原 PDE 是 (J_X+J_Y)P=0。把 (1) 乘 X+Y 再投影，高高投影下 (X+Y)P_D 为零。因此原每个高列和每个真实差商 lift 都满足

Jbar T+T Jbar^T=0，T=T^T。                                 (2)

(2) 的对称解空间恰有 h=ceil(d/2) 维，不需谱分解：取可逆对角 S 使 Jbar S=S Jbar^T，取交替符号对角 Pi，使 Pi Jbar=-Jbar Pi。任何解可唯一写成 T=f(Jbar)Pi S、deg f<d；对称条件恰为 f(Jbar)=f(-Jbar)，故 f 只能含偶次项。

## 3. 原来的 h 条高列确实张成该核

原高列是 j=L,...,k。其最高 X^N strip 在 a0 精确为

[X^N]P_(N,j)=binom(r,N-2j) Y^N Legendre_(2j)(1/Y)。          (3)

binomial 因子为单位。取高 strip 的 h 个系数 Y^(N-2a)、a=0,...,h-1。除去各列非零的 Legendre_(2j)(0)，对应矩阵条目是

(-1)^a/(2a)! prod_(b=0)^(a-1) [theta_j-2b(2b+1)]，
theta_j=2j(2j+1)。                                         (4)

这是 degree a 的多项式求值矩阵。theta_j-theta_i=2(j-i)[2(j+i)+1] 全是单位，所以 Vandermonde 判别保证 (4) 可逆。于是原高列的高高投影是 (2) 的一组基。

因此存在唯一矩阵 A=(A_jh) over F_p，使所有真实 lift 的高高投影满足

rho(H_j(a0))=sum_(h=L)^k A_jh rho(P_(N,h)(a0))。             (5)

(3)(4) 给出 A 的有限、多项式插值表达；不需 H0、源权、原 Gram 或任何 rank 搜索。取 A 任意 Z_(p) lift。

## 4. 对真实 q 的传递，及 K 的无逆消元

令 sigma(q) 是 q 在 X,Y 两变量指数 D,...,N-1 的方形 coefficient block。因为 B 只含轴项，P 与 q 的高高块满足

rho(P)_(a+1,b+1)=-sigma(q)_(a,b)-sigma(q)_(a+1,b+1)，
D<=a,b<=N-1，超出 N-1 的项为0。                            (6)

这是可逆的有限上三角转换。故 (5) 同时给出真实 quotient lift 的 sigma 关系。

原 double-pole pairing 是

Q(f,g)=[X^nY^n](1+XY)(w_++w_-XY)fg。                        (7)

每个 q 的各变量 degree<=N-1。要在 (7) 达到指数 n，两个因子的该变量指数都至少 D，故 Q 只依赖 sigma(f)、sigma(g)。设 q_lift=q(H)，q_high=q(P_high)，则

Q(q_lift,q_high)=A Q(q_high,q_high)，
Q(q_lift,q_lift)=A Q(q_high,q_high)A^T。                    (8)

这里 Q 的值在 F_p；(8) 不要求右侧 Gram H0 可逆。以当前文献的 H0=p²D_HH mod p、K=pD_LH mod p 记号，delta=p/6 精确给出

K=(1/6)A H0，
D_LL mod p = G+(1/36)A H0 A^T，                            (9)

其中 G_ij 是 c_i c_j times 实际 moment D(q_(D,i),q_(D,j)) mod p。低 degree quotient 与任何原 q 配对均没有任何 p-pole，因为其每变量 degree<=D-1，乘 W2 后最大指数为 (D-1)+(N-1)+2=n-1。

现在对原始真实低列作同一个 p-local（Z_(p)）整幺模替换

q'_j=q_(N,j)-(p/6)sum_h A_jh q_(N,h)。                     (10)

列变换是在 Z_(p) 上的单位上三角，也保持真实边界/内部定义；p/6 和 A 的 lift 不被宣称属于全 Z。由 (8)(9) 得到

D'_LH integral，D'_LL mod p=G，E'_L integral。              (11)

所以 K 不是被删除，而是被完整真实高列吸收。即使 H0 奇异，(9)-(11) 仍成立；H0 可逆时特别得到真正 Schur 更新 D_LL-K H0^-1 K^T=G。原来不为零的 K 对应的 lift² 正好消去。

## 5. 这还没有给出额外 joint 因子

(10) 后可直接从每条低内部清整行提出 p²，再保留原所有 top、high、low。这重新得到已证 p^(2L)，没有增加预算。

下一层不能以 G 单独替代完整 Z。先在两个轴上作交换 +/- 的单位变换，限制到 plus sector。若 r 为奇数，原 plus 顶部恰有一条过清除行 j=L-1：它的全部 B/E 本来 integral。必须先从该整行提出 p，并同时从 C_plus 提出 p；记这项 gamma_plus=1，r 偶则 gamma_plus=0。接着去掉全部 row clearer 的 p-unit 部分。

记 I 为真实 inactive plus boundary（1,S_1,...,S_(L-1)），T 为真实 active plus boundary（S_L,...,S_k），|I|=L、|T|=h。在上述预处理并提出低内部行的 p^(2L) 后，按 I,T,H,L 排序的完整 residue 精确是

[B_II  B_IT  V^T  W^T;
  0      R    F^T   0;
  0      0     H0   0;
  W      E     T0   G]。                                  (12)

所有 B、E 均是原实际有限 harmonic/moment 的对应 residue；W 是实际 lower-degree quotient 对 inactive boundary 的 regular E。Lift 在 W 中不再出现，因为任何原 q 对 inactive boundary 本来没有 pole。E 和 T0 必须保留；若 H0/R 奇异，(12) 是无逆 presentation。对 U/p^(2L)，相应完整 residue 仍是 [H0,0;T0,G]，不能在 H0 奇异时扔掉 T0。

若 H0 与 R 真正可逆，(12) 的 nullity 等于完整 regular bordered matrix

S_reg=[B_II W^T; W G]                                     (13)

的 nullity。此时 U/p^(2L) 的 residue radical 等于 G 的 radical，但分子仍需 (13)。只凭 self-adjointness 或 (9) 都不能声称 (13) 有线性亏秩。最保守的额外 joint 下界是 min(nullity S_reg, h+nullity G)；预先提出的 gamma_plus 另算一次，不能重复计入。

更准确地，令 Γ_D^+(q) 为相同真实源权、alpha=1/6、degree D 的完整 plus finite border：边界基恰是 1,S_1,...,S_(L-1)，内部恰是 q(P_(D,j))、j=0,...,L-1，保留原有限 harmonic B0 及实际 E,D。若 c=diag(c_j(alpha))，则

S_reg = diag(I,c)^T Γ_D^+(q) diag(I,c) mod p。              (14)

这是单位 congruence。Γ_D^+(q) 作为有理对象只依赖 D 和 source q，不依赖原 N 或 p；原 native k 族的下一 residue 因而递归为真正更低degree的完整 plus border。所有该对象的 entries 在目标 p 处 integral：内部与 inactive boundary 的指数都低于原 pole，相关 harmonic 上限也小于 p。

(14) 只是一层 residue 接口。原较高 p-adic Schur complement 是 Γ_D^+(q)+O(p) 的相应单位 congruence，不能把 Γ_D 自身 determinant 的完整 valuation 直接移植到原较高 block。尚未认证 Γ_D 在正长度 prime 带的统一 numerator 因子。

对全部原 block，两 sector 仍须一起保留；plus 对 minus 正交可使内部 D 分离，但顶部的实际 sector 变换和 clearing 要同时做。本稿不把 (13) 的 plus 结论误报为完整新因子。

## 6. 目前边界

新增的是全 r、真实格、包含 K 的 exact high-lift absorption。它证明有效 low D 的剩余对象是原 lower-degree trial 的 regular Gram，且给出 H0 奇异时也成立的 (8)-(12)。尚未证明 regular bordered block 的正长度带亏秩，故没有新增 p 指数、没有新的二次预算获益，更没有 N12 独立性结论。


## 7. 一个固定 proof fixture

只用 k=3,r=2,p=61、原 source q=(1,-2)，core3。`check_native_lift_absorption.py` 的全部系数/真实 moment 身份通过，约2.6秒，无 prime/rank 扫描：

A=[[55,14],[39,6]]，H0=[[0,23],[23,0]]，K=[[13,38],[23,58]] mod61。

K 非零，但确等于 A H0/6；全部低低 moment 等于 G+A H0 A^T/36，变换后低高 D 全整、低低 D 正好降至 G。实际 E 的全部边界列保持 integral，inactive 部分等于 lower-degree E。

`check_regular_joint_residual.py` 在同一个 fixture 进一步核验 (14) 的剩余对象。inactive plus 边界为 (1,X²+Y²)，G 在 sqrt3=8 与 -8 两处均有显式2×2逆。再消 G，两个真实 boundary Schur residue 分别是

sqrt3=8：[[59,0],[0,48]]，其逆 [[30,0],[0,14]]；
sqrt3=-8：[[4,11],[11,6]]，其逆 [[10,2],[2,27]]。

每个逆都逐 entry 乘法核验。R 在本 fixture 因原 w_-=2 而可逆，H0 也有显式单位反对角。因此本 fixture 的完整 plus 下一 residue 在两 places 都可逆，没有超出 p^(2L) 的 plus 共同层。此处没有构造或求逆大 Gram，最大 inverse 仅2×2；不是 prime 或 rank 扫描。

这不是“所有 prime 带无因子”的结论。但它严格排除了只凭 native 共振、自伴和吸收 K 就声称下一 joint 层普遍退化。剩余新因子必须来自 Γ_D^+ 的可独立证明的特殊 numerator 结构，或其它 sector/prime 机制。
