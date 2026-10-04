# 二次 pencil 的投影像格：全阶精确小素数整因子

2026-10-03。针对原 MONOMIAL_SIGNED_KERNEL 的同一个辅助数；不修改主稿或 manifest。本结论也适用于后来同 A=1、B_0/B_a 的边界平移版。

## 结论先行

写 c_m^[A]=binom(2m+A−1,m)，并令

p_m(x)=P_m^(0,A−1)(2x−1)，
g_(n,A)=content(p_(n+1)−p_n)，
δ_(n,A)=c_n^[A] c_(n+1)^[A]/g_(n,A)。

这里 content 是整系数的正 gcd。原二次规范化矩阵记

K_(n,A)(z)=I−z S_1⊗S_1+S_2⊗S_2。

存在一个完全显式、与 z 无关的整数矩阵 C_(n,A)，使

det C_(n,A)=δ_(n,A)，
(C_(n,A)⊗C_(n,A)) K_(n,A)(z) ∈ Mat_(n²)(Z[z])。

因此

U'_i=δ_(n,A_i)^(2n) det K_(n,A_i)(t_i) ∈ O_K，
b_q=Z'_q/(a^s ∏_i U'_i)， Z'_q∈O_K。

原稿的 Λ_(n,A)=c_n^[A](2n+A)(2n+A+1) 给出的 U_i 与新数满足精确恒等式

U_i=G_(n,A_i) U'_i，
G_(n,A)=[g_(n,A)(n+1)(n+A)(2n+A)(2n+A+1)]^(2n)。

所以对原稿**同一个**完整 numerator 有

Z_q=(∏_i G_(n,A_i)) Z'_q。

这是真实的、对全部 q 同时成立的整因子，既不要求 period 关系，也不要求 q=0 基准。它只消去已知小素数的冗余；剩余 U'_i 仍完整保留并覆盖所有尚未约去的新素数。

特别 A=1 时

g_(n,1)=2， δ_n=binom(2n,n)binom(2n+2,n+1)/2，
G_n=[4(n+1)^3(2n+1)]^(2n)。

log G_n=O(n log n)，log δ_n=4n log 2+O(log n)。故此因子**没有**改善旧 8 log 2·n² 的内部清分母主项，不能称预算胜出。

## 1. 先计算一维投影的整数像格

令 Π:Q[x]_(≤n+1)→Q[x]_(<n) 是 x^(A−1)dx 的正交投影，在单项式基中为

P=H_n^[A]^(−1) H_(n,n+2)^[A]=[I_n | v_n | v_(n+1)]。

定义满格 L=P Z^(n+2)⊂Q^n。因为 P 的前 n 列是 I，Z^n⊂L。下面证明

[L:Z^n]=δ_(n,A)。

投影的有理核由 p_n,p_(n+1) 张成。令 V 是这两个整系数列组成的 (n+2)×2 矩阵，最后两行的 minor 等于 c_n c_(n+1)。Plücker 对偶给：P 的每个 n×n minor 等于 V 的互补 2×2 minor 除以 c_n c_(n+1)，差一个符号。可直接把 V 最后两行化成单位矩阵，再由 P=[I|v|w] 核方程核验；无需猜测 resultant 因子。

设 V 的两列系数为 u_j,v_j。Jacobi 端值 p_n(1)=p_(n+1)(1)=1 给 Σu_j=Σv_j=1。令 w=v−u。每个 2-minor

m_jk=u_j v_k−u_k v_j=u_j w_k−u_k w_j

都被 content(w) 整除。反向有精确的整数线性组合

Σ_j m_jk=v_k−u_k=w_k。

所以所有 2-minor 的 gcd **恰好**为 content(p_(n+1)−p_n)=g_(n,A)，不是仅由一个端值猜出的 gcd。

满秩有理生成矩阵 P 的 n-minor 所生成的有理理想就是像格的 covolume 理想。故 covol(L)=g/(c_n c_(n+1))，即所述指数 δ。等价地，δ 是 P 的全部最大 minor 的最小共同整数分母。

## 2. A=1 的全阶 gcd=2

标准的相邻 Legendre/Jacobi 恒等式（亦可由 Rodrigues 比较系数直接证）为

P_(n+1)(2x−1)−P_n(2x−1)
=2(x−1) P_n^(1,0)(2x−1)。

右边除以 2 是整系数多项式，且在 x=0 取值 (−1)^(n+1)，所以 primitive。因此差的 content 恰为2。结合上一节的整数线性组合，这证明全部 2-minor 的 gcd 在**所有 n≥1**上恰为2。

一般固定整数 A≥1 时，也有 1≤g_(n,A)≤2n+A+1：g 整除差在 x=1 的导数，而

p_m'(1)=m(m+A)，
p_(n+1)'(1)−p_n'(1)=2n+A+1。

因此 g 的大小至多多项式，δ 的二次级费用不能由这里消失。

## 3. 明确的整数基构造

δP 是整矩阵：所有 P 的单个元素都是带单位列的最大 minor，故分母整除 δ。

计算整数列格 (δP) Z^(n+2) 的列 Hermite 正规形基 H（n×n，取正 determinant），置

S=H/δ， C=S^(−1)=δ H^(−1)。

S 的列是 L 的有理基。由 Z^n⊂L 可知 C 是**整矩阵**，且 CP 是整矩阵；又 det C=δ。此算法只做固定参考格的精确整数线性代数，不依赖 z、q 或 period。

二变量乘 Q_z(xy)=1−zxy+x²y²，把次数<n 的 box 送入次数≤n+1 的 box。其单项式系数矩阵 M_Q(z) 在 Z[z] 上；正交投影是 P⊗P。因此

K_(n,A)(z)=(P⊗P)M_Q(z)，
(C⊗C)K_(n,A)(z)=((CP)⊗(CP))M_Q(z)

完全整。det(C⊗C)=δ^(2n)，得到 U'_i 的整性。

## 4. 它确实清同一个完整 Schur determinant

原稿将内部左乘 H_i^(−1) 后，下方交叉恰为共同整数 inclusion B_i；B_i 可以是 B_0，也可以是平移的 B_a，只要次数<n。再将第 i 个内部块的行左乘 C_i⊗C_i：

- 内部块变为整数矩阵 (C_i⊗C_i)K_i
- 下方交叉变为整数矩阵 (C_i⊗C_i)B_i
- 顶部 s 行仍只须原稿的 a 清 moment/finite-sum 分母

没有右侧列缩放，也没有增加边界 denominator。故这个完整整数 block determinant 正是 a^s(∏U'_i)b_q。其顶部关于权仍线性，Z'_q 仍齐次 s 次。

而原稿完整 block determinant 是 a^s(∏U_i)b_q。两者比较产生 Z_q=(∏G_i)Z'_q，而非仅仅证明显示 moment entries 有小分母。

最后，由

c_(n+1)/c_n=(2n+A)(2n+A+1)/[(n+1)(n+A)]

可直接算出

Λ²/δ=g(n+1)(n+A)(2n+A)(2n+A+1)，
U/U'=(Λ²/δ)^(2n)=G。

## 5. 证书与适用边界

check_exact_cancellation.py 在 core3 做两个固定投影格证书 (A,n)=(1,3),(7,2)，以及一个 16×16 rational half-period resolvent 恒等式检查。结果在 exact_checks.json。所有全阶结论由以上证明给出，有限检查不是证明的替代。

这份结果既没有证明大新素数的 joint cancellation，也没有证明 Milnor 原猜想。它为后续 Smith/observable module 分析剥离了一个确定的、完整 numerator 中确实存在的小素数整因子。
