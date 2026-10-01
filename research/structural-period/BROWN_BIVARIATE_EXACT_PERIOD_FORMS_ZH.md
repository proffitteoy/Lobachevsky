# Full Φ(xy)方向的有限period forms与明确closed growing complement

2026-10-01。已独立审读通过。这里只给精确period closure，不把任意full complement的Li₁项假定为零。

## 1. 每个primitive root的两个有限coefficient forms

在cyclotomic splitting field取primitive ζ。对monomial x^a y^b，

∫_[0,1]² x^a y^b·ζ/(1−ζxy) dxdy
={ζ^(−a)Li₂(ζ)+代数项，a=b；
 [(ζ^(−a)−ζ^(−b))/(b−a)]Li₁(ζ)+代数项，a≠b。}

代数项是相应有限partial sums；该式来自绝对收敛的二重moment series及partial fractions。

对F=Σc_ab x^a y^b，定义

D_ζ(F)=Σ_a c_aa ζ^(−a)，
L_ζ(F)=Σ_(a≠b)c_ab[ζ^(−a)−ζ^(−b)]/(b−a)。          (1)

原R_q(xy)的period部分正是各primitive ζ上固定原q系数乘D_ζ Li₂+L_ζ Li₁。共轭root配对恢复实值与原ν normalization。

在component xy=ζ⁻¹上写

F(x,ζ⁻¹/x)=Σ_d c_(ζ,d)x^d，

则更简单地

D_ζ(F)=c_(ζ,0)，
L_ζ(F)=Σ_(d≠0)c_(ζ,d)(1−ζ^(−d))/d。                (2)

因此乘任意P(xy)会把两个forms同时乘P(ζ⁻¹)。特别地，Φ_M(xy)·任意polynomial同时杀掉所有D、L；固定sign multiplier在active roots上等于1，也保持这两个forms。

## 2. Common isotropic条件，不是单个线性kernel

对一个拟选auxiliary space V，同一original-period coefficientwise充分条件为：对所有f,g∈V及所有active ζ，

L_ζ(fg)=0，D_ζ(fg)=B(f,g)，                           (3)

其中B与ζ无关。选定ζ₀后，这等价于V对有限symmetric bilinear forms L_ζ(fg)、[D_ζ−D_ζ₀](fg)共同totally isotropic；不是只要求L_ζ(f)=0，也不是擅自替换为各form在整个ambient space上的radical。

(3)是稳健的coefficientwise条件；已知cyclotomic logarithm relations可允许更弱条件，但若使用它们，必须明确给出相应linear combinations。本稿不作此额外消去。

## 3. 一个显式closed growing-rank空间

设K₀≥0为complement宽度（此处不是旧radial shift），令

E_(K₀)=span{1,x^(Mℓ),y^(Mℓ):1≤ℓ≤K₀}，
V_(D,K₀)=E_(K₀) ⊕ Φ_M(xy)P_(D−1,D−1)。             (4)

这里后项是full step-one monomial rectangle乘Φ，不是旧M-step grid的(1−(xy)^M) radical。

在component xy=ζ⁻¹上，E的basis变为Laurent monomials x^(Mℓ)，−K₀≤ℓ≤K₀。它们线性独立，故(4)确为direct sum。对E的任意两个basis elements，(2)中所有非constant exponents均为M倍数，所以L_ζ=0；constant term是ℓ与−ℓ的unit pairing，与ζ无关。所有含Φ的cross/radical products同时杀掉D、L。

所以同一原period矩阵严格为

B=diag(P_(2K₀+1),0_(D²))，                           (5)

P为anti-weight permutation。非零Smith factors全为1，rank2K₀+1，且(4)的basis为integer polynomials。

与旧M-step空间不同，Φ_M(1)≠0，所以新radical不在真实corner(1,1)消失。仅complement采用M-step weights来消去Li₁；没有把full space又替换回旧root1 quotient。

## 4. Genuine exterior approximation及其degree费用

使用已审固定sign-corrected正measure R_q^+(xy)dxdy，Gram在全部embedding正定。若MK₀≤ηD、固定0<η<1，选degree≤D−1−MK₀的q_n(u)近似1/Φ_M(u)。则对每个f∈E的basis，

Φ_M(xy) f(x,y)q_n(xy)∈Φ_M(xy)P_(D−1,D−1)。

任意1<ρ<ρ_*（一变量[0,1]的Φ-root ellipse阈值）给residual sup≤Cρ^(−D+MK₀)。因此新的positive Schur matrix满足

||S_G||≤C(2K₀+1)ρ^(−2(D−MK₀))，
logdetS_G≤−2(2K₀+1)(D−MK₀)logρ+O(K₀logD)。          (6)

这是付过degree费用的growing-rank exterior upper，不是把rank1 estimate直接抄来。它不声称最优capacity。

## 5. 尚未控制的实际 arithmetic

radical Gram仍是固定polynomial W(xy)=Φ_M(xy)²R_q^+(xy)的ordinary tensor-Hilbert moment矩阵，step为1。其full Hilbert embedding的complement尺寸为O(D)，而非一变量的固定尺寸。实际norm方法必须保留这个growing cofactor module以及全部fixed coefficient费用。

本稿只证明exact same-period closure、unit period Smith及一条可核查的exterior error。它没有证明该O(D) complement的arith代价低于(6)，也没有宣称最终certificate可行。

## 阅读导航

[独立审读与准确范围](BROWN_BIVARIATE_EXACT_PERIOD_FORMS_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#14-r35完整五状态单period行与双变量算术接口)。
