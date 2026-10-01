# 全period双极点族：每个原方向的实际双层prime与内生非零子列

2026-10-01。已独立审读通过。依赖 BISECTOR_FULL_PERIOD_DOUBLE_POLE_ZH.md 的已修正原方向版本 c554b778e98406fd9b604841b5e5064ec53e82edaaaf8e9b80a3225d9d83a2ac。这里证明实际完整A在无限子列上非零，故该子列不再使用旧bisector fallback。没有声称线性n的实际分母下界。

## 1. 精确保留原方向，并选出第一个非零Fourier系数

沿用原非零有理q，先清其固定有理分母。令

ν_a=sinθ_a/sinθ₁∈O_K，
u_q(k)=Σ_a q_aν_a sin(kθ_a)/sinθ_a
      =Σ_a q_a sin(kθ_a)/sinθ₁∈O_K。

于是Ξ_q=(sinθ₁)^−1Σ_a q_a Cl₂(θ_a)，正是原有理关系。

u_q不可能在完整period上恒为0：乘ζ−ζ^−1后，其离散Fourier展开为Σ_a q_a(ζ^(ak)−ζ^(−ak))；频率a和−a在所选上半本原角中互异，Fourier矩阵可逆，故恒0会迫使所有q_a=0。

又u_q(0)=0、u_q(M−k)=−u_q(k)，M偶时u_q(M/2)=0。因此存在最小正整数

1≤ℓ≤floor((M−1)/2)，u_q(ℓ)≠0。

所有j<ℓ的u_q(j)在K中精确为0，非仅某个embedding的偶然数值0。

## 2. 明确无限prime-indexed子列

取prime p≡1 mod M，并令

r=M−ℓ，n=1+ℓ(p−1)/M。

则

Mn=ℓp+r，0<r<M，n<p。

忽略有限多个prime后，还有r+n<p、Mn<p²。

这种prime有无穷多个，此处甚至不需使用完整Dirichlet定理：若只有有限多个p≡1 modM，取大整数A为M及这些prime的倍数。Φ_M(A)>1的任一prime因子p不整除A，故不整除M；在mod p下x^M−1的根可分，Φ_M与其它divisor的圆分因子无公共根，所以A mod p的乘法阶为M，推出p≡1 modM且不在原有限列表，矛盾。

## 3. 完整余项的p²残数，仅最后一项存活

新族的完整余项为

A_n(q)=−Σ_(j=0)^n[a_(n,j)H₂(Mj;q)+b_(n,j)H₁(Mj;q)]，

a_(n,j)=M^(−2n)binom(n,j)²binom(Mj+n,n)²。

由于p>n且p∤M，已证系数格保证全部a_(n,j),b_(n,j)在每个𝔭|p处整。又Mn<p²，故p² times simple-pole部分mod𝔭为0；double部分只有H₂中k=hp、1≤h≤ℓ能贡献：

p² A_n(q)
≡−Σ_(h=1)^ℓ [u_q(hp)/h²] Σ_(j:Mj≥hp)a_(n,j) mod𝔭。 (1)

p≡1 modM给u_q(hp)=u_q(h)。按ℓ的定义，h<ℓ的项全部精确消失。最后h=ℓ满足ℓp=Mn−r，0<r<M，因此Mj≥ℓp等价于j=n。于是

p² A_n(q)≡−[u_q(ℓ)/ℓ²]a_(n,n) mod𝔭。 (2)

这里已检查整个A，包括全部simple及double partial fractions，不是对孤立coefficient或state作推断。

## 4. 最后coefficient在每个prime ideal都是unit

因为Mn+n=ℓp+r+n且r+n<p，Lucas公式给

binom(Mn+n,n)≡binom(r+n,n)=binom(r+n,r) mod p。

又n≡r/M mod p，所以

binom(r+n,r)≡C_(M,r):=binom(r/M+r,r)
 =∏_(i=1)^r(r+Mi)/(M^r r!) mod p。

C_(M,r)是一个固定严格正的非零有理数，与p无关。排除其固定numerator、denominator的prime，以及Norm_(K/Q)(u_q(ℓ))和ℓ的prime后，(2)成为

p² A_n(q)≡−u_q(ℓ)·ℓ^−2·M^(−2n)·C_(M,r)² mod𝔭， (3)

其右边在每个𝔭|p都非零。p≡1 modM使p在原K中完全分裂，特别v_𝔭(p)=1。完整格D_n=M^(2n+1)L_(Mn)²给v_𝔭(A_n)≥−2，结合(3)得到

v_𝔭(A_n(q))=−2，对所有𝔭|p。 (Pole)

这对每个固定原非零q成立，包括B₁(q)=Σq_aν_a=0的方向。不同q可有不同ℓ，但所有选择都是固定输入，不随p变化。

## 5. 原反证下的内生非零，无fallback

沿上述无限子列，A_n(q)因(Pole)无条件非零。在原关系假设Ξ_q=0下，新族自身

E_n(q)=Q_nΞ_q+A_n(q)=A_n(q)

因此非零；它仍满足前稿严格指数误差和全部embedding预算。无需加旧族小量、无需支付fallback rate、无需令1/D_n作为自由扰动。

Q_n>0，且p∤M时Q_n在每个𝔭|p处整。因此归一化为period coefficient1后，

v_𝔭(A_n(q)/Q_n)=−2−v_𝔭(Q_n)≤−2。

未知Q_n numerator prime只能使这个局部pole更深，不能把它取消。归一化的完整clearing仍按前稿明确整数D_nQ_n计入；未主张其它prime处的最小ideal渐近。

本定理的局部双层是实际完整A的无限结论，但每个n目前只强制一个p，贡献O(log n)。不得从中推出正的线性n分母率，或宣布原Milnor/Lobachevsky猜想已证。

## 阅读导航

[独立审读与准确范围](BISECTOR_DOUBLE_POLE_INTRINSIC_NONZERO_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#10-r31新辅助族与完整预算边界)。
