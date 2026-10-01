# Full cyclotomic radical 的 bilinear tensor-Hilbert block

2026-10-01。已独立审读通过。依赖 BIVARIATE_EXACT_PERIOD_FORMS 的精确 closure；不假设新的 period relation。以下 M、非零 rational q 固定，F=Φ_M，d=deg F，r=[K:Q]。

## 1. Same-period matrix 与真正 remainder

令 U=P_(D−1,D−1)，以其 D² 个 monomials 为 u_i。令 E 的 basis 为 e_a∈{1,x^(Mℓ),y^(Mℓ):1≤ℓ≤K₀}，k=2K₀+1，MK₀<D。写原 kernel R_q(u)=Q_q(u)/F(u)。以 dxdy 配对 rows

(e_a, F(xy)u_i)

和 columns

(R_q(xy)e_a, u_j)。

得到 G=[[G_E,V],[U_q,C]]，其中
V_(a,j)=∫e_a u_j，(U_q)_(i,a)=∫Q_q(xy)u_i e_a，C_(i,j)=∫F(xy)u_i u_j。

C rational、positive definite、与 q 无关。精确 closure 给 G=A+Ξ_q diag(P_k,0)，A algebraic，P_k 为 anti-weight permutation，非零 Smith factors 全 1。

在 L²(F(xy)dxdy) 中，对 U 作 orthogonal projection Π。取 f_a=e_a/F、g_a=Q_q e_a/F，则 actual Schur remainder

S_G=(〈(1−Π)f_a,(1−Π)g_b〉)_(a,b)。                 (1)

这不是 positive Gram；只使用 Cauchy–Schwarz。若 n=D−1−MK₀，分别用 degree n 的单变量 polynomial 近似 1/F 和 Q_q/F，则实际 rectangular degrees 合法，并对任何 1<ρ<ρ_* 有

||S_G||≤C k ρ^(−2(D−MK₀))，
log|det S_G|≤−2k(D−MK₀)logρ+O(k log D)。           (2)

全部 embeddings 有同一类 bound。还需验证 MK₀<D 的边界 growth：对每个 e=x^a 或 y^a，单独取 degree D−1−a 的 approximant，残差平方 norm≤Cρ^(−2(D−a))/(2a+1)。对 a=Mℓ 求和，a≤D/2 部分 exponentially small，a>D/2 部分以 geometric series 估计为 O(1/D)。故两个 residual families 的 squared norm sums 都 O(1/D)，Cauchy–Schwarz 给 ||S_G||=O(1/D)，在 MK₀<D 下 uniform。这独立保证下述 eventual invertibility，不依赖粗 bound (2) 在最边界趋零。S_A=S_G−Ξ_σ P_k。已审 Clausen regulator 非奇异性说明对非零 q 至少一个 actual Ξ_σ≠0；在该 embedding S_A eventually invertible。因此 det A≠0 对充分大的 D。若原 Ξ_q=0，指定 embedding 的 S_A=S_G 也必非奇异。没有 conjugate 未知 numerical relation。

## 2. Integer complementary block 与无 harmonic-vector layer

置 N=D+d，H=H_N⊗H_N，H_N=(1/(i+j+1))。H⁻¹ integer。取 full polynomial basis

{F(xy)u_i} ∪ {x^a y^b:0≤a,b<N，a<d 或 b<d}。

其 coefficient matrix B integer unimodular：F monic，第一组 leading exponents 恰为 d≤a,b<N，其余为 complement；按总次数 triangular。令 T=B⁻¹H⁻¹，integer。

把 moment rows 分为 low rectangle I={0≤a,b<D} 及其 complement J。把 basis coefficients 分为 first D² 和 remaining h=N²−D²=2dD+d²。令

P=T_(remaining basis,J)。

Jacobi complementary-minor identity 给

det P=±det C/det H≠0，P∈Mat_h(Z)。                (3)

对任意 integer polynomial e∈U，令 b=B⁻¹ coeff(e)=(b_0,b_1)，令 T_0=T_(first basis,J)。要求 first D² moments 匹配 e，同时 remaining basis coefficients 为零，得到

C⁻¹(∫u_i e)_i=b_0−T_0 P⁻¹ b_1。                  (4)

此式所有 displayed matrices/vectors 除 P⁻¹ 外均 integer。特别 V C⁻¹ 是 integral matrix 加上 E_1ᵗP^(−T)T_0ᵗ。这里没有 −log moment vector，也没有此前已证 unavoidable harmonic LCM layer。

令 Λ₀=O_K^k+V C⁻¹ O_K^(D²)。由 (4)，Λ₀/O_K^k 是 P^(−T)O_K^h/O_K^h 的一个子群的商，所以

−log covol Λ₀≤r log|det P|。                      (5)

这里只 charge det P 一次，不能误乘 k。相对 Minkowski covol 以 O_K^k 为 1。

## 3. Exact module 及完整安全预算

Γ={x∈K^(k+D²):Ax integral，x_E integral}。记 S=S_A，Z=V C⁻¹。与已审 block module argument 相同，

|Norm det A| covol Γ=|Norm det S|/covol Λ，
Λ=O_K^k+S O_K^k+Z O_K^(D²)。                      (6)

固定 integer δ 清除 Q_q coefficients 与 original cyclotomic partial-sum factors。令

L= lcm(1,…,D+MK₀+d)^2。

则 δL U_q 与 δL A_E 都 integral：前者为 ordinary tensor moments，后者为 cutoff≤2MK₀ 的原 root-of-unity partial harmonic sums，且 2MK₀<D+MK₀+d。于是

Λ⊂(δL)⁻¹Λ₀，
−log covol Λ≤r log|det P|+rk log L+rk logδ。        (7)

q 只进入这个 fixed δ 和 embedding constants；这里明确 charge rk logδ=O(D)，未免费丢掉。

若 k∼2ηD/M、MK₀/D→η∈(0,1)，且只用一个已知 zero embedding，(2),(7) 给所选 upper certificate 的 coefficient

[r log|det P|/D²] + (4η/M)[r(1+η)−(1−η)logρ]。     (8)

其余 nonzero-Ξ embeddings 只 O(k)，其余 zero embeddings 可以改善但未知。由于 ρ_*≤3+2√2、logρ_*<2，r≥2 时，即使把整个 P cost 乐观删除，(8) 仍正。

这是 named safe-cross-LCM certificate 的限制，不是 actual denominator lower bound，也不是这个新 family 不可能。与旧 logarithmic auxiliary 不同，本稿没有证明这种 LCM layer intrinsic。要继续，必须同时控制实际 Λ 中 U_q/A_E 的相消，而不只是 det P content。原猜想与该实际 module cost 仍 open。

## 阅读导航

[独立审读与准确范围](BROWN_BIVARIATE_BILINEAR_HILBERT_BLOCK_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#14-r35完整五状态单period行与双变量算术接口)。
