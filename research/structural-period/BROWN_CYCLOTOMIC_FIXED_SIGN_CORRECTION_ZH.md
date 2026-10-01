# 固定 degree 的 sign correction：J=0、全部嵌入正性、原 period 不变

2026-10-01。已独立审读通过。依赖原compact integral。此构造不引入growing shift，也不声称cofactor ideal已受控。

## 1. Active factors与原kernel

原非零q的active upper-half angles记为S。置

F(y)=Φ_M(y)∈Z[y]，
Φ(y)=∏_(θ∈S)(y²−2cosθ y+1)∈O_K[y]，
Q(y)=Σ_(θ∈S)qθνθ Φ(y)/(y²−2cosθ y+1)∈K[y]。

则原 Ξ_q=∫₀¹(−log y)Q(y)/Φ(y)dy。因为每个active residue不为0，不同quadratic因素互素，所以gcd(Q,Φ)=1。

每个实embeddingσ都把Φ送到一组互异primitive conjugate quadratic factors的乘积。每个因素在[0,1]严格正，因此Φσ>0；gcd(Qσ,Φσ)=1、Qσ非零也保持。

## 2. 固定 Bezout multiplier与所有嵌入正性

在K[y]中选择degree<degΦ的U，使UQ≡1 modΦ。取一个足够大的正整数c，并令

S(y)=U(y)+cΦ(y)，R(y)=Q(y)S(y)。

c可显式选择大于所有有限σ的sup_[0,1]|Uσ|/min_[0,1]Φσ加1。于是Sσ严格正，且R≡1 modΦ。定义新measure

dμ′=(−log y) R(y)Q(y)/Φ(y)dy
    =(−log y) Q(y)²S(y)/Φ(y)dy。                     (1)

对每个σ，(1)非负且除Qσ的有限零点外在(0,1)严格正。它可积，所有固定degree系数与c只依赖M,q，均不随D改变。由此任何线性独立polynomial族的Gram在所有实嵌入都正定，无需asymptotic localization。

## 3. 同一原 period 的精确 algebraic shift

因为R−1可被Φ整除，

a_*:=∫₀¹(−log y)Q(y)(R(y)−1)/Φ(y)dy∈K，
∫dμ′=Ξ_q+a_*。                                      (2)

被积的log系数是固定polynomial，其各monomial积分为1/(n+1)²。故(2)仅添加明确代数项，不添加log2或任何新period。

保留整数basis

f₀=1， f_i=F(y)y^(i−1)，1≤i≤D。

注意使用完整F=Φ_M，而不是要求active Φ具有有理整数系数。因为Φ|F，任意basis线性组合c+Fp在active quotient中仍等于c。于是R(c+Fp)(c′+Fp′)≡cc′ modΦ，严格得到

G′=Ξ_q e₀e₀ᵗ+A′， A′=[[a_*,vᵗ],[v,C]]∈Mat_(D+1)(K)，
v_i=∫₀¹(−log y)(F/Φ)Q²S y^(i−1)dy，
C_(i,j)=∫₀¹(−log y)(F²/Φ)Q²S y^(i+j−2)dy。          (3)

(3)全部numerators是固定polynomial乘单项式。一个固定整数C_(M,q)可清除其所有coefficient分母；随后只有moment denominators1,…,2D+O_(M,q)(1)的平方。没有随D增长的conductor或q-dependent coefficient multiplier被省略。

## 4. exterior error与exact ideal仍在

(3)的Gram在所有embedding、所有D≥1都正定，因此C非奇异。令z=C⁻¹v，s=a_*−vᵗz。每个embedding的Schur complement为

Eσ=σ(s)+Ξσ
=min_(deg p≤D−1)∫₀¹(1−F(y)p(y))²dμ′σ(y)>0。

对任意不碰F roots的Bernstein ellipse参数1<ρ<ρ_*，同样的analytic approximation给Eσ≤Cσρ^(−2D)。因此在designated Ξ_q=0下，s≠0，detA′≠0，且|Norm(s)|≤Cρ^(−2D)，保留其它embedding的Ξσ未知状态。

新的实际rank-one stack格仍满足已审的相对covolume恒等式

|Norm(detA′)|covolΓ′=|Norm(s)|/Norm(𝔍′)，
𝔍′=O_K+sO_K+Σz_iO_K。                               (4)

固定sign correction移除了growing J，但不移除(4)里的new-prime/cofactor成本。其growing block仍是固定polynomial multiplier下的Cauchy-square moment matrix；不能因此宣称permanent或Christoffel cofactor为unit。

## 5. 范围

这是全原q、全部实嵌入的exact positivity与same-period closure定理，不是假设q符号良好。它允许Q在interval内有孤立零点，因为这不破坏polynomial Gram正定。后续需要控制(4)，或以ordinary-Hilbert/biorthogonal结构替代Cauchy-square block；本文不宣称已完成这一算术任务。

## 阅读导航

[独立审读与准确范围](BROWN_CYCLOTOMIC_FIXED_SIGN_CORRECTION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#13-r34实际递推neutral通道与新period空间)。
