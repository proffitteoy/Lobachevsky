# M=8 的 projective 排除：两维无穷谱与全联合群 normalizer

2026-10-01。独立审定补充稿，见 [PRIMITIVE_M8_PROJECTIVE_EXCLUSION_REVIEW_ZH.md](PRIMITIVE_M8_PROJECTIVE_EXCLUSION_REVIEW_ZH.md)；不改已审 M≥16 的 tensor/Ext主稿。圈 GL₂ 与 ordinary GL₂ 的同对象来源分别为已审 char0/Mellin 桥及已审 ordinary Ind/good-p 的同一桥应用。

## 0. 结论

对M=8两个本原上半角，原ordinary rank2模与圈rank2模不可能互为任何 C(n) rank1 twist。因此它们的共同PV群包含独立SL₂×SL₂，tensor ordinary⊗circledual不可约。

主稿 §§2–4 的实际tail忠实性、非分裂Ext及任意annihilator L必L(1)=0，遂同样适用于M=8。与主稿合并覆盖全部M=2^k≥8，但仍只是单角完整周期列；不同角q和各signed bad群未自动处理。

## 1. 原相位及一个尺度不变量

令 c=cosθ=±1/√2，s=sinθ>0。原f(X)=X²−2，z(v)=1+(e^(iθ)−1)v。写

g(v)=v Re z(v)² = a v³+b v²+v，
a=2c(c−1)，b=2(c−1)。

原齐次h=2y r² f(2x/r)=4y Re z²，故实际H(v)=16(1−c²)g(v)²。这里只在比较projective谱时允许去掉共同非零尺度；不替换原family或finite-place对象。

对两个非零指数 λ₁,λ₂，置

j(λ₁,λ₂)=(λ₁+λ₂)²/(λ₁λ₂)。

它在共同缩放、置换及同时取倒数下不变。实际ordinary无穷指数正是两critical-square值H(v_i)，g′(v_i)=0；此为已审乘相位的Jacobian algebra极限。

## 2. 全精确 cubic 计算，不用critical根近似

置u_i=g(v_i)。在g′=3av²+2bv+1的商代数中，直接消元给

g(v)=[2(3a−b²)v−b]/(9a)。

利用v₁+v₂=−2b/(3a)、v₁v₂=1/(3a)，得

u₁+u₂=2b(2b²−9a)/(27a²)，
u₁u₂=−(b²−4a)/(27a²)。

因此

j_ord=[2+4b²(2b²−9a)²/(27a²(b²−4a))]²。

仅用c²=1/2，括号内分数化为44/27+16c/9，故

j_ord=(98/27+16c/9)²
=10756/729+3136c/243∉Q。 (2.1)

本计算在两种embedding都严格成立。κ=16(1−c²)从j中完全消去，没有在归一化中丢掉原相位的一个4。

圈两个真实峰为M₀=16、M₁=32/27，故

j_circle=841/54∈Q。 (2.2)

这两个不变量不相等，也不能通过dual把它们变相等。

## 3. rational gauge为何只能共同缩放无穷指数

需排除的不是裸constant matrices相似，而是rational difference模同构。设两个rank2矩阵A(n)、C(n)在∞各趋于可逆、具有两个不同特征值的常数矩阵。假设A≅C⊗L，rank1 L的shift为ℓ(n)∈C(n)^×。

对同构矩阵取determinant，rational gauge P(n+1)/P(n)在∞的degree为0，而det A、det C也degree0，故2 deg∞ℓ=0，ℓ(n)趋于一个非零常数γ。

令u=1/n，shift满足σ(u)=u/(1+u)=u+O(u²)。每个常数leading matrix有两个不同特征值，所以可递归作formal gauge，将系统拆成两个rank1 formal块：在第k阶求解off-diagonal项时，σ(u^k)=u^k+O(u^(k+1))，未知系数只乘leading eigenvalues之差，故总可解。

在两rank1块之间的一个非零formal Laurent intertwiner，其最低u次项迫两leading eigenvalues相等。可逆rank2 intertwiner因而给两谱的bijection。因此同构确要求

{λ₁(A),λ₂(A)}=γ{λ₁(C),λ₂(C)}。

若用C^∨，两指数取倒数。第2节的不变量正保留所有这些操作，所以(2.1)(2.2)排除了 A≅C⊗L 及 A≅C^∨⊗L。这里所有formal gauges只用于证明必要条件，不作为原K上的实际滤波器。

## 4. 从可能的diagonal SL₂到全群rank1 twist

共同PV群G⊂GL₂×GL₂的两投影满。Lie Goursat给：其derived Lie algebra若不是sl₂⊕sl₂，则是某个automorphism的graph。sl₂的每个automorphism都是inner；固定一边常数换基后，connected derived subgroup就是diagonal SL₂。

不能在这里只比较identity component然后忽略非连通部分。整个G正规化其connected derived subgroup。因此对每个(A,B)∈G，均有

Ad_A(X)=Ad_B(X)，对全部X∈sl₂。

所以B⁻¹A在标准表示中与sl₂对易，必为scalar。由矩阵entries，这个scalar是G上的代数characterχ，且乘法相容；不只是定义在某个finite-index subgroup或额外常数扩域的character。

于是两个标准G表示相差一维character χ。Tannakian的同一共同差分模类把χ实现为真正C(n) rank1模L，迫A≅C⊗L，与第3节矛盾。

所以G包含完整SL₂×SL₂，tensor不可约。无需把整数轨道ι用于一个尚未下降的projective角色；事实上该旧ι在M8允许某些rank1 twist，并不能单独排除。

## 5. 回到同一实际周期与Ext

主稿的Seq(C) morphism、I₀>0、圈系数非零、actual s=R最终成立，在M8仍有效。INTEGER_ORBIT_EXT的同一η在−1的非零principal part和最大/最小integer-pole阻碍也覆盖M8，且在C(n)扩常数后不变。因此tensor simple后，主稿的kernel/section论证逐字适用。

结论只覆盖同一单角J_B及完整[0,1]原J。未修改原2T L_(2m)²算术格、未断言finite-place净量、未处理多角q，也没有把constant quotient误当所有bad分块都已经有同一geometry。
