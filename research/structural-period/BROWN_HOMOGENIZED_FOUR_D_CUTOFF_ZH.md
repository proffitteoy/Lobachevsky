# 同一 homogenized 空间：把未解析 prime band 降至 p≤4D

2026-10-01。已独立审读通过。固定原 q、原 angles 与已审 T=2D homogenized matrix，不改辅助空间。假设 J≥D，m=2L(J+D)，s=D+1，N=s²。以下有限参数结论适用于每个 good p>4D 且p²>2m+2；q normalization 的固定坏素数除外。对固定κ=lim J/D，后一个限制对充分大D的全部p>4D自动成立。

## 1. 有效 pole 使实际 double layer 严格 tensor 分离

对 entry，n=2J+j+l、h=L(2D−j−l)，Ln+h=m恒定，0≤t=2D−i−k≤2D<p。高-pole Euler公式中的全部系数分母整除ℒ_t，故在p处为单位。每个boundary polynomial次数≤2m−2<p²，只能有一个p分母。因此

p²Ã_(ij,kl) ≡(-1)^t binom(m,t) Λ_n mod𝔭，
Λ_n:=p² A₀(R^(m−Ln)W^n) mod𝔭。                    (1)

所以 p²Ã=K_(m,2D)⊗T_p，其中(T_p)_(j,l)=Λ_(2J+j+l)。这是真实effective-pole residue的factorization，不是低rank boundary经过不受控逆算子的推断。

## 2. harmonic Lucas 分块

令n=ap+r，0≤r<p。由于Ln≤m<p²/2，2a<p。展开齐次numerator，harmonic frequency为k=Ld、−n≤d≤n，系数为(−1)^d binom(2n,n+d)。

若p∤k，该mode的p² simple-pole residue为0：沿用已审harmonic anchor证明，harmonic primitive只有一个p分母；可能具有Euler-p分母的polynomial chord term是模p精确导数。这里仅使用2m<p²。

剩下的mode是d=pℓ、−a≤ℓ≤a。Lucas给

binom(2n,n+pℓ)≡0，当2r≥p；
binom(2n,n+pℓ)≡binom(2a,a+ℓ)binom(2r,r)，当2r<p。

(−1)^(pℓ)=(−1)^ℓ。因此存在仅依赖m,p,q,a、与r无关的实际残数Γ_a，使

Λ_n={Γ_a binom(2r,r)，0≤r≤e=(p−1)/2；
      0，e<r<p。}                                   (2)

可直接定义
Γ_a=Σ_(ℓ=−a)^a(−1)^ℓbinom(2a,a+ℓ)U_(m,pLℓ)，
其中U为相应齐次harmonic mode的p² simple-pole residue；每个mode的degree仍为2m。该定义不引入未知实period值，非中央mode的primitive为代数项，中央mode使用已审n=0 remainder。证明(2)只用exact residue与Lucas，不假设Γ_a非零。

与此同时，central-binomial angular sequence满足

binom(2n,n)≡binom(2a,a)binom(2r,r)（2r<p），
否则为0；binom(2a,a)是p-unit。

## 3. angular interval 只遇到一个非零 Lucas block

全部angular moments n属于[2J,2J+2D]，长度2D<p/2。两个相邻非零block之间的零gap足够长，所以该区间至多遇到一个非零block a_*。若无非零block，则H modp与T_p都为0。否则

T_p=η_p H mod𝔭，η_p=Γ_(a_*)/binom(2a_*,a_*)。

所以在整个矩阵上有真实同余

p²Ã≡η_p B̃ mod𝔭，                                  (3)

其中η_p允许为0，并可能在不同𝔭处有不同非零状态。需要原固定c_h精确值时，p>4(J+D)部分仍使用已审γ_floor(m/p)；本稿没有把更宽区间的η_p冒认为同一个c_h。

## 4. 全部 angular Smith 指数为0或1

写r₀=2J modp、e=(p−1)/2。H的modp rank k_H为

若r₀≤e：k_H=min(s,e−r₀+1)；
若r₀>e：k_H=min(s,max(0,r₀+2D−p+1))。               (4)

证明：在非满rank情形，非零矩阵为一个明确的上/下角反三角block，边界系数是非零binomial，故有单位maximal minor。满rank情形还可由下面determinant valuation为0确认。

由已审Selberg product，且全部factorial arguments<p²，

v_p(detH)=Σ_(i=0)^D [floor((2r₀+2i)/p)
 −floor((r₀+i)/p)−floor((r₀+D+i)/p)]。                (5)

当r₀≤e时，不能在angular interval内跨p；(5)恰为s−k_H。r₀>e但不跨p时，每项为1，rank为0。跨p时令c=p−r₀，单项为1−1_(i≥c−D)，和仍为s−k_H。故

H的Smith指数：0重复k_H次，1重复s−k_H次。              (6)

这里没有用在p处可能不整的shifted Jacobi变换来specialize。

## 5. 同一B的全局large-prime profile与实际stack后果

径向K的已审p>2D Smith定理仍适用，且p²>2m+2使其非单位指数也全为1。记其unit rank k_K。B=K⊗H的Smith指数精确为

0：k_K k_H次；
1：k_K(s−k_H)+(s−k_K)k_H次；
2：(s−k_K)(s−k_H)次。                               (7)

若η_p为单位，实际−2 multiplicity恰为ρ=k_Kk_H；若η_p=0，则没有−2层。无论哪种情形，实际净指数满足安全upper

g_p≤N+k_Kk_H。                                       (8)

正tail的全部允许大小和数量已由(7)明确控制，不能仍套旧“全部正指数≤1”。这一步不是假设A₁非退化。

特别地，当2(J+D)<p≤4J时，r₀=2J且r₀>e、angular interval不跨p，故k_H=0。所有这种prime都没有−2层，g_p≤N，相较旧2N清分母上界，每prime节省N。该区间长2(J−D)，随κ线性增长。

## 6. 完整上界的结构化改进

设κ固定、D→∞，μ=2L(κ+1)、a₀=4(κ+1)。对u=p/D>4，径向rank比例仍为

R_κ(u)=min(1,dist(μ,uZ))。

令r(u)=2κ−floor(2κ/u)u。angular rank比例为

A_κ(u)={min(1,max(0,u/2−r(u)))，r(u)≤u/2；
         min(1,max(0,r(u)+2−u))，r(u)>u/2。}          (9)

于是(8)在4<u<a₀的成本由显式piecewise-polynomial积分
∫₄^(a₀)[1+R_κ(u)A_κ(u)]du控制。u>a₀仍可保留full-prime稿已知χ_h，避免丢掉zero directions。

p≤4D处继续使用同一矩阵的固定Cℒ_mℒ_(2m)清分母；该band全部成本≤8r_field D³+o(D³)，与κ无关。u>2μ没有非固定prime成本。因此

limsup D⁻³ log covolΓ̃
≤r_field[2μ+4+∫₄^(a₀)R_κ(u)A_κ(u)du
          +Σ_(h=1)^floor((L−1)/2)χ_h A_h]。          (10)

这里A_h是旧full-prime稿的明确积分，与本稿A_κ(u)区分。相比旧完整upper，D³系数至少减少

r_field∫₄^(a₀)(1−R_κA_κ)du
≥r_field(2κ−1)。                                    (11)

最后一个下界只取子区间2κ+2<u<4κ+4：angular rank先为0，随后宽2线性增加，再为1，故该段∫(1−A_κ)=2κ−1。

## 7. 范围

本稿给同一原q矩阵的全参数finite-place结构定理，而非有限扫描：effective-pole tensor residue、harmonic Lucas零block、angular exact Smith、B的0/1/2 profile及完整κ-independent小band charge。未知η_p的零状态保守处理，单层rank仍不被假设。旧maximal-saving obstruction固定的是p≤4(J+D)的旧费用，不能不经重算转移到(10)。最终参数可行性尚未证明。

## 阅读导航

[独立审读与准确范围](BROWN_HOMOGENIZED_FOUR_D_CUTOFF_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#11-r32abel完整格exchange残差与4d素数分层)。
