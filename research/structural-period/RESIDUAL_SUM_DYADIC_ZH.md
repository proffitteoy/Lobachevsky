# 真正求和后的 dyadic 内容与一个独立的 2-adic period

相关：[求和后2部](RESIDUAL_SUM_DYADIC_ZH.md)、[G₂同对象识别](RESIDUAL_G2_IDENTIFICATION_ZH.md)、[完整dyadic矩阵](RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md)、[大素数真实tail](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md)、[真实termwise gcd](RESIDUAL_TRUE_TERMWISE_GCD_ZH.md)。各稿有对应独立审定。

2026-09-30。状态：已经独立逐式审读通过，见 [RESIDUAL_SUM_DYADIC_REVIEW_ZH.md](RESIDUAL_SUM_DYADIC_REVIEW_ZH.md)。固定原 Catalan residual，不修改已审的 termwise barrier。

## 0. 结论与去重

在反设 G=a/q、a,q互素固定正整数下，对n=2B+a、1≤j≤B，
\[
v_2(qR_{a,j})\ge n-1.
\]
再对列作有限差分，可得到同一A₀={0,…,S−1} minor的更强公共内容
\[
\boxed{v_2(q^Sm_{B,S})\ge E_{B,S}:=
S(2B-1)+S(S-1)+v_2(F_S),\quad F_S=\prod_{k=0}^{S-1}k!.}
\tag{0.1}
\]
旧有C_S=S(S−1)+2v₂(F_S)已经计过，所以新增的可剥内容是
\[
\boxed{E_{B,S}-C_S=S(2B-1)-v_2(F_S).}
\tag{0.2}
\]
若S/B→ρ，新增实收益为(2ρ−ρ²/2)log2·B²+o(B²)。ρ=1/20时约0.06845B²，不能直接抵掉已审的>0.2001B² termwise整数增长。以原C_S归一化的odd真实gcd下界L比较，使用本篇已证E后仍至少留下

L(1/20)−(79/800)log2 >0.1333。

这不是所有可能dyadic消去的上界；它只说明本篇证明的这份内容本身还不够。

此外，Euler变换在Q₂中收敛，定义了一个明确的2-adic Catalan伴随值G₂。实数G若有理，并不自动等于G₂；更强的factorial赋值恰在这个新接口上出现，见§4–5。

## 1. shifted tail 的完整有限差分

令 f_i=qT_{t+i+1}，t≥0。则
\[
f_i+f_{i+1}=r_i,\qquad r_i=\frac q{(2i+2t+3)^2}.
\]
对m≥0，定义
\[
y_m=\sum_{i=0}^m(-1)^i\binom mi f_i,
\quad\widehat r_m=\sum_{i=0}^m(-1)^i\binom mi r_i.
\]
直接用二项式恒等式，
\[
y_{m+1}=2y_m-\widehat r_m,
\quad y_m=2^mf_0-\sum_{k=0}^{m-1}2^{m-1-k}\widehat r_k.
\tag{1.1}
\]
置c=2t+3为正奇数。Cauchy部分分式及对c求导给
\[
\boxed{\widehat r_k=q\,2^k k!
\frac{\sum_{l=0}^k(2l+c)^{-1}}{\prod_{l=0}^k(2l+c)}.}
\tag{1.2}
\]
所有分母均奇数，因此v₂(rhat_k)≥k+v₂(k!)+v₂(q)。又f₀∈Z_(2)，故对m≥1，
\[
\boxed{v_2(y_m)\ge m-1.}
\tag{1.3}
\]
这是一条关于完整有限和的估计；它不是逐项qT的赋值下界。

## 2. Euler多项式权不损失n−1

若Q(X)是若干奇常数线性因子2X+c的乘积（也允许整数线性组合，但要求第l个幂系数含2^l），则其falling-factorial展开
\[
Q(X)=\sum_{k=0}^d d_k(X)_k
\]
满足d_k∈2^kZ。原因是单项式系数a_l∈2^lZ，且从X^l到(X)_k的Stirling第二类系数都是整数、l≥k。

对n>d，
\[
\sum_{i=0}^n(-1)^i\binom ni(i)_kf_i
=(-1)^k(n)_k\sum_{u=0}^{n-k}(-1)^u\binom{n-k}u f_{u+k}.
\]
每个shifted差分由(1.3)含2^(n−k−1)，乘d_k后含2^(n−1)，故
\[
\boxed{\sum_{i=0}^n(-1)^i\binom niQ(i)f_i\in2^{n-1}\mathbb Z_{(2)}.}
\tag{2.1}
\]

原列递推消掉一个次数≤2B−3的多项式后，
\[
(-1)^{j-1}qR_{a,j}=
\sum_{i=0}^n(-1)^i\binom ni Q_j(i)qT_{i+1},
\quad Q_j(i)=\frac{\Pi_i}{2(i+j)+1}.
\tag{2.2}
\]
Q_j是degree2B−1的整数多项式，由奇常数线性因子相乘；n≥2B满足(2.1)，证明基本行内容。

## 3. 列差分的额外内容与精确账本

先把第j列乘(−1)^(j−1)。把第k+1列换成从j=1开始的第k次前向差分（0≤k<S），这是行列式为1的整数三角列变换。Cauchy有限差分给
\[
\Delta_j^kQ_j(i)|_{j=1}
=(-2)^kk!\ \frac{\Pi_i}{\prod_{h=1}^{k+1}(2(i+h)+1)}.
\tag{3.1}
\]
因为k+1≤S≤B，右边余下的是degree2B−k−1、满足(2.1)条件的整数多项式。因此变换后的第(a,k)项含

2^(2B+a−1)·2^k·k!。

提取全部行因子和列因子，得到
\[
\sum_{a=0}^{S-1}(2B+a-1)+\sum_{k=0}^{S-1}(k+v_2(k!))
=S(2B-1)+S(S-1)+v_2(F_S),
\]
即(0.1)。没有再额外计一份未证明的row Vandermonde。

primitive scalar可以从原来的2^(−v₂(F_D)−C_S)qhat改为

2^(−v₂(F_D)−E_(B,S))qhat。

只新增除以2^(E−C)，全部odd预算不变。利用v₂(F_S)=S²/2+O(SlogS)，新增B²系数是2ρ−ρ²/2。与已审的odd真实termwise上界组合，本篇这份内容之后仍有严格正下界L(1/20)−(79/800)log2>0.1333；没有把旧C_S重复扣掉。

## 4. 一个真正不同于实G的2-adic极限

对每个t≥0，令c=2t+3，定义
\[
J_t=\frac12\sum_{k=0}^{\infty}k!
\frac{\sum_{l=0}^k(2l+c)^{-1}}{\prod_{l=0}^k(2l+c)}\in\mathbb Q_2.
\tag{4.1}
\]
该级数在Q₂中收敛，因为项赋值≥v₂(k!)−1→∞。其首项1/(2c²)赋值−1；k=1项为2整，k≥2也为2整。因此v₂(J_t)=−1。

用 rhat_(t+1,k)=rhat_(t,k)−rhat_(t,k+1)，对部分和望远镜相消，端点rhat_(t,m)/2^m→0，可严格得到
\[
J_t+J_{t+1}=\frac1{(2t+3)^2}.
\tag{4.2}
\]
定义
\[
\boxed{G_2=1-J_0\in\mathbb Q_2,\qquad v_2(G_2)=-1.}
\tag{4.3}
\]
于是与真实tail相同的递推给
\[
J_t=(-1)^{t+1}\left(G_2-\sum_{k=0}^t\frac{(-1)^k}{(2k+1)^2}\right).
\tag{4.4}
\]

从(1.1)，在固定t下有
\[
\lim_{m\to\infty}\frac{y_m}{2^m}
=qT_{t+1}-qJ_t
=q(-1)^{t+1}(G-G_2)\quad\text{于 }\mathbb Q_2.
\tag{4.5}
\]
这里G=a/q被当作同一个有理数嵌入Q₂。式(4.1)也有实收敛意义，但实收敛与2-adic收敛是两种不同拓扑；实数和等于a/q不能推出2-adic和也等于a/q。

特别地，G=G₂于Q₂若成立，必须v₂(G)=−1；故只有v₂(q)=1的既约有理假设才可能落在这个分支。q奇数或4|q时不可能相等。这个必要条件不是无理性结论。

## 5. 极限为零时才有的更强factorial内容

若把tail初值改为J_t，(1.1)变为尾级数
\[
y_m(J)=2^{m-1}\sum_{k\ge m}k!
\frac{\sum_{l=0}^k(2l+c)^{-1}}{\prod_{l=0}^k(2l+c)}.
\]
所以
\[
v_2(y_m(J))\ge m-1+v_2(m!).
\tag{5.1}
\]
再作§2的整数falling-factorial加权，因(n)_k(n−k)!=n!，得到
\[
\boxed{v_2(R_{a,j}(G_2))\ge n-1+v_2(n!),\qquad n\ge2B.}
\tag{5.2}
\]
同样的列差分还能保留§3的列因子。这是评价在特定2-adic period上的真增强。

令A_(n,j)为原R关于G的一次系数，则A_(n,j)∈2^nZ（用Q_j的falling-factorial展开和Σbinom(n,i)(i)_k=(n)_k2^(n−k)即可）。严格的分解是
\[
qR_{a,j}(G)=qA_{n,j}(G-G_2)+qR_{a,j}(G_2).
\tag{5.3}
\]
要超越普适的§3内容，需要控制第一项及其矩阵秩/消去，或者证明G与G₂之间异常接近。不能把(5.2)直接应用于真实实G的有理假设。

本篇不识别G₂为某个未经核对的Kubota–Leopoldt/Iwasawa分支，不调用µ=0，也不宣称G₂有理或无理。共同增长B,n时第一项的完整determinant估计仍待研究。
