# 双积分 period-unit space：独立复核

2026-10-01。结论：PASS，针对补明格与固定成本后的冻结源。

源：`BROWN_BIVARIATE_PERIOD_UNIT_SPACE_ZH.md`

源 SHA256：`e11839b27f55126a5f881374defd792648e161c722ac0436639f37df6bf5ae65`

复核读取原 compact integral、固定 sign correction 及 rank-one finite-module 证明，并直接核验本稿 rank-k 推广。这里的解析几何是实际 square corner，不移用一变量 exterior-root 小量。

## 1. 原双积分与精确 period reduction

原 R_q(u) 的 Taylor 系数为 a_n=Σq_θν_θ sin(nθ)/sinθ=Σq_θsin(nθ)/sinθ₁，故保留同一原 ν 权重。由 ∫∫(xy)^(n−1)dxdy=1/n²，得到原 Ξ_q；这与 compact integral 的 −log u 权重完全等价，无额外 factor。

a_n 有界，∑|a_n|/[(n+a)(n+b)] 收敛，所以逐项积分在双积分的 L¹ 意义下合法，不要求在 corner u=1 的幂级数逐点收敛。

a、b 均为 M 的非负倍数时，周期平移给 diagonal 的 Ξ_q−Σ_(n≤a)a_n/n²。off-diagonal 先作 partial fractions，再用 mean-zero periodic 序列的 Dirichlet 收敛：两项共同的 Σa_n/n 精确抵消，符号为 [S₁(b)−S₁(a)]/(b−a)。没有新增 Li₁。

这只审定所列 M-step 空间；一般不同 residue classes 的指数不能直接使用同一个 log-period cancellation，也不能从这里推出完整 Φ_M(xy)-ideal 的单 period closure。

## 2. Sign correction 与固定成本

前置构造取 active denominator Φ、Q、S，使 QS≡1 mod Φ，且每个实 embedding 下 S>0、Φ>0。于是 R_q^+=Q²S/Φ≥0，除 Q 的有限零点外为正，且

R_q^+−R_q=Q(QS−1)/Φ

是固定 polynomial。因此所有 monomial moments 只增加明确 algebraic 项，period coefficient B 不变。对双积分，固定 polynomial u^m 的 moment 是 1/[(a+m+1)(b+m+1)]，没有新 period。

固定 coefficient denominators 可由一个只依赖 M、q 的整数 δ 清除，embedding 常数也固定，但不能把它们在 growing rank 的 determinant/lattice 费用中直接视为 O(1)。本稿的精确 matrices 与 cofactor module 保留这些系数；后续预算必须按实际维数及模块作用计费。

## 3. 全 Smith 单位、饱和 radical

B_(ij,kl)=1_(i−j=−(k−l))。每条固定 weight 链的起点及相邻差形成 unimodular integer basis：链上后一个原 monomial 等于起点减去前面所有相邻差，因此反变换仍整数。

representatives 数为 2D+1，相邻差数为 D²，合计 (D+1)²。B 在差向量上为零；在 representatives 上恰为 weight d 与 −d 配对的 permutation matrix P_k。因此整 congruence 给 diag(P_k,0)，所有非零 Smith factors 都为 1，rank 恰为 2D+1，radical 为 saturated integer submodule。结论不是只在 rational vector space 上成立，对每个 prime 同时有效。

## 4. 实际 polynomial moment blocks

radical vector 的公共因子是 1−(xy)^M。active Φ 整除 1−u^M，故 radical product 及 cross product 都真正消除 rational denominator。W(u)=(1−u^M)²R_q^+(u) 是固定 K-polynomial，直接双积分给 (4) 的两个普通 Hilbert 型 denominator。

C 因而是有限个 shifted/scaled ordinary-Hilbert Kronecker matrices 的线性和；各 W coefficient 不必同号，不能把单个 Hilbert inverse 或 Smith 结论转移给这个和。整体 C 的正定性来自实际 density：非零 polynomial 不可能只支撑在 measure 的零集，因此在所有实 embeddings 均有严格正平方范数。

## 5. 真实 corner 的 constrained mode

X=x^M、Y=y^M 后，radical 是 (1−XY)P_(D−1,D−1)，在 (1,1) 为零，所有 chain representatives 在此为 1。先对 radical coordinates 最小化得到 S_G，再对代表系数 e 的约束 ℓᵀe=1 最小化，精确给

λ_corner=1/(ℓᵀS_G⁻¹ℓ)。

这与 exterior-root evaluation 是不同的约束，不能沿用原一变量 exponential approximation。

Jacobian 为 M⁻²X^(1/M−1)Y^(1/M−1)。R_q^+ 在 u=1 的固定零阶 h 给 corner density 与 [(1−X)+(1−Y)]^h 的可比性。上界由整个 square 上的固定 Jacobi weight X^(1/M−1)Y^(1/M−1) 得到。下界在固定 corner 小 square 上使用 [(1−X)+(1−Y)]^h≥(1−X)^h(1−Y)^h。

一维 endpoint Jacobi kernel 的 degree-n summand 是 Θ(n^(2β+1))，故其 degree-D endpoint Christoffel 值为 Θ(D^(−2β−2))。tensor 后，β=0 给上界 D⁻⁴；β=h 给下界 D^(−4h−4)。固定小 square 的仿射变换不改变 degree，只改变常数。因此 (6) 的两个界正确。

更明确，||ℓ||²=k，故 λ_corner≤λ_max(S_G)/k，进而 λ_max(S_G)≥kλ_corner。这确实迫至少一个 Schur eigenvalue 只有 polynomial 级别的下界。但 k 随 D 增长，无法由此控制其余 eigenvalues 或 det S_G，也不能宣布整个 family 不可行。

## 6. Rank-k complete cofactor module

在 unimodular basis 中，period integrality Bx∈O_K^N 等价于 x_E∈O_K^k。实际格为 Γ={x:Ax∈O_K^N，x_E∈O_K^k}。

设 y=Ax。A⁻¹ 的前 k 行是 S⁻¹[I,−UC⁻¹]，因此 AΓ 是 O_K^N 中使 S⁻¹(y_E−UC⁻¹y_R) 属于 O_K^k 的 kernel。其 finite quotient 的像是

(O_K^k+S⁻¹O_K^k+S⁻¹UC⁻¹O_K^(D²))/O_K^k
=S⁻¹𝔍/O_K^k。

𝔍 含 S O_K^k，故这个 quotient 有限。使用各维 O_K 的相对 covolume 为 1，其阶为

1/covol(S⁻¹𝔍)=|Norm(det S)|/covol(𝔍)。

A 的 covolume multiplier 为 |Norm(det A)|，于是得到 (7)。这个证明适用于一般 Dedekind O_K，不要求 PID，也不要求 𝔍 有给定的全局 free basis。

在指定 Ξ_q=0 的 embedding 上 A=G 正定，所以 det A、det C、det S 非零；代数非零性保证所有共轭 determinant 非零。这里没有推断其他 embeddings 的 Ξ_σ 也为零或 A_σ 也正定。

det C 的显式 growing determinant 从等式中取消，但其 inverse 的新 primes 留在 UC⁻¹ 和 S，全部进入 𝔍。因此没有免费的 radical-capacity 收益。

## 7. 范围

审定新的 double-integral 单 period reduction、全 Smith-unit B、饱和 radical、实际 polynomial moment blocks、corner 约束及完整 cofactor-module 恒等式。

未证明 growing Schur spectrum 或 cofactor module 的足够 arithmetic/capacity 不等式。末尾关于 Φ_M(xy) 的几何观察不构成该替换空间的完整 period closure、complement 或 inverse 定理。没有 wholesale exponential Schur decay 或 family failure 结论。

本次未作 GitHub 修改；最终源哈希在复核结束时核对。
