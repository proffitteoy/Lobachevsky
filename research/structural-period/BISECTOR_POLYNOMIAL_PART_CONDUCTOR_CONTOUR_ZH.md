# Abel polynomial part：真实conductor清分母、交叉格改进及精确contour

2026-10-01。已独立审读通过，范围见配套审读。前置 BISECTOR_POLYNOMIAL_PART_ARITHMETIC_ZH.md（8bd0d8b0bd0e9efda8ed6e4f2e7f325045dd67e7880b630dfb330ae282cd7b0e）。本稿改进的是完整A的显式clearing，并把Abel对象与contour严格对应；尚未宣布该族赢得范数。

## 1. 原实kernel的Abel moments没有被复域粗界遮掉

单角u_a(k)=sin(kθ_a)/sinθ_a的generating function是

Σ_(k≥1)u_a(k)z^k=z/(1−2cosθ_a z+z²)。

在z=e^t、t=0附近解析延拓，得到

Σ^(Abel) u_a(k)e^(kt)=1/[V_a+2(cosh t−1)]，V_a=2−2cosθ_a。

因此所有odd Abel moments为0。记S_(2r)(U_a)=AbelΣu_a(k)k^(2r)，则

S₀=1/V_a，
S_(2r)=−(2/V_a)Σ_(j=1)^r binom(2r,2j)S_(2r−2j)。 (Mom)

于是S_(2r)∈V_a^−1 Z[2/V_a]，次数至多r。原q的moments是Σq_aν_a S_(2r)(U_a)；ν_a是固定O_K元素，不增添n-dependent denominator。

由已证Norm(V_a)=Φ_M(1)及cyclotomic ramification，次数≤d的任意Z[t]多项式P的完整Abel值由下列整数清分母：

H_M(d)=1，若M不是prime power；
H_M(d)=2，若M=2^a≥4；
H_M(d)=p^ceil((floor(d/2)+1)/h)，若M=p^a、p为odd prime，h=φ(M)/2。 (H)

理由：非prime-power时V_a是unit。2-power时唯一ramified prime处v(V_a)=1、v(2)=h≥1，所以2/V_a整，2清掉最初V_a^−1。odd prime-power时2是unit、(V_a)是唯一prime ideal，(p)=(V_a)^h乘unit，故(Mom)最多产生V_a^(−r−1)。这些论证同时适用于所有角、所有prime ideals及所有共轭。

## 2. Monic division给第二个独立polynomial clearing

原t变量中的polynomial quotient记作

B̃(t)=M^(−n−1)B(t/M)。

有理函数的numerator是[n!/(N!)²]乘Z[t]多项式，denominator∏(t+Mj)首一整系数。因此monic division直接给

F_(n,N) B̃(t)∈Z[t]，F_(n,N)=(N!)²/n!∈Z，

并且同一F清掉B̃'(t)。所以整个polynomial Abel tail由

D_mono=F_(n,N) H_M(d) (Mono)

清分母。这里是完整tail的清除，不是单个moment的假设。

前稿的安全整数

D_safe=M^(n+3)L_H² C_M(d)Φ_M(1)^(d+1)，H=max(Mn,2N)

也分别清掉完整polynomial tail。故gcd(D_safe,D_mono)仍清掉它（用整数Bezout恒等式），而非把两个上界相乘。

完整harmonic部分已由D_harm=M^n L_(Mn)²清掉。因此新的完全明确整数

D_sharp=lcm(D_harm,gcd(D_safe,D_mono)) (Sharp)

清掉整个原A_(n,N)(q)。这是对两个已证明clearing ideals取和再交，不依赖任何未证numerator gcd。Q numerator所有prime仍须按前稿D_sharp Q保留，若归一化period1。

## 3. 同一内生非零子列上的全prime渐近

沿前稿的原q子列，N=n+(n−1)/M，故

N/n→1+1/M，d/n→α=1+2/M，2N≤Mn。

对p∤M，(Sharp)的赋值恰为2v_p(L_(Mn))：D_safe在这些prime只有该层，D_harm已经具有该层。它们总共贡献2Mn+o(n)。

对固定p|M，Legendre公式给

v_p(F_(n,N))=α n/(p−1)+O(log n)。

设e_p=v_p(M)。D_safe在这些prime的线性率严格大于(Mono)，故(Sharp)的线性率是

max{e_p, α/(p−1)+κ_p}，

其中κ_p=α/(2h)仅在M=p^a、p odd时非零，其余为0。floor和ceil只贡献O(log n)。

于是有明确完整clearing渐近

log D_sharp/n→2M+log M+ε_M， (Rate)

ε₃=(2/3)log3；
ε_M=(2/M)log2，若v₂(M)=1（M≥6）；
ε_M=0，其余M≥3。

核算：p≥3非prime-power时α/(p−1)<1；2-power时α≤3/2<e₂；odd prime-power中除M=3外，α[1/(p−1)+1/(2h)]≤e_p。M=3给5/3而非e₃=1。若v₂(M)=1且M非prime-power，α−1=2/M。

所以对每个M≥3，(Rate)严格小于已审proper double-pole族的2M+2logM，同时本族增加了线性数目的初始double zeros，且保持同一Mn harmonic cutoff。这里只证明finite-place改进；不是宣称实际最小denominator，亦未证明实处净收益。

前稿的intrinsic p² nonzero仍成立：选定p>2N且p∤M时，D_mono在p处为unit，因此gcd(D_safe,D_mono)也在p处为unit；D_safe本身因L_(Mn)²未必是unit。唯一最后harmonic项的残数不受改变。

## 4. 不能丢弃右侧边界，但可以精确证明Abel-contour恒等式

用已审periodic cotangent kernel

K_q(z)=(π/M)Σ_(r=1)^M u_q(r)cot(π(z−r)/M)。

先令0<c<1。对足够小复参数s且Re s<0，可向右闭合e^(sz)K_q(z)的contour：实方向e^(sz)衰减，虚方向K_q指数衰减。得到

Σ_(k≥1)u_q(k)e^(sk)=−(1/(2πi))∫_(c−i∞)^(c+i∞)e^(sz)K_q(z)dz。

两边都在s=0附近解析：左边是mean0 periodic generating function的解析延拓；右边由K_q的指数衰减一致控制。因此对s在0求任意阶导，得到每个polynomial P的精确公式

AbelΣ_(k≥1)u_q(k)P(k)
=−(1/(2πi))∫_(c−i∞)^(c+i∞)P(z)K_q(z)dz。 (Poly-C)

proper double-pole项的同式已由通常收敛的residue contour成立。把−R'按前稿(PF)分解，分别使用两式，再在竖线上积分分部，边界因K_q指数衰减而为0，得到

E_(n,N)(q)=−(1/(2πi))∫_(c−i∞)^(c+i∞)R_(n,N)(z)K_q'(z)dz。 (Exact-C)

这是原canonical Abel值本身，没有额外丢弃代数尾项。R有polynomial part不影响这条已分解证明的恒等式。

由于R'(k)=0对k=1,…,N，移动竖线跨过这些点时R K_q'的residue为−u_q(k)R'(k)=0。因此(Exact-C)可取任意0<c<N+1；水平边界仍由固定n,N下的多项式增长乘K_q'指数衰减消失。

## 5. 精确Fourier support与待检验的joint phase

在指定embedding的上半平面，

K_q(z)=−2πi/(ζ−ζ^−1) Σ_a q_a
 [e^(2πiaz/M)−e^(2πi(M−a)z/M)]/[1−e^(2πiz)]。 (Fourier)

所以最低衰减频率恰为θ_q=2π min{a:q_a≠0}/M，而非在每个方向都强行替换为2π/M。每个其它embedding应先把这些频率按相应Galois permutation运输，再求其最低正代表；映射是bijective，不会无说明地合并两个支持频率。

若N/n→τ>0，在t=nz且z位于避开[0,τ]及[−M,0]的紧集时，Stirling与Riemann sums给

(1/n)log|R_(n,N)(nz)|→
−1+2τ−2τlogτ+2∫₀^τ log|z−s|ds−∫₀¹log|z+Ms|ds。 (Phase)

(Exact-C)上还必须减去真实Fourier kernel的θ_q|Im z|。因此只看y=0或额外zeros数不构成误差估计。

在上半平面的某个有效mode θ=2πa/M，complex stationary equation为

2log[z/(z−τ)]−M^−1log[(z+M)/z]+iθ=0。

Exponentiation只给必要polynomial equation

z^(2M+1)=(z−τ)^(2M)(z+M)，
或τ w^(2M+1)−(τ+M)w+M=0，w=z/(z−τ)。

必须保留原log branches与contour可达性；w=1不对应有限z。对真正满足未exponentiate方程的saddle，phase modulus化简为

|z−τ|^(2τ)/(τ^(2τ)|z+M|)。

本稿没有把任意polynomial root认定为实际dominant saddle，没有给(E)的signed asymptotic或胜利的norm budget。下一步必须对整个y方向和全部原embedding证明所需估计，再与(Rate)及Q_n高度一起比较。

## 阅读导航

[独立审读与准确范围](BISECTOR_POLYNOMIAL_PART_CONDUCTOR_CONTOUR_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#11-r32abel完整格exchange残差与4d素数分层)。
