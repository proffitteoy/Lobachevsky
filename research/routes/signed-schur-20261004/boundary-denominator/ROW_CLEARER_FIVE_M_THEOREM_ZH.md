# 同一 Schur 辅助数的顶部逐行清分母：8M 降为 5M

2026-10-04。只改进原 MONOMIAL_SIGNED_KERNEL 的已知顶部费用，不改变辅助数、内部 box、符号、周期或解析试探。全部 U_i 的新素数继续保留。本文是全阶证明，后附的固定检查不是渐近证据。

## 1. 结论

沿用 M=2h，k≥1，n=Mk+1，s=2k+1，L=n−1。置

D_m=lcm(1,…,m)，D_0=1，T=2n+h−1，a=D_T²，
e=lcm(D_(n+h), M D_(2k))。

对边界单项式的非零变量次数 d∈{0,M,…,Mk} 定义

c_d=e D_(n+d+h)。

常数边界只用 c_0 一次；x^(Mj)、y^(Mj) 各用 c_(Mj) 一次。总顶部 clearer 为

C=e^s D_(n+h) ∏_(j=1)^k D_(n+Mj+h)²。                 (1)

则

- 每个 c_d 都整除旧 a，故 C|a^s
- 同一个 b_q 满足 b_q=Z_new/(C∏_i U_i)，Z_new∈O_K
- 同一个旧完整 numerator 有精确整因子 Z_q=(a^s/C)Z_new
- 固定 M 下 log C=5M k²+o_M(k²)，旧 log(a^s)=8M k²+o_M(k²)

因此这一次从**完整 numerator** 无条件删掉 3M k²+o_M(k²) 的已知有理素数费用；不是把原显示分母随意换小，也没有丢掉 U_i 的新分子素数。

若 r=[K:Q]，单看顶部 norm 费用从 8rM k² 降到 5rM k²。包括原稿内部估计后得到真正的全 prime 上界

log N d_K(b_q) ≤ r log C + ∑_i log|N_(K/Q) U_i|
              ≤ [5r/M+10rℓ log 2] n²+o_M(n²)。       (2)

它仍远未证明小于 CJ=(8 log 2+2π)k²，故原猜想未解决。

## 2. 有限部分的统一公式

对第 i 个源，令 α_j=U_(j−1)(t_i/2)，α_0=0；即

α_1=1，α_(j+2)=t_i α_(j+1)−α_j。

这些都是 O_K 元素，且 α_(j+M)=α_j、α_(j+h)=−α_j。置

H_1(m)=∑_(j=1)^m α_j/j，H_2(m)=∑_(j=1)^m α_j/j²。

因此 D_m H_1(m)、D_m² H_2(m) 均整。

源的 shift a_i∈{0,h}，ε_i=1 或 −1。边界乘积的两个指数 u,v 都是 M 的倍数。去 period 的有限部分严格为

B_i^0(u,v)=−ε_i H_2(u+a_i)                         当 u=v；
B_i^0(u,v)=ε_i[H_1(v+a_i)−H_1(u+a_i)]/(v−u)        当 u≠v。   (3)

证明：将 1/Q_i 的幂级数代入积分，对 u=v 使用 1/(j+u+a_i)²；对 u≠v 做部分分式。利用 M-periodicity 和 half-periodicity 平移求和尾部，即得到 (3)；相等时未写出的周期恰为 ε_iη_i。边界的相等位置正是原 J 的位置。

## 3. c_d 清一个完整顶部行

固定该行的边界 monomial 为 x^d 或 y^d；d=0 时为常数。其它边界的次数 e'≤L。

### 3.1 交叉块

A_i=a_i+1。交叉项为

E_i[(r,t),x^d]=1/[(A_i+r+d)(A_i+t)]，0≤r,t<n。

两个分母分别不超过 n+d+h 与 n+h，故

D_(n+d+h) D_(n+h) E_i[(r,t),x^d]∈Z。

y^d 对称。e 是 D_(n+h) 的倍数，所以 c_d 清该行全部 E_i^T。原稿的右侧内部列缩放为整数矩阵，不会破坏此整性；projection-lattice 新稿的内部左归一化也不改变此顶部交叉块。

### 3.2 非相等有限部分

任一 u≠v 的边界乘积有

|u−v|=M m，1≤m≤2k。

这是同轴的 d+e' 或异轴的 |d−e'|，并不需要用 lcm 到 2n 清这一因子。它整除 M D_(2k)，进而整除 e。

两个 H_1 的指标至多 d+L+h<n+d+h。因此 D_(n+d+h) 清它们的分母，c_d 清 (3) 的整个非相等项。

### 3.3 相等有限部分

相等只能是常数-常数或 x^d-y^d 的配对。因此其指标是 d+a_i≤L+h<n+h。D_(n+h) 和 D_(n+d+h) 都是 D_(d+a_i) 的倍数，故它们的乘积清 H_2(d+a_i)。c_d 也清此项。

w_i∈O_K，所以这些逐源整性在加权顶部行中保持。

## 4. 精确完整 block 与整除关系

原始 block 先将内部左乘 H_i^(−1)，下方交叉成为共同整数 inclusion B。再使用原稿的内部右侧 C_i⊗C_i 清分母；这些内部 block 的 determinant 为 U_i。

把顶部第 d 行乘 c_d，得到一个 O_K 上的完整 block matrix。其 determinant 等于

Z_new=C(∏_iU_i)b_q。

旧矩阵只把这些顶部行改乘 a，内部规范化完全一样。因此两个 determinant 直接给

Z_q=(a^s/C)Z_new。

剩下要核 a^s/C 整数。显然 D_(n+d+h)|D_T，因为 d≤n−1；D_(n+h)|D_T。对任意有理素数 p，

p^[v_p(M)+⌊log_p(2k)⌋] ≤ M·2k=2n−2≤T，

故 M D_(2k)|D_T。于是 e|D_T、c_d|D_T²=a。所有除法都在整数中完成。

这一步是同一个完整 numerator 的因子，不要求任何 ξ_q=0 关系，也没有用坐标轴非零性或有限样本推断。

## 5. 与已证明的 joint Fitting 抵扣兼容

采用 quadratic-cancellation 的内部整数基，A=diag(A_i)、G 为共同边界，下方固定；V=im(O_K^s→coker A)。该稿已有

U'_i=det A_i，U_i=G_i U'_i。

顶部逐行缩放仍不改变底部 [G,A]，故同样的 maximal-minor Laplace 论证给

boxed: d_K(b_q) | (C) Fitt_0(V)。                   (4)

这里 V 正是原稿已定义的同一个 joint 可见 torsion 模，不是重新选择的逐源直和。所有新 prime 仍在 Fitt_0(V) 中，不得在估计时删掉。

等价地，原始 Z_q 又有普适共同整因子

(a^s/C) ∏_i G_i。

若使用局部 length 语言，(4) 为

v_𝔭 d_K(b_q) ≤ v_𝔭(C)+length(V_𝔭)。                 (5)

顶部 clearers 的改进与内部已证的共同因子相乘，不需重做内部格证明。

## 6. 5M 主常数

因 D_(2k)|D_(n+h)，有

D_(n+h)|e|M D_(n+h)，
log e=ψ(n+h)+O_M(1)。

由 (1)，

log C=s log e+ψ(n+h)+2∑_(j=1)^k ψ(n+Mj+h)。

固定 M 的 PNT 在 n≤m≤2n+O_M(1) 上给 ψ(m)=m+o_M(n)，所以

log C=(4k+2)(n+h)+M k(k+1)+o_M(k²)
     =5M k²+o_M(k²)。

仅使用 PNT 时，不能把余项擅自写成 O_M(k log k)。

## 7. 上半区的精确局部支出

设有理素数 p>n+h。自动 p∤M，且 p²>T。于是 v_p(e)=0，并且

v_p(c_d)=1_(p≤n+d+h)。

因此顶部费用在此区段恰为

v_p(C)=2 #{1≤j≤k: Mj≥p−n−h}。                      (6)

在 𝔭|p 处再乘 ramification index e(𝔭/p)。这里只说我们构造的 clearer 的指数；不称它为 b_q 的精确 denominator 指数。

(6) 清楚保留：顶部不再每一行普遍付 p²，而只有高阶的 x/y 行各付一个 p。其上半区总体对 log C 的主贡献是 M k²，低区 p≤n+h 的主贡献是 4M k²。

## 8. Schur 不会自动把整段 simple poles 全消

固定证书另见 LOCAL_SCHUR_POLE_CERTIFICATE_ZH.md。M=4,k=2,n=9,A=1,Q=1+t²,p=13 的同一真实 Schur matrix 满足

13 T mod 13 = diag(0,0,11,0,11)，
v_13(det T)=−2。

因此“p>n+h 的双高/单高 Gram 层总会使 Schur 剩余整”的无条件命题是假的。该固定证书只用于排除这个自动消失命题，不是任何渐近下界，更不排除其它区段、某些 primes、权和或真实关系方向有额外抵扣。
