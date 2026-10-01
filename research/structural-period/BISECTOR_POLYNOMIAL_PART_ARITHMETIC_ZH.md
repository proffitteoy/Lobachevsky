# 多零点、固定pole cutoff的Abel正则化族：完整算术和原方向内生非零

2026-10-01。已独立审读通过，范围见配套审读。先建立原period、系数整性、全部conductor-prime成本和内生非零。尚未证明本族的实际Abel误差趋0，因此本文不是新的范数矛盾，也不把额外zeros直接称为增益。

## 1. 主文献及原对象

阅读W. Zudilin, *Approximations to -, di- and tri-logarithms*, J. Comput. Appl. Math.202 (2007),450–459, DOI10.1016/j.cam.2005.04.076，§1 Lemmas1–3及其analytic-continuation说明：
https://wain.mi-ras.ru/PS/poplog-JCAM2007-4author.pdf

其构造允许partial fractions中出现polynomial part，并把相应级数解释为解析延拓。不能因此直接把单位根上的多项式级数当作通常收敛级数。以下给step-M、独立zero order N的直接证明；没有移用该文某个未匹配的recurrence或error rate。

固定原M≥3、K、非零原有理q，先清q固定分母。始终使用

u_q(k)=Σ_a q_aν_a sin(kθ_a)/sinθ_a
      =Σ_a q_a sin(kθ_a)/sinθ₁∈O_K，
ν_a=sinθ_a/sinθ₁，Ξ_q=Σ_(k≥1)u_q(k)/k²。

因此Ξ_q=0正是原有理q的Clausen/Lobachevsky关系。u_q是mean0、M-periodic；全部共轭按同一代数公式运输。

## 2. 有理函数、canonical Abel sum及精确period

取整数N≥n≥1，设

R_(n,N)(t)= n! binom(t−1,N)²/∏_(j=0)^n(t+Mj)。 (R)

其numerator在每个t=1,…,N有double zero，故R'(k)=0对这些k精确成立。pole仍仅为0,−M,…,−Mn；增加N没有增加harmonic cutoff Mn。

置x=t/M、P(x)=binom(Mx−1,N)，写

n!P(x)²/(x)_(n+1)=Σ_(j=0)^n A_j/(x+j)+B(x)。

则

A_j=(−1)^j binom(n,j)binom(Mj+N,N)²∈Z，
a_j=M^(−n)A_j，
R_(n,N)(t)=Σ_j a_j/(t+Mj)+M^(−n−1)B(t/M)。 (PF)

B是次数D=2N−n−1的有理多项式；D=0时B'=0。

对0<ρ<1定义绝对收敛级数

E_(n,N)(q;ρ)=−Σ_(k≥1)u_q(k)ρ^k R'_(n,N)(k)，
E_(n,N)(q)=lim_(ρ↑1) E_(n,N)(q;ρ)。 (Abel)

此limit存在，证明见§4。由(PF)，其精确period identity为

E_(n,N)(q)=Q_(n,N) Ξ_q+A_(n,N)(q)，
Q_(n,N)=Σ_j a_j，
A_(n,N)(q)=−Σ_j a_j H₂(Mj;q)
 −M^(−n−2)·AbelΣ_(k≥1)u_q(k)B'(k/M)， (A)

H₂(r;q)=Σ_(k=1)^r u_q(k)/k²。

没有Li₁、Li₃或隐含logζ·Li₁ζ项；polynomial part只贡献明确代数数。

## 3. Q非零及polynomial quotient的integer-valued格

**Q非零。** f(X)=binom(MX+N,N)²是次数2N且全部系数严格正的有理多项式。因此

Q_(n,N)=(−1)^n M^(−n) Δ^n f(0)≠0，sign Q=(−1)^n。

理由是Δ^n X^r|_(X=0)=n!S(r,n)>0，对r≥n；2N≥n。特别M^n Q为明确非零整数。此论证只证明period coefficient，不冒充辅助误差非零。

**quotient lemma。** 若P∈Int(Z)次数≤N，则

n!P(x)²/(x)_(n+1)的polynomial part B满足L_(2N) B∈Int(Z)。 (B-int)

证明：在rising-binomial整基(x)_k/k!中展开P，系数为整数。两个basis项的乘积是

(x)_k/k!·(x)_l/l!
=Σ_(r=max(k,l))^(k+l) (−1)^(k+l−r)
 ·r!/[(r−k)!(r−l)!(k+l−r)!] ·(x)_r/r!。

除以(x)_(n+1)后，r≤n的项是proper rational function，不产生polynomial quotient；r>n项化成shifted rising polynomial (x+n+1)_(r−n−1)。换成该polynomial的integer-valued normalization，其系数为整数的和乘

n!(r−n−1)!/[(r−k)!(r−l)!(k+l−r)!]
=multinomial(r;r−k,r−l,k+l−r)/[r binom(r−1,n)]。

r binom(r−1,n)整除L_r：每个prime power q=p^e的floor contribution

floor(r/q)−floor(n/q)−floor((r−n−1)/q)

是0或1，且q>r时为0。故L_(2N)清掉所有r≤2N的系数，证毕。

对本P(x)=binom(Mx−1,N)，integer-valued条件显然成立。

再用integer-valued polynomial的divided-difference导数lemma（亦可由Vandermonde直接证），

L_(2N)L_D B'∈Int(Z)。 (B'-int)

约定L_0=1。

## 4. t/M composition和单位根负polylog的全部prime

令d=max(D−1,0)，并定义明确整数

C_M(d)=M^d ∏_(p|M) p^(v_p(d!))。

若G∈Int(Z)次数≤d，则C_M(d)G(t/M)∈Int(Z)。证明：在binom(t/M,j)基下，当p∤M时，等差product∏_(r=0)^(j−1)(t−Mr)在每个p^e下含至少floor(j/p^e)个零，故足以消去j!；当p|M时，denominator最多jv_p(M)+v_p(j!)，被C_M(d)覆盖。

于是

G_(n,N)(t):=C_M(d)L_(2N)L_D B'(t/M)∈Int(Z)，deg≤d。

写其Newton展开G(t)=Σ_(j=0)^d γ_j binom(t−1,j)，γ_j∈Z。令ζ=ζ_M，则

AbelΣ_(k≥1)u_q(k)G(k)
=1/(ζ−ζ^−1) Σ_a q_a Σ_(j=0)^d γ_j
 {ζ^(a(j+1))/(1−ζ^a)^(j+1)−ζ^(−a(j+1))/(1−ζ^(−a))^(j+1)}。 (Neg)

这是由|ρ|<1中的binomial generating function取ρ↑1得到；ζ^a≠1，故limit在该点普通解析。右边属于K，与原实Abel limit相等，没有新增period。

设c_M=Φ_M(1)。由cyclotomic norm，c_M/(1−ζ^a)∈O_(Q(ζ))对全部primitive a成立。又M/(ζ−ζ^−1)是代数整数：ζ²的阶整除M，利用N/(1−ξ)=−Σ_(j=1)^(N−1)j ξ^j即可。因此

M c_M^(d+1)·AbelΣu_q(k)G(k)∈O_K。 (Cycl)

这里conductor-prime成本完整保留。若M不是prime power，c_M=1，但C_M(d)中的M-smooth composition成本仍在，不能一并删掉。

## 5. 同一完整A的clearing integer与embedding界

令H=max(Mn,2N)。由(A)、(B'-int)、(Cycl)，完整余项由

D_(n,N)=M^(n+3) L_H² C_M(d)c_M^(d+1) (Den)

清分母：D_(n,N)A_(n,N)(q)∈O_K。

因为M^nQ∈Z，D_(n,N)Q也是非零整数。若归一化为period1，则明确整数|D_(n,N)Q|清A/Q，Q numerator中的任何新prime都已计入。未声称最小ideal或任何未证gcd取消。

所有其它embedding必须同时保留polynomial tail。以下提供直接可计算的完整界。令

b_M=min_primitive a |1−ζ^a|>0，s_M=min_primitive a |ζ^a−ζ^(−a)|>0，C_q=2||q||₁/s_M。

则对全部σ，

|σA_(n,N)(q)|≤C_q ζ(2)Σ_j|a_j|
 + C_q M^(−n−2)[C_M(d)L_(2N)L_D]^−1
   Σ_(j=0)^d |γ_j| b_M^(−j−1)。 (Emb)

所有γ_j是明确Newton differences，故(Emb)没有未知height项。不能只算第一项便宣称bounded conjugates。

## 6. 更多zeros且保持内生非零的原all-M无限子列

如已审 BISECTOR_DOUBLE_POLE_INTRINSIC_NONZERO_ZH.md，取原u_q的最小非零indexℓ，1≤ℓ≤floor((M−1)/2)，并令r=M−ℓ。

取无限多个prime p≡1 mod M²（同一elementary cyclotomic论证），定义

n=1+ℓ(p−1)/M，N=n+(n−1)/M。

N为整数，N−n与n成正比，而harmonic cutoff仍是Mn。又

Mn=ℓp+r，
2N/p→2ℓ(M+1)/M²≤1−1/M²<1。

因此充分大p满足p>2N、N+r<p、Mn<p²，并且p不整除M或c_M。polynomial tail的整个clearing在p处是unit，所以其p² residual为0。

由完整(A)，h<ℓ的k=hp项仍因u_q(hp)=u_q(h)=0消失，最后h=ℓ仍只留下j=n。因此

p²A_(n,N)(q)≡−u_q(ℓ)ℓ^−2 a_n mod𝔭。

Lucas和N<p给

a_n=(−1)^n M^(−n)binom(Mn+N,N)²
≡(−1)^n M^(−n)binom(N+r,r)² mod p。

而

N≡η:=1−ℓ(M+1)/M²>0 mod p。

固定有理数binom(η+r,r)>0。排除其固定numerator、denominator、Norm(u_q(ℓ))及ℓ的prime后，得到每个𝔭|p处

v_𝔭(A_(n,N)(q))=−2。

故在原假设Ξ_q=0下，E_(n,N)(q)=A_(n,N)(q)非零。这是本新Abel族自己的实际full-A arithmetic，不依赖旧族fallback。p∤M时Q在p处整，所以归一化A/Q的pole也不会被取消。

## 7. 尚未证明的分析部分

(Abel)的每个固定n,N limit存在，不等于n→∞时趋0。虽R'(1)=…=R'(N)=0，但右侧无限级数一般在ρ=1不收敛，不能据此截去前N项并套上一族proper rational functions的尾界。

同样，R的polynomial part使右侧大矩形边界不再自动消失。任何Barnes/cotangent contour公式都必须证明其regularization与(Abel)相同，或显式计入两者的代数差。

因此本稿尚未提供E_(n,N)的真实衰减或净范数改进；(Den)、(Neg)、(Emb)是后续分析必须保留的完整成本，而不是可免费丢弃的尾项。

## 阅读导航

[独立审读与准确范围](BISECTOR_POLYNOMIAL_PART_ARITHMETIC_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#11-r32abel完整格exchange残差与4d素数分层)。
