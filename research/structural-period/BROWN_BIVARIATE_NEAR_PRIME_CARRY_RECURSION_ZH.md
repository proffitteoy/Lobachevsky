# p<D<3p/2 的实际 weighted carry recursion

2026-10-01。已独立审读通过。以下是具体 mixed-layer elimination，不由 unweighted rank 推论 inverse。沿用 full F=Φ_M，d=deg F，原 q、E、S、Z、Λ。

## 1. 精确 band 与三个 finite-field blocks

令 D=p+e，e≥0，要求 p>max(M,d+1)，2e+d<p，2MK₀<p。排除此前固定 denominators、4^M−1、F(1/4) 的 prime divisors。每一变量取 basis

A={1,x,…,x^(p−1)}，
W={(x^p−1/2)x^r:0≤r<e}。

这是 p-integral unimodular basis。令 C_e(F) 为原 step-one e²×e² tensor moment block ∫F(xy)x^(i+k)y^(j+l)dxdy。再令

J_e(F_{1/2})=(∫₀¹ F(y/2)y^(i+j)dy)_(0≤i,j<e)。

这些 matrices 在 p 下 integral，因为 2e+d<p。约定 e=0 determinant=1。

若

 det J_e(F_{1/2})≠0 mod p，det C_e(F)≠0 mod p，     (1)

则同一实际 C_D(F) 的 Smith exponents 为

−2 multiplicity p²，−1 multiplicity 2pe，0 multiplicity e²。 (2)

并且实际 combined module 满足 Z p-integral，且

p²S mod p=−τ_p(q)P_k。                            (3)

因此对 τ 在每个 prime over p 非零的 fixed q，Λ_p=p⁻²O_p^k，Λ₀,p=O_p^k。已审 algebraic resolvent nonzero theorem 排除每个 fixed nonzero q 的有限 prime set 后保证这个 τ 条件。

## 2. Leading block 是实际 unit Frobenius pairing

令 𝒜=κ[x]/(x^p−1/2)，ℓ=[x^(p−1)]。对 A⊗A，p²C_D mod p 是 𝒜⊗𝒜 上的 F(xy)-weighted nondegenerate pairing。因 F(xy)^p=F(1/4)，它 unimodular。

一个 W 因子的 ordinary moments 与 A 的配对 integral：写 n=i+r+a+1，则

∫x^a x^i (x^p−1/2)x^r dx=1/(n+p)−1/(2n)。

若 n=p，两项精确抵消；否则两者 p-integral。在本 band n<2p。两个 W 因子满足

∫x^a (x^p−1/2)^2 x^(r+s)dx
=1/(n+2p)−1/(n+p)+1/(4n)
≡1/(4n) mod p，n=r+s+a+1<p。                      (4)

因此按 A⊗A，(A⊗W)⊕(W⊗A)，W⊗W 分块，orders 至少为

[[-2,−1,0], [−1,−1,0], [0,0,0]]。

−2 block elimination 对 middle block 只贡献 integral terms，对 last block 只贡献 p²-integral terms。

## 3. 真正 −1 layer 的 exact univariate Christoffel criterion

middle layer 的两个 orientations 互相 pairing integral，所以 leading p⁻¹ layer block diagonal。由 (4)，A⊗W 的 leading pairing 是

(1/4) ℓ_x[ a(x)b(x)·J_e(F(x·))_(r,s) ]。

把 J_e(F(x·)) 看成 Mat_e(𝒜)，𝒜 是 local algebra，其 maximal ideal (x−1/2)，因为 x^p−1/2=(x−1/2)^p over κ。这个矩阵 invertible 当且仅当其 residue J_e(F(y/2)) invertible。unweighted ℓ pairing nondegenerate，所以这正是 (1) 的第一个条件。另一个 orientation 同理。

−1 block elimination 对 remaining W⊗W block 的改动 divisible by p。因此 actual last Schur mod p 是

(1/16) C_e(F) mod p，                             (5)

这给 (1) 的第二个条件及完整 (2)。所有 boundary 已包括在 (4) 的 n=p 精确 cancellation 和 n<p 条件中。

## 4. 原 complement forcing 与实际 combined module

E 的 exponents≤MK₀<p/2，而 e<p/2。因此 V、U_q 对上述三个 blocks 的 orders 分别至少 −2、−1、0；含 Q 的 W cross 仍需 n=p 时用精确 cancellation，而两个 W 的内部 n<p 由 2e+d<p 保证。

逐层解真实 linear system C_D z=Vᵗ：每一层与其 forcing 有相同最大 pole order，且 normalized diagonal Schur blocks 由 (1) 为 units。因此 z integral，即 Z integral。

计算 V C_D⁻¹U_q 时，middle 和 last 层最多贡献 p⁻¹ 和 integral terms。故 p⁻² residue 仅来自 A⊗A Frobenius block，它与已证 D=p 的计算完全相同，即 (3)。A_E 因 2MK₀<p 为 integral。

## 5. 真正剩余的算术条件

(1) 的 first determinant 是 fixed-degree univariate Christoffel-Hilbert/Jacobi determinant；second 是 smaller-size e² 的同一 bivariate weighted block。它们不是自动 units：positive real weight 与 p>2e+d 只保证 entries integral，不保证 determinant integral-unit。

故该 theorem 把一整段 p≈D 的真实 combined-module成本化成两个完全指定的 residue tests，并给出完整 three-layer elimination。尚未控制对同一固定 D，多少 moving primes p 使 (1) 失败、失败时 next layer 如何改变 S，以及这些 exceptional minors 的总 arithmetic cost。不能把这些 moving-prime numerator zeros 合并成 fixed excluded set，也不能据此宣称正密度 actual lower cost 已建立。

## 阅读导航

[独立审读与准确范围](BROWN_BIVARIATE_NEAR_PRIME_CARRY_RECURSION_REVIEW_ZH.md)；[本轮综合结论](ACTIVE_PROOF_MAP_ZH.md#15-r36实际frobenius层字段门槛与条件carry递归)。
